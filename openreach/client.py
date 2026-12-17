"""Async BLE client for Garmin inReach devices using canonical google.protobuf schemas.

SAFETY NOTICE: This client intentionally exposes ONLY read-only SOS session status
(MessagingStatusResponse.emergency_session and EmergencyMessagingStatusNotification)
and does NOT implement SOS trigger, cancel, or resend RPCs.
"""
from __future__ import annotations

import asyncio
import struct
import sys
import time
import uuid as uuid_mod
from typing import Any, Callable

from bleak import BleakClient, BleakScanner

from .framing import MlrChannel, build_gfdi_packet, parse_gfdi_frame
from .models import (
  ACTIVATION_STATUS_NAMES,
  CONTACT_SYNC_STATUS_NAMES,
  EMERGENCY_STATUS_NAMES,
  MAILBOX_CHECK_STATUS_NAMES,
  MSG_LIST_FILTER_MASK,
  TRACKING_STATE_NAMES,
  TRANSPORT_TYPE_NAMES,
  WEATHER_PROVIDER_NAMES,
  WEATHER_TYPE_NAMES,
  contact_pb_to_dict,
  fill_contact_pb,
  fill_contact_ref_pb,
  fill_garmin_msg_uuid,
  fill_preset_pb,
  fill_uuid_pb,
  message_pb_to_dict,
  normalize_contact_dict,
  preset_pb_to_dict,
  track_location_pb_to_dict,
  uuid_pb_to_str,
)
from .pb import (
  gdi_connectiq_http_pb2,
  gdi_generic_item_transfer_pb2,
  gdi_inreach_contacts_pb2,
  gdi_inreach_messaging_pb2,
  gdi_inreach_tracking_pb2,
  gdi_inreach_weather_pb2,
  gdi_smart_pb2,
)
from .protobuf import fmt_ts

GARMIN_MANUFACTURER_ID = 0x0087
SERVICE_MULTILINK = "6a4e2800-667b-11e3-949a-0800200c9a66"
CHAR_BATTERY = "00002a19-0000-1000-8000-00805f9b34fb"
CHAR_RX_0 = "6a4e2810-667b-11e3-949a-0800200c9a66"
CHAR_TX_0 = "6a4e2820-667b-11e3-949a-0800200c9a66"

CLIENT_UUID = b"inReach\x00"
APP_SYNC_UUID = uuid_mod.UUID("11111111-2222-3333-4444-555555555555")


async def scan_garmin_devices(timeout: float = 5.0) -> list[dict[str, Any]]:
  """Scan for nearby BLE devices advertising Garmin manufacturer ID 0x0087 or Multi-Link service."""
  found = await BleakScanner.discover(timeout=timeout, return_adv=True)
  results: list[dict[str, Any]] = []
  for _addr, (dev, adv) in found.items():
    mfr = adv.manufacturer_data or {}
    uuids = [u.lower() for u in (adv.service_uuids or [])]
    name = dev.name or adv.local_name or ""
    if (
      GARMIN_MANUFACTURER_ID in mfr
      or SERVICE_MULTILINK in uuids
      or "inreach" in name.lower()
      or "garmin" in name.lower()
    ):
      results.append({
        "address": dev.address,
        "name": name or "(unnamed)",
        "rssi": adv.rssi,
        "has_multilink_uuid": SERVICE_MULTILINK in uuids,
        "manufacturer_ids": [f"0x{k:04x}" for k in mfr.keys()],
        "device": dev,
      })
  results.sort(key=lambda d: d["rssi"] if d["rssi"] is not None else -999, reverse=True)
  return results


class InReachClient:
  """Async context-managed BLE session for Garmin inReach devices."""

  def __init__(self, target_id: str | None = None, verbose: bool = False):
    self.target_id = target_id
    self.verbose = verbose
    self.client: BleakClient | None = None
    self.gfdi: MlrChannel | None = None
    self.ctrl_q: asyncio.Queue[bytes] = asyncio.Queue()
    self._seq = 1
    self._req_id = 1
    self._pb_chunks: dict[int, bytearray] = {}
    self._pb_waiters: dict[int, asyncio.Future[bytes]] = {}
    self.handshake_ready = asyncio.Event()
    self._reader_task: asyncio.Task[None] | None = None
    self.device_info_gfdi: dict[str, Any] = {}
    self.on_smart_event: Callable[[int, gdi_smart_pb2.Smart, bytes], None] | None = None
    self._pending_push: dict[int, dict[str, Any]] = {}
    self._push_sessions: dict[int, dict[str, Any]] = {}
    self._next_push_sid = 100
    self._last_push_ts = 0

  def _next_seq(self) -> int:
    s = self._seq
    self._seq = (self._seq + 1) & 0x1F
    return s

  @property
  def is_connected(self) -> bool:
    return bool(self.client and self.client.is_connected)

  async def __aenter__(self) -> "InReachClient":
    await self.connect()
    return self

  async def __aexit__(self, *_exc: Any) -> None:
    await self.disconnect()

  async def connect(self) -> None:
    last_err: Exception | None = None
    for attempt in range(3):
      connect_target: Any = self.target_id
      if connect_target is None:
        devs = await scan_garmin_devices(timeout=5.0)
        if not devs:
          raise RuntimeError("No Garmin BLE device found (disconnect phone app if already connected)")
        connect_target = devs[0]["device"]
        self.target_id = devs[0]["address"]
      else:
        dev = await BleakScanner.find_device_by_address(connect_target, timeout=5.0)
        if dev is not None:
          connect_target = dev

      self.client = BleakClient(connect_target, timeout=20.0)
      try:
        await self.client.connect()
        break
      except Exception as exc:
        last_err = exc
        if self.verbose:
          print(f"[BLE] Connect attempt {attempt + 1} failed: {exc}; retrying...", file=sys.stderr, flush=True)
        await asyncio.sleep(1.0)
    else:
      assert last_err is not None
      raise last_err

    mtu = getattr(self.client, "mtu_size", 23)
    if self.verbose:
      print(f"[BLE] Connected to {self.target_id} (ATT MTU={mtu})", file=sys.stderr, flush=True)

    async def write_tx0(data: bytes) -> None:
      assert self.client is not None
      await self.client.write_gatt_char(CHAR_TX_0, data, response=False)

    def on_rx0(_sender: Any, data: bytearray) -> None:
      raw = bytes(data)
      if not raw:
        return
      if raw[0] == 0x00:
        self.ctrl_q.put_nowait(raw)
      elif self.gfdi is not None and (
        (self.gfdi.reliable and (raw[0] & 0x80) and (((raw[0] >> 4) & 0x07) == (self.gfdi.handle & 0x07)))
        or ((not self.gfdi.reliable) and raw[0] == self.gfdi.handle)
      ):
        asyncio.get_running_loop().create_task(self.gfdi.on_rx(raw))

    await self.client.start_notify(CHAR_RX_0, on_rx0)

    await self._ctrl_cmd(write_tx0, b"\x00\x05" + CLIENT_UUID + b"\x00\x00", 0x06)
    resp = await self._ctrl_cmd(write_tx0, b"\x00\x00" + CLIENT_UUID + struct.pack("<HB", 1, 2), 0x01)
    if not resp or len(resp) < 15 or resp[12] != 0:
      raise RuntimeError(f"Failed to register Multi-Link GFDI channel: {resp}")
    self.gfdi = MlrChannel(resp[13], resp[14] != 0, write_tx0, mtu=min(20, mtu - 3))
    self._reader_task = asyncio.create_task(self._rx_loop())
    await asyncio.wait_for(self.handshake_ready.wait(), 6.0)
    await asyncio.sleep(0.25)

    await self._send_messaging_capabilities()

  async def disconnect(self) -> None:
    if self._reader_task:
      self._reader_task.cancel()
      try:
        await self._reader_task
      except asyncio.CancelledError:
        pass
    if self.client and self.client.is_connected:
      try:
        async def write_tx0(data: bytes) -> None:
          assert self.client is not None
          await self.client.write_gatt_char(CHAR_TX_0, data, response=False)
        await self._ctrl_cmd(write_tx0, b"\x00\x05" + CLIENT_UUID + b"\x00\x00", 0x06, timeout=1.5)
      except Exception:
        pass
      await self.client.disconnect()

  async def _ctrl_cmd(self, write_fn: Any, payload: bytes, expect_type: int, timeout: float = 4.0) -> bytes | None:
    while not self.ctrl_q.empty():
      self.ctrl_q.get_nowait()
    await write_fn(payload)
    deadline = asyncio.get_running_loop().time() + timeout
    while True:
      rem = deadline - asyncio.get_running_loop().time()
      if rem <= 0:
        return None
      try:
        pkt = await asyncio.wait_for(self.ctrl_q.get(), rem)
      except TimeoutError:
        return None
      if len(pkt) >= 2 and pkt[1] == expect_type:
        return pkt

  async def read_battery(self) -> int | None:
    assert self.client is not None
    try:
      val = await self.client.read_gatt_char(CHAR_BATTERY)
      return val[0] if val else None
    except Exception:
      return None

  async def request_smart(self, msg: gdi_smart_pb2.Smart, timeout: float = 4.0, label: str = "") -> gdi_smart_pb2.Smart | None:
    """Send a Smart protobuf request (GFDI 5043) and parse the Smart response (GFDI 5044)."""
    assert self.gfdi is not None
    smart_bytes = msg.SerializeToString()
    rid = self._req_id
    self._req_id += 1
    fut: asyncio.Future[bytes] = asyncio.get_running_loop().create_future()
    self._pb_waiters[rid] = fut
    if self.verbose:
      print(f"[TX #{rid}] {label} ({len(smart_bytes)}B)", file=sys.stderr, flush=True)
    hdr = struct.pack("<HIII", rid, 0, len(smart_bytes), len(smart_bytes))
    await self.gfdi.send_gfdi(build_gfdi_packet(5043, hdr + smart_bytes, seq=self._next_seq()))
    try:
      raw = await asyncio.wait_for(fut, timeout)
      if self.verbose:
        print(f"[RX #{rid}] {label} ({len(raw)}B)", file=sys.stderr, flush=True)
      resp = gdi_smart_pb2.Smart()
      resp.ParseFromString(raw)
      return resp
    except TimeoutError:
      self._pb_waiters.pop(rid, None)
      if self.verbose:
        print(f"[RX #{rid}] {label}: TIMEOUT", file=sys.stderr, flush=True)
      return None

  async def send_smart_oneshot(self, msg: gdi_smart_pb2.Smart, label: str = "") -> None:
    assert self.gfdi is not None
    smart_bytes = msg.SerializeToString()
    rid = self._req_id
    self._req_id += 1
    if self.verbose:
      print(f"[TX #{rid} oneshot] {label} ({len(smart_bytes)}B)", file=sys.stderr, flush=True)
    hdr = struct.pack("<HIII", rid, 0, len(smart_bytes), len(smart_bytes))
    await self.gfdi.send_gfdi(build_gfdi_packet(5043, hdr + smart_bytes, seq=self._next_seq()))

  async def send_smart_response(self, rid: int, msg: gdi_smart_pb2.Smart) -> None:
    assert self.gfdi is not None
    smart_bytes = msg.SerializeToString()
    hdr = struct.pack("<HIII", rid, 0, len(smart_bytes), len(smart_bytes))
    await self.gfdi.send_gfdi(build_gfdi_packet(5044, hdr + smart_bytes, seq=self._next_seq()))

  async def _send_messaging_capabilities(self) -> None:
    req = gdi_smart_pb2.Smart()
    cap = req.inreach_messaging_service.capabilities_request.capabilities
    cap.messaging_capabilities = 0x4237F
    cap.address_capabilities = 15
    cap.special_address_capabilities = 7
    cap.min_iris_support_version = 1
    cap.max_iris_support_version = 1
    cap.exclusive_address_capabilities = 1
    cap.endpoint_type = 1
    await self.request_smart(req, timeout=3.0, label="Messaging.Capabilities")

  async def _rx_loop(self) -> None:
    assert self.client is not None and self.gfdi is not None
    while self.client.is_connected:
      frame = await self.gfdi.frames.get()
      parsed = parse_gfdi_frame(frame)
      mtype = parsed.get("msg_type")
      seq = parsed.get("seq")
      payload: bytes = parsed.get("payload", b"")

      if mtype == 5024:
        if len(payload) >= 12:
          pver, prod_id, unit_id, sw_ver = struct.unpack_from("<HHIH", payload, 0)
          self.device_info_gfdi = {
            "gfdi_proto_version": pver,
            "product_id": prod_id,
            "unit_id": unit_id,
            "firmware": f"{sw_ver // 100}.{sw_ver % 100:02d}",
          }
        proto_ver = struct.unpack_from("<H", payload, 0)[0] if len(payload) >= 2 else 150
        proto_flags = 1 if (proto_ver // 100 == 1) else 0

        def lp_str(s: str) -> bytes:
          b = s.encode("utf-8")
          return bytes([len(b)]) + b

        reply = (
          struct.pack("<HBHHIHH", 5024, 0, 150, 0xFFFF, 0xFFFFFFFF, 7791, 0xFFFF)
          + lp_str("open-reach") + lp_str("open-reach") + lp_str("BLE")
          + bytes([proto_flags])
        )
        await self.gfdi.send_gfdi(build_gfdi_packet(5000, reply, seq=seq))

      elif mtype == 5050:
        await self.gfdi.send_gfdi(build_gfdi_packet(5000, struct.pack("<HB", 5050, 0), seq=seq))
        await self.gfdi.send_gfdi(build_gfdi_packet(5050, payload, seq=self._next_seq()))
        self.handshake_ready.set()

      elif mtype in (5043, 5044):
        if len(payload) < 14:
          continue
        rid, data_off, total_len, chunk_len = struct.unpack_from("<HIII", payload, 0)
        chunk = payload[14:14 + chunk_len]
        if data_off == 0 and total_len == chunk_len:
          await self.gfdi.send_gfdi(build_gfdi_packet(5000, struct.pack("<HB", mtype, 0), seq=seq))
          full = chunk
        else:
          ack_pl = struct.pack("<HBHIBB", mtype, 0, rid, data_off, 0, 0)
          await self.gfdi.send_gfdi(build_gfdi_packet(5000, ack_pl, seq=seq))
          buf = self._pb_chunks.setdefault(rid, bytearray(total_len))
          buf[data_off:data_off + len(chunk)] = chunk
          if data_off + len(chunk) < total_len:
            continue
          full = bytes(self._pb_chunks.pop(rid))

        if mtype == 5044:
          waiter = self._pb_waiters.pop(rid, None)
          if waiter and not waiter.done():
            waiter.set_result(full)
            continue

        await self._handle_device_protobuf(rid, full)

      elif mtype == 5052:
        garmin_ts = int(time.time()) - 631065600
        tz_off = -time.timezone if time.daylight == 0 else -time.altzone
        resp_pl = struct.pack("<HBIhBB", 5052, 0, garmin_ts, tz_off // 60, 0, 0)
        await self.gfdi.send_gfdi(build_gfdi_packet(5000, resp_pl, seq=seq))

      elif mtype in (5023, 5030, 5037):
        await self.gfdi.send_gfdi(build_gfdi_packet(5000, struct.pack("<HB", mtype, 0), seq=seq))

  async def _handle_device_protobuf(self, rid: int, full: bytes) -> None:
    smart = gdi_smart_pb2.Smart()
    try:
      smart.ParseFromString(full)
    except Exception:
      return
    if smart.HasField("connectiq_http_service") and smart.connectiq_http_service.HasField("raw_resource_request"):
      if self.verbose:
        print(f"[DEV->HOST #{rid}] Smart.2 HTTP proxy -> replying offline", file=sys.stderr, flush=True)
      resp = gdi_smart_pb2.Smart()
      resp.connectiq_http_service.raw_resource_response.status = gdi_connectiq_http_pb2.RAW_STATUS_UNKNOWN
      resp.connectiq_http_service.raw_resource_response.http_status_code = 0
      await self.send_smart_response(rid, resp)
      return
    if smart.HasField("generic_item_transfer_service"):
      git = smart.generic_item_transfer_service
      if git.HasField("item_list_request"):
        await self._handle_device_item_list_request(rid, git.item_list_request)
        return
      if git.HasField("item_data_request"):
        await self._handle_device_item_data_request(rid, git.item_data_request)
        return
      if git.HasField("cancel_session_request"):
        csr = git.cancel_session_request
        push = self._push_sessions.pop(csr.session_id, None)
        if push:
          push["canceled"] = True
          push["reason"] = csr.reason if csr.HasField("reason") else None
          push["done_event"].set()
        resp = gdi_smart_pb2.Smart()
        resp.generic_item_transfer_service.cancel_session_response.status = (
          gdi_generic_item_transfer_pb2.CancelSessionResponse.SUCCESS
        )
        await self.send_smart_response(rid, resp)
        return
      if git.HasField("session_completed_notification"):
        scn = git.session_completed_notification
        push = self._push_sessions.pop(scn.session_id, None)
        if push:
          push["reason"] = scn.reason
          push["done_event"].set()
        if self.verbose:
          print(f"[DEV->HOST #{rid}] GIT.SessionCompleted sid={scn.session_id} reason={scn.reason}", file=sys.stderr, flush=True)
        return
    if self.on_smart_event:
      self.on_smart_event(rid, smart, full)

  async def _handle_device_item_list_request(
    self,
    rid: int,
    ilr: gdi_generic_item_transfer_pb2.ItemListRequest,
  ) -> None:
    dtype: int | None = None
    if ilr.HasField("config") and ilr.config.HasExtension(gdi_inreach_contacts_pb2.contact_sync_config):
      cfg = ilr.config.Extensions[gdi_inreach_contacts_pb2.contact_sync_config]
      if cfg.HasField("request_info") and cfg.request_info.HasField("data_type"):
        dtype = cfg.request_info.data_type

    push = self._pending_push.get(dtype) if dtype is not None else None
    resp = gdi_smart_pb2.Smart()
    lr = resp.generic_item_transfer_service.item_list_response
    if push is None:
      lr.status = gdi_generic_item_transfer_pb2.ITEM_LIST_NO_ITEMS
      lr.session_id = 0
      await self.send_smart_response(rid, resp)
      return

    sid = ilr.session_id if (ilr.HasField("session_id") and ilr.session_id) else push["session_id"]
    self._push_sessions[sid] = push
    offset = ilr.list_offset if ilr.HasField("list_offset") else 0
    max_refs = ilr.max_item_ref_count if (ilr.HasField("max_item_ref_count") and ilr.max_item_ref_count > 0) else 20
    refs = push["refs"]
    lr.session_id = sid

    if not refs:
      lr.status = gdi_generic_item_transfer_pb2.ITEM_LIST_NO_ITEMS
      push["list_served"] = True
      push["done_event"].set()
    else:
      batch = refs[offset:offset + max_refs]
      lr.status = gdi_generic_item_transfer_pb2.ITEM_LIST_SUCCESS
      lr.max_request_count = 5
      lr.items.extend(batch)
      if offset + len(batch) < len(refs):
        lr.next_list_offset = offset + len(batch)
      else:
        push["list_served"] = True

    if self.verbose:
      print(
        f"[DEV->HOST #{rid}] GIT.ItemList(dtype={dtype}, off={offset}) -> {len(lr.items)} ref(s) sid={sid}",
        file=sys.stderr,
        flush=True,
      )
    await self.send_smart_response(rid, resp)

  async def _handle_device_item_data_request(
    self,
    rid: int,
    idr: gdi_generic_item_transfer_pb2.ItemDataRequest,
  ) -> None:
    push = self._push_sessions.get(idr.session_id)
    resp = gdi_smart_pb2.Smart()
    dr = resp.generic_item_transfer_service.item_data_response
    dr.session_id = idr.session_id
    if push is None:
      dr.status = gdi_generic_item_transfer_pb2.ITEM_DATA_INVALID_SESSION_ID
      await self.send_smart_response(rid, resp)
      return

    dr.status = gdi_generic_item_transfer_pb2.ITEM_DATA_SUCCESS
    dr.max_request_count = 5
    dtype = push["data_type"]
    items_by_key = push["items_by_key"]

    for req_ref in idr.items:
      key: Any = None
      if req_ref.HasExtension(gdi_inreach_contacts_pb2.contact_sync_ref):
        cref = req_ref.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref]
        if dtype == gdi_inreach_contacts_pb2.DATA_CONTACT and cref.HasField("contact_ref"):
          key = uuid_pb_to_str(cref.contact_ref.uuid)
        elif dtype == gdi_inreach_contacts_pb2.DATA_PRESET_MESSAGE and cref.HasField("preset_code"):
          key = cref.preset_code
      if key is None and dtype == gdi_inreach_contacts_pb2.DATA_CONTACT and req_ref.HasField("uuid"):
        key = uuid_pb_to_str(req_ref.uuid)

      item_pb = items_by_key.get(key)
      if item_pb is not None:
        dr.items.add().CopyFrom(item_pb)
        push["data_served"] += 1
      else:
        dr.invalid_items.add().CopyFrom(req_ref)

    if self.verbose:
      print(
        f"[DEV->HOST #{rid}] GIT.ItemData(sid={idr.session_id}, dtype={dtype}) -> {len(dr.items)} item(s)",
        file=sys.stderr,
        flush=True,
      )
    await self.send_smart_response(rid, resp)

  # -------------------------------------------------------------------------
  # Read-Only Device, Account, Plan, Tracking, Weather & Sync APIs
  # -------------------------------------------------------------------------

  async def get_device_account_info(self) -> dict[str, Any]:
    req = gdi_smart_pb2.Smart()
    loc = req.inreach_messaging_service.messaging_status_request.locale
    loc.language_code = "en"
    loc.country_code = "US"
    resp = await self.request_smart(req, label="Messaging.Status")
    out: dict[str, Any] = dict(self.device_info_gfdi)
    if not resp or not resp.inreach_messaging_service.HasField("messaging_status_response"):
      return out
    info = resp.inreach_messaging_service.messaging_status_response
    if info.HasField("inreach_imei"):
      out["imei"] = info.inreach_imei
    if info.HasField("activation_status"):
      out["activation_status"] = ACTIVATION_STATUS_NAMES.get(info.activation_status, str(info.activation_status))
    if info.HasField("customer_uuid"):
      out["account_uuid"] = uuid_pb_to_str(info.customer_uuid)
    if info.HasField("inreach_address"):
      out["inreach_address"] = info.inreach_address
    if info.HasField("phone_number"):
      out["messenger_phone"] = info.phone_number
    if info.transports:
      out["transports"] = [TRANSPORT_TYPE_NAMES.get(t, str(t)) for t in info.transports]
    if info.HasField("friendly_name"):
      out["model_name"] = info.friendly_name
    if info.HasField("unit_id"):
      out["unit_id"] = info.unit_id
    if info.HasField("mailbox_check_status"):
      out["mailbox_check_status"] = MAILBOX_CHECK_STATUS_NAMES.get(
        info.mailbox_check_status, str(info.mailbox_check_status)
      )
    if info.HasField("last_mailbox_check"):
      out["last_mailbox_check"] = fmt_ts(info.last_mailbox_check)
    if info.HasField("emergency_session"):
      es = info.emergency_session
      out["sos_status"] = EMERGENCY_STATUS_NAMES.get(es.status, str(es.status))
      if es.HasField("session_uuid"):
        out["sos_session_uuid"] = uuid_pb_to_str(es.session_uuid)
    return out

  async def get_plan_info(self) -> dict[str, Any]:
    req = gdi_smart_pb2.Smart()
    req.inreach_messaging_service.plan_info_request.include_data_usage = True
    resp = await self.request_smart(req, label="Messaging.PlanInfo")
    out: dict[str, Any] = {}
    if not resp or not resp.inreach_messaging_service.HasField("plan_info_response"):
      return out
    p = resp.inreach_messaging_service.plan_info_response
    if p.HasField("plan_info"):
      out["plan_name"] = p.plan_info.plan_name
      out["plan_id"] = p.plan_info.plan_id
      out["billing_day"] = p.plan_info.billing_day_of_month
    if p.HasField("data_usage"):
      du = p.data_usage
      out["usage_cycle_start"] = fmt_ts(du.time)
      out["text_messages_used"] = du.text_messages_used
      out["presets_used"] = du.presets_used
      out["track_points_used"] = du.track_points_used
    return out

  async def get_tracking_status(self) -> dict[str, Any]:
    req = gdi_smart_pb2.Smart()
    req.inreach_tracking_service.tracking_state_request.SetInParent()
    resp = await self.request_smart(req, label="Tracking.State")
    out: dict[str, Any] = {}
    if not resp or not resp.inreach_tracking_service.HasField("tracking_state_response"):
      return out
    st = resp.inreach_tracking_service.tracking_state_response
    if st.HasField("tracking"):
      out["tracking_state"] = TRACKING_STATE_NAMES.get(st.tracking, str(st.tracking))
    if st.HasField("session_info"):
      si = st.session_info
      out["last_track_start"] = fmt_ts(si.start_time) if si.HasField("start_time") else None
      out["last_track_end"] = fmt_ts(si.last_sent_timestamp) if si.HasField("last_sent_timestamp") else None
      if si.HasField("total_distance_m"):
        out["last_track_distance_m"] = round(si.total_distance_m, 1)
    return out

  async def get_weather_capabilities(self) -> dict[str, Any]:
    req = gdi_smart_pb2.Smart()
    req.inreach_weather_service.capabilities_request.capabilities.SetInParent()
    resp = await self.request_smart(req, label="Weather.Capabilities")
    if not resp or not resp.inreach_weather_service.HasField("capabilities_response"):
      return {}
    cap = resp.inreach_weather_service.capabilities_response.capabilities
    return {
      "max_protocol_version": cap.max_protocol_version if cap.HasField("max_protocol_version") else None,
      "forecast_types": [WEATHER_TYPE_NAMES.get(t, str(t)) for t in cap.forecast_types],
      "forecast_providers": [WEATHER_PROVIDER_NAMES.get(p, str(p)) for p in cap.forecast_providers],
      "sync_forecast_types": [WEATHER_TYPE_NAMES.get(t, str(t)) for t in cap.sync_forecast_types],
    }

  async def list_and_read_messages(
    self,
    since_unix: int = 0,
    until_unix: int | None = None,
    filter_mask: int = MSG_LIST_FILTER_MASK,
    limit: int = 50,
  ) -> list[dict[str, Any]]:
    if until_unix is None:
      until_unix = int(time.time()) + 3600
    req = gdi_smart_pb2.Smart()
    cfg = req.generic_item_transfer_service.item_list_request.config
    ext100 = cfg.Extensions[gdi_inreach_messaging_pb2.messaging_config]
    ext100.mesg_date_range.messaging_capabilities = filter_mask
    ext100.mesg_date_range.date_begin = since_unix
    ext100.mesg_date_range.date_end = until_unix

    resp = await self.request_smart(req, timeout=5.0, label="GIT.ItemList(ext100)")
    if not resp or not resp.generic_item_transfer_service.HasField("item_list_response"):
      return []
    lr = resp.generic_item_transfer_service.item_list_response
    if lr.status != gdi_generic_item_transfer_pb2.ITEM_LIST_SUCCESS or not lr.HasField("session_id"):
      return []

    sid = lr.session_id
    messages: list[dict[str, Any]] = []
    try:
      for ref in list(lr.items)[:limit]:
        mref = ref.Extensions[gdi_inreach_messaging_pb2.messaging_ref]
        if not mref.HasField("mesg_metadata") or not mref.mesg_metadata.HasField("uuid"):
          continue
        u = mref.mesg_metadata.uuid
        ireq = gdi_smart_pb2.Smart()
        ireq.generic_item_transfer_service.item_data_request.session_id = sid
        sel = ireq.generic_item_transfer_service.item_data_request.items.add()
        sel_ext = sel.Extensions[gdi_inreach_messaging_pb2.messaging_ref]
        sel_ext.request_detail.uuid.CopyFrom(u)
        sel_ext.request_detail.metadata_only = False
        iresp = await self.request_smart(ireq, timeout=5.0, label=f"GIT.ItemData({(uuid_pb_to_str(u) or '')[:8]})")
        if not iresp or not iresp.generic_item_transfer_service.HasField("item_data_response"):
          continue
        for item in iresp.generic_item_transfer_service.item_data_response.items:
          mdata = item.Extensions[gdi_inreach_messaging_pb2.messaging_data]
          if mdata.HasField("mesg"):
            messages.append(message_pb_to_dict(mdata.mesg))
    finally:
      done = gdi_smart_pb2.Smart()
      done.generic_item_transfer_service.session_completed_notification.session_id = sid
      done.generic_item_transfer_service.session_completed_notification.reason = gdi_generic_item_transfer_pb2.REASON_COMPLETE
      await self.send_smart_oneshot(done, label=f"GIT.SessionCompleted(sid={sid})")
      await asyncio.sleep(0.15)
    return messages

  async def read_contacts_presets_quicktexts(self, limit: int = 50) -> dict[str, list[Any]]:
    out: dict[str, list[Any]] = {"contacts": [], "presets": [], "quick_texts": []}

    for dtype_id, bucket in (
      (gdi_inreach_contacts_pb2.DATA_CONTACT, "contacts"),
      (gdi_inreach_contacts_pb2.DATA_PRESET_MESSAGE, "presets"),
      (gdi_inreach_contacts_pb2.DATA_QUICK_TEXT, "quick_texts"),
    ):
      req = gdi_smart_pb2.Smart()
      ilr = req.generic_item_transfer_service.item_list_request
      ilr.max_item_ref_count = limit
      ext102 = ilr.config.Extensions[gdi_inreach_contacts_pb2.contact_sync_config]
      ext102.request_info.protocol_version = 1
      fill_uuid_pb(ext102.request_info.app_uuid, APP_SYNC_UUID)
      ext102.request_info.sync_type = gdi_inreach_contacts_pb2.SYNC_FULL
      ext102.request_info.data_type = dtype_id
      ext102.min_transaction_id = 0
      ext102.max_transaction_id = 0xFFFFFFFF
      ext102.low_watermark_timestamp = 0
      ext102.high_watermark_timestamp = int(time.time()) + 3600

      resp = await self.request_smart(req, timeout=5.0, label=f"GIT.ItemList(ext102, {bucket})")
      if not resp or not resp.generic_item_transfer_service.HasField("item_list_response"):
        continue
      lr = resp.generic_item_transfer_service.item_list_response
      if lr.status != gdi_generic_item_transfer_pb2.ITEM_LIST_SUCCESS or not lr.HasField("session_id"):
        continue
      sid = lr.session_id
      refs = list(lr.items)[:limit]
      max_req = max(1, lr.max_request_count or 5)
      try:
        if dtype_id == gdi_inreach_contacts_pb2.DATA_QUICK_TEXT:
          for r in refs:
            cref = r.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref]
            if cref.HasField("quick_text") and cref.quick_text.text:
              out["quick_texts"].append(cref.quick_text.text)
        else:
          for i in range(0, len(refs), max_req):
            batch = refs[i:i + max_req]
            ireq = gdi_smart_pb2.Smart()
            ireq.generic_item_transfer_service.item_data_request.session_id = sid
            ireq.generic_item_transfer_service.item_data_request.items.extend(batch)
            iresp = await self.request_smart(ireq, timeout=5.0, label=f"GIT.ItemData(ext102, {bucket}, {i})")
            if not iresp or not iresp.generic_item_transfer_service.HasField("item_data_response"):
              continue
            for item in iresp.generic_item_transfer_service.item_data_response.items:
              cdata = item.Extensions[gdi_inreach_contacts_pb2.contact_sync_data]
              if cdata.HasField("contact"):
                out["contacts"].append(contact_pb_to_dict(cdata.contact))
              elif cdata.HasField("preset_message"):
                out["presets"].append(preset_pb_to_dict(cdata.preset_message))
      finally:
        done = gdi_smart_pb2.Smart()
        done.generic_item_transfer_service.session_completed_notification.session_id = sid
        done.generic_item_transfer_service.session_completed_notification.reason = gdi_generic_item_transfer_pb2.REASON_COMPLETE
        await self.send_smart_oneshot(done, label=f"GIT.SessionCompleted(sid={sid})")
        await asyncio.sleep(0.1)
    return out

  async def read_tracks(self, limit: int = 20) -> list[dict[str, Any]]:
    req = gdi_smart_pb2.Smart()
    ilr = req.generic_item_transfer_service.item_list_request
    ilr.max_item_ref_count = limit
    ilr.config.Extensions[gdi_inreach_tracking_pb2.tracking_config].SetInParent()

    resp = await self.request_smart(req, timeout=5.0, label="GIT.ItemList(ext101)")
    if not resp or not resp.generic_item_transfer_service.HasField("item_list_response"):
      return []
    lr = resp.generic_item_transfer_service.item_list_response
    if lr.status != gdi_generic_item_transfer_pb2.ITEM_LIST_SUCCESS or not lr.HasField("session_id"):
      return []
    sid = lr.session_id
    refs = list(lr.items)[:limit]
    max_req = max(1, lr.max_request_count or 5)
    points: list[dict[str, Any]] = []
    try:
      for i in range(0, len(refs), max_req):
        batch = refs[i:i + max_req]
        ireq = gdi_smart_pb2.Smart()
        ireq.generic_item_transfer_service.item_data_request.session_id = sid
        ireq.generic_item_transfer_service.item_data_request.items.extend(batch)
        iresp = await self.request_smart(ireq, timeout=5.0, label=f"GIT.ItemData(ext101, {i})")
        if not iresp or not iresp.generic_item_transfer_service.HasField("item_data_response"):
          continue
        for item in iresp.generic_item_transfer_service.item_data_response.items:
          tdata = item.Extensions[gdi_inreach_tracking_pb2.tracking_data]
          if tdata.HasField("tracking_point"):
            points.append(track_location_pb_to_dict(tdata.tracking_point))
    finally:
      done = gdi_smart_pb2.Smart()
      done.generic_item_transfer_service.session_completed_notification.session_id = sid
      done.generic_item_transfer_service.session_completed_notification.reason = gdi_generic_item_transfer_pb2.REASON_COMPLETE
      await self.send_smart_oneshot(done, label=f"GIT.SessionCompleted(sid={sid})")
      await asyncio.sleep(0.1)
    return points

  async def subscribe_messaging(self) -> bool:
    req = gdi_smart_pb2.Smart()
    sub = req.inreach_messaging_service.messaging_subscribe_request
    sub.want_mailbox_check_status = True
    sub.want_message_status = True
    sub.want_message_received = True
    sub.want_emergency_message_status = True
    sub.want_activation_status = True
    sub.want_attachment_transfer = True
    sub.want_activation_step = True
    sub.want_plan_info = True
    sub.want_delete_all = True
    sub.want_plan_change = True
    sub.want_plan_price_info = True
    resp = await self.request_smart(req, timeout=4.0, label="Messaging.Subscribe")
    if not resp or not resp.inreach_messaging_service.HasField("messaging_subscribe_response"):
      return False
    return resp.inreach_messaging_service.messaging_subscribe_response.status == 1

  # -------------------------------------------------------------------------
  # Casual Outbound Messaging (Non-Emergency Only)
  # -------------------------------------------------------------------------

  async def check_recipient(self, address: str) -> dict[str, Any]:
    req = gdi_smart_pb2.Smart()
    msr = req.inreach_messaging_service.message_size_request
    msr.type = gdi_inreach_messaging_pb2.CASUAL
    msr.addresses.append(address)
    msr.group_type = gdi_inreach_messaging_pb2.POST
    resp = await self.request_smart(req, timeout=4.0, label="Messaging.MessageSize")
    if not resp or not resp.inreach_messaging_service.HasField("message_size_response"):
      return {"ok": False}
    r = resp.inreach_messaging_service.message_size_response
    return {
      "ok": r.status == 1,
      "status": r.status,
      "max_chars": r.max_size if r.HasField("max_size") else 160,
      "max_addresses_size": r.max_addresses_size if r.HasField("max_addresses_size") else None,
      "addresses_size": r.addresses_size if r.HasField("addresses_size") else None,
    }

  async def send_message(self, address: str, text: str, include_location: bool = True) -> dict[str, Any]:
    """Queue a casual (non-emergency) outbound text message via Smart.29 -> field 9."""
    now_unix = int(time.time())
    req = gdi_smart_pb2.Smart()
    msg = req.inreach_messaging_service.send_message_request.message
    u_str = fill_garmin_msg_uuid(msg.uuid, now_unix)
    msg.is_ota_uuid = True
    tm = msg.text_mesg
    tm.type = gdi_inreach_messaging_pb2.CASUAL
    tm.addresses.append(address)
    tm.text = text
    tm.create_time = now_unix
    if include_location:
      tm.supply_location = True
    tm.group_type = gdi_inreach_messaging_pb2.POST

    resp = await self.request_smart(req, timeout=6.0, label="Messaging.SendMessage")
    if not resp or not resp.inreach_messaging_service.HasField("send_message_response"):
      return {"ok": False, "error": "no response"}
    r = resp.inreach_messaging_service.send_message_response
    return {
      "ok": r.status == 1,
      "status": r.status,
      "uuid": uuid_pb_to_str(r.uuid) if r.HasField("uuid") else u_str,
      "sent_unix": now_unix,
      "supply_location": include_location,
    }

  async def send_preset(self, preset_code: int, include_location: bool = True) -> dict[str, Any]:
    """Queue a Check-In / Preset message (codes 1..3) via Smart.29 -> field 9 (Message.preset_mesg_id)."""
    now_unix = int(time.time())
    req = gdi_smart_pb2.Smart()
    msg = req.inreach_messaging_service.send_message_request.message
    u_str = fill_garmin_msg_uuid(msg.uuid, now_unix)
    msg.is_ota_uuid = True
    msg.preset_mesg_id = int(preset_code)
    tm = msg.text_mesg
    tm.create_time = now_unix
    if include_location:
      tm.supply_location = True

    resp = await self.request_smart(req, timeout=6.0, label=f"Messaging.SendPreset(code={preset_code})")
    if not resp or not resp.inreach_messaging_service.HasField("send_message_response"):
      return {"ok": False, "error": "no response"}
    r = resp.inreach_messaging_service.send_message_response
    return {
      "ok": r.status == 1,
      "status": r.status,
      "preset_code": int(preset_code),
      "uuid": uuid_pb_to_str(r.uuid) if r.HasField("uuid") else u_str,
      "sent_unix": now_unix,
      "supply_location": include_location,
    }

  async def trigger_mailbox_check(self) -> dict[str, Any]:
    """Trigger an Iridium satellite mailbox check via Smart.29 -> field 5."""
    req = gdi_smart_pb2.Smart()
    req.inreach_messaging_service.mailbox_check_request.SetInParent()
    resp = await self.request_smart(req, timeout=5.0, label="Messaging.MailboxCheck")
    if not resp or not resp.inreach_messaging_service.HasField("mailbox_check_response"):
      return {"ok": False, "error": "no response"}
    st = resp.inreach_messaging_service.mailbox_check_response.status
    return {"ok": st == 1, "status": st}

  # -------------------------------------------------------------------------
  # Host -> Device Push Sync (Smart.32 SyncRequest + Reverse Smart.31 ext102)
  # -------------------------------------------------------------------------

  def _next_push_timestamp(self) -> int:
    ts = max(int(time.time()), self._last_push_ts + 1)
    self._last_push_ts = ts
    return ts

  async def _push_contact_sync(
    self,
    data_type: int,
    refs: list[gdi_generic_item_transfer_pb2.GenericItemReference],
    items_by_key: dict[Any, gdi_generic_item_transfer_pb2.GenericItemData],
    *,
    label: str,
    timeout: float = 12.0,
    include_tx_id: bool = False,
  ) -> dict[str, Any]:
    sid = self._next_push_sid
    self._next_push_sid += 1
    done_event = asyncio.Event()
    push_state: dict[str, Any] = {
      "data_type": data_type,
      "session_id": sid,
      "refs": refs,
      "items_by_key": items_by_key,
      "done_event": done_event,
      "list_served": False,
      "data_served": 0,
      "canceled": False,
      "reason": None,
    }
    self._pending_push[data_type] = push_state
    try:
      ts = self._next_push_timestamp()
      status = 0
      for bump in (0, 60):
        req = gdi_smart_pb2.Smart()
        sr = req.inreach_contact_sync_service.sync_request
        sr.request_info.protocol_version = 1
        fill_uuid_pb(sr.request_info.app_uuid, APP_SYNC_UUID)
        sr.request_info.sync_type = gdi_inreach_contacts_pb2.SYNC_FULL
        sr.request_info.data_type = data_type
        sr.timestamp = ts + bump
        if include_tx_id:
          sr.ending_transaction_id = ts + bump

        resp = await self.request_smart(req, timeout=5.0, label=f"ContactSync.Sync({label})")
        if not resp or not resp.inreach_contact_sync_service.HasField("sync_response"):
          return {"ok": False, "error": "No SyncResponse from device"}
        status = resp.inreach_contact_sync_service.sync_response.status
        if status == gdi_inreach_contacts_pb2.SYNC_STATUS_UP_TO_DATE and bump == 0:
          continue
        break

      st_name = CONTACT_SYNC_STATUS_NAMES.get(status, str(status))
      if status != gdi_inreach_contacts_pb2.SYNC_STATUS_OK:
        return {"ok": False, "status": status, "status_name": st_name, "error": f"SyncRequest rejected: {st_name}"}

      try:
        await asyncio.wait_for(done_event.wait(), timeout=timeout)
      except TimeoutError:
        if not push_state["list_served"]:
          return {"ok": False, "status": status, "error": "Timed out waiting for device to pull updated items"}

      return {
        "ok": not push_state["canceled"],
        "status": status,
        "status_name": st_name,
        "pushed_count": len(refs),
        "items_served": push_state["data_served"],
        "list_served": push_state["list_served"],
        "reason": push_state["reason"],
      }
    finally:
      self._pending_push.pop(data_type, None)
      self._push_sessions.pop(sid, None)

  async def push_quick_texts(self, quick_texts: list[str], timeout: float = 12.0) -> dict[str, Any]:
    """Push a full Quick Texts list to the inReach via Smart.32 + reverse Smart.31 ext102."""
    refs: list[gdi_generic_item_transfer_pb2.GenericItemReference] = []
    for text in quick_texts:
      t = str(text).strip()
      if not t:
        continue
      ref = gdi_generic_item_transfer_pb2.GenericItemReference()
      ref.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref].quick_text.text = t
      refs.append(ref)
    return await self._push_contact_sync(
      gdi_inreach_contacts_pb2.DATA_QUICK_TEXT,
      refs,
      {},
      label="QUICK_TEXT",
      timeout=timeout,
    )

  async def push_presets(self, presets: list[dict[str, Any]], timeout: float = 12.0) -> dict[str, Any]:
    """Push Preset / Check-In entries to the inReach via Smart.32 + reverse Smart.31 ext102."""
    refs: list[gdi_generic_item_transfer_pb2.GenericItemReference] = []
    items_by_key: dict[int, gdi_generic_item_transfer_pb2.GenericItemData] = {}
    for idx, p in enumerate(presets, 1):
      code = int(p.get("code") if p.get("code") is not None else idx)
      ref = gdi_generic_item_transfer_pb2.GenericItemReference()
      ref.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref].preset_code = code
      refs.append(ref)

      item = gdi_generic_item_transfer_pb2.GenericItemData()
      fill_preset_pb(item.Extensions[gdi_inreach_contacts_pb2.contact_sync_data].preset_message, {**p, "code": code})
      items_by_key[code] = item

    return await self._push_contact_sync(
      gdi_inreach_contacts_pb2.DATA_PRESET_MESSAGE,
      refs,
      items_by_key,
      label="PRESET_MESSAGE",
      timeout=timeout,
    )

  async def push_contacts(
    self,
    contacts: list[dict[str, Any]],
    deleted_uuids: list[str] | None = None,
    timeout: float = 15.0,
  ) -> dict[str, Any]:
    """Push Contacts (add/edit/delete) to the inReach via Smart.32 + reverse Smart.31 ext102."""
    now_unix = self._next_push_timestamp()
    refs: list[gdi_generic_item_transfer_pb2.GenericItemReference] = []
    items_by_key: dict[str, gdi_generic_item_transfer_pb2.GenericItemData] = {}

    for raw_c in contacts:
      c = normalize_contact_dict(raw_c, now_unix)
      ref = gdi_generic_item_transfer_pb2.GenericItemReference()
      fill_uuid_pb(ref.uuid, uuid_mod.UUID(c["uuid"]))
      fill_contact_ref_pb(
        ref.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref].contact_ref,
        c,
        deleted=False,
        now_unix=now_unix,
      )
      refs.append(ref)

      item = gdi_generic_item_transfer_pb2.GenericItemData()
      fill_contact_pb(item.Extensions[gdi_inreach_contacts_pb2.contact_sync_data].contact, c, now_unix=now_unix)
      items_by_key[c["uuid"]] = item

    for del_u in deleted_uuids or []:
      try:
        u_obj = uuid_mod.UUID(str(del_u).strip())
      except ValueError:
        continue
      ref = gdi_generic_item_transfer_pb2.GenericItemReference()
      fill_uuid_pb(ref.uuid, u_obj)
      fill_contact_ref_pb(
        ref.Extensions[gdi_inreach_contacts_pb2.contact_sync_ref].contact_ref,
        {"uuid": str(u_obj)},
        deleted=True,
        now_unix=now_unix,
      )
      refs.append(ref)

    return await self._push_contact_sync(
      gdi_inreach_contacts_pb2.DATA_CONTACT,
      refs,
      items_by_key,
      label="CONTACT",
      timeout=timeout,
      include_tx_id=True,
    )
