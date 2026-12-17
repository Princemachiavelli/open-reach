"""Offline unit tests for open-reach framing, canonical protobuf schemas, models, and Web UI."""
from __future__ import annotations

import asyncio
import json
import unittest
import urllib.request
import uuid as uuid_mod

from openreach.framing import (
  build_gfdi_packet,
  cobs_decode,
  cobs_encode,
  crc16_arc,
  decode_mlr_header,
  encode_mlr_header,
  parse_gfdi_frame,
)
from openreach.protobuf import deg_to_sc, format_gdi_uuid, make_garmin_msg_uuid, sc_to_deg

try:
  from openreach.models import (
    contact_pb_to_dict,
    decode_mediums,
    decode_message_status,
    fill_garmin_msg_uuid,
    fill_uuid_pb,
    message_pb_to_dict,
    track_location_pb_to_dict,
    uuid_pb_to_str,
  )
  from openreach.pb import (
    gdi_connectiq_http_pb2,
    gdi_core_pb2,
    gdi_generic_item_transfer_pb2,
    gdi_inreach_aux_pb2,
    gdi_inreach_contacts_pb2,
    gdi_inreach_messaging_pb2,
    gdi_inreach_tracking_pb2,
    gdi_inreach_weather_pb2,
    gdi_smart_pb2,
  )
  HAS_PROTOBUF = True
except ImportError:
  HAS_PROTOBUF = False


class TestFraming(unittest.TestCase):
  def test_crc16_arc_known_vector(self) -> None:
    self.assertEqual(crc16_arc(b"123456789"), 0xBB3D)

  def test_cobs_roundtrip(self) -> None:
    for sample in (b"", b"\x00", b"\x00\x00", b"hello", b"\x01\x00\x02\x00\x03", bytes(range(256)) * 2):
      enc = cobs_encode(sample)
      self.assertTrue(enc.startswith(b"\x00") and enc.endswith(b"\x00"))
      self.assertNotIn(0, enc[1:-1])
      self.assertEqual(cobs_decode(enc[1:-1]), sample)

  def test_mlr_header_roundtrip(self) -> None:
    for handle in (0, 4, 7):
      for req in (0, 1, 31, 63):
        for seq in (0, 1, 42, 63):
          hdr = encode_mlr_header(0x80 | handle, req, seq)
          self.assertEqual(len(hdr), 2)
          self.assertTrue(hdr[0] & 0x80)
          self.assertEqual(decode_mlr_header(hdr), (handle, req, seq))

  def test_gfdi_compact_and_crc(self) -> None:
    pkt = build_gfdi_packet(5043, b"\x01\x02\x03\x04", seq=17)
    parsed = parse_gfdi_frame(pkt)
    self.assertTrue(parsed["crc_ok"])
    self.assertEqual(parsed["msg_type"], 5043)
    self.assertEqual(parsed["msg_name"], "PROTOBUF_REQUEST")
    self.assertEqual(parsed["seq"], 17)
    self.assertEqual(parsed["payload"], b"\x01\x02\x03\x04")

  def test_scpoint_zigzag_and_uuid(self) -> None:
    lat, lon = 37.7749, -122.4194
    self.assertAlmostEqual(sc_to_deg(deg_to_sc(lat)), lat, places=5)
    self.assertAlmostEqual(sc_to_deg(deg_to_sc(lon)), lon, places=5)
    ts = 1700000000
    hi, lo, raw = make_garmin_msg_uuid(ts)
    self.assertEqual(hi >> 32, ts)
    self.assertEqual(uuid_mod.UUID(format_gdi_uuid(raw)).int, (hi << 64) | lo)


@unittest.skipUnless(HAS_PROTOBUF, "google.protobuf not installed in this Python env")
class TestCanonicalProtobufAndModels(unittest.TestCase):
  def test_send_message_with_supply_location_roundtrip(self) -> None:
    smart = gdi_smart_pb2.Smart()
    msg = smart.inreach_messaging_service.send_message_request.message
    u_str = fill_garmin_msg_uuid(msg.uuid, 1700000100)
    msg.is_ota_uuid = True
    msg.status = 0
    msg.mediums = 1
    msg.unit_id = 1234567890
    tm = msg.text_mesg
    tm.type = gdi_inreach_messaging_pb2.CASUAL
    tm.addresses.append("+15551234567")
    tm.text = "Hello satellite with GPS"
    tm.create_time = 1700000100
    tm.modified_time = 1700000160
    tm.supply_location = True
    tm.group_type = gdi_inreach_messaging_pb2.POST
    tm.gps_fix = 5
    tm.location.lat = int(round(37.7749 * ((1 << 31) / 180.0)))
    tm.location.lon = int(round(-122.4194 * ((1 << 31) / 180.0)))
    tm.altitude = 42.5

    wire = smart.SerializeToString()
    parsed = gdi_smart_pb2.Smart()
    parsed.ParseFromString(wire)
    pmsg = parsed.inreach_messaging_service.send_message_request.message
    self.assertTrue(pmsg.text_mesg.supply_location)

    d = message_pb_to_dict(pmsg)
    self.assertEqual(d["uuid"], u_str)
    self.assertEqual(d["direction"], "OUTBOUND")
    self.assertEqual(d["address"], "+15551234567")
    self.assertEqual(d["state"], "SENT")
    self.assertEqual(d["transport"], "SATELLITE")
    self.assertEqual(d["fix"], "THREE_D")
    self.assertAlmostEqual(d["lat"], 37.7749, places=4)
    self.assertAlmostEqual(d["lon"], -122.4194, places=4)
    self.assertEqual(d["alt_m"], 42.5)

  def test_all_git_extensions_roundtrip(self) -> None:
    # ext100 Messaging
    s = gdi_smart_pb2.Smart()
    ext100 = s.generic_item_transfer_service.item_list_request.config.Extensions[gdi_inreach_messaging_pb2.messaging_config]
    ext100.mesg_date_range.messaging_capabilities = 0x213F
    ext100.mesg_date_range.date_begin = 100
    ext100.mesg_date_range.date_end = 200
    s2 = gdi_smart_pb2.Smart()
    s2.ParseFromString(s.SerializeToString())
    back = s2.generic_item_transfer_service.item_list_request.config.Extensions[gdi_inreach_messaging_pb2.messaging_config]
    self.assertEqual(back.mesg_date_range.messaging_capabilities, 0x213F)

    # ext102 Contact & ext101 Track
    c = gdi_inreach_contacts_pb2.Contact()
    fill_uuid_pb(c.uuid, uuid_mod.UUID("00000000-0000-0000-0000-000000000001"))
    c.first_name = "Jane"
    c.last_name = "Doe"
    c.mobile = "+15551234567"
    dc = contact_pb_to_dict(c)
    self.assertEqual(dc["name"], "Jane Doe")
    self.assertEqual(dc["mobile"], "+15551234567")

    loc = gdi_core_pb2.Location()
    loc.position.lat = int(round(37.7749 * ((1 << 31) / 180.0)))
    loc.position.lon = int(round(-122.4194 * ((1 << 31) / 180.0)))
    loc.timestamp = 1700000000
    loc.gps_fix = 5
    dt = track_location_pb_to_dict(loc)
    self.assertAlmostEqual(dt["lat"], 37.7749, places=4)
    self.assertEqual(dt["fix"], "THREE_D")

    # Verify auxiliary services compile & serialize cleanly (Smart.2, 50, 53, 68, 77, 93)
    s_aux = gdi_smart_pb2.Smart()
    s_aux.connectiq_http_service.raw_resource_response.status = gdi_connectiq_http_pb2.RAW_STATUS_UNKNOWN
    s_aux.inreach_calls_service.subscribe_request.want_call_updated = True
    s_aux.inreach_chat_event_sync_service.subscribe_request.want_chat_events_updated = True
    self.assertGreater(len(s_aux.SerializeToString()), 0)

  def test_status_and_mediums_bitmasks(self) -> None:
    self.assertEqual(decode_message_status(0), "SENT")
    self.assertEqual(decode_message_status(2), "PENDING")
    self.assertEqual(decode_message_status(3), "UNREAD+PENDING")
    self.assertEqual(decode_mediums(1), "SATELLITE")
    self.assertEqual(decode_mediums(2), "INTERNET")
    self.assertEqual(decode_mediums(3), "SATELLITE+INTERNET")

  def test_web_ui_demo_endpoints(self) -> None:
    try:
      from openreach.web_ui import WebAppController, create_web_server
    except ImportError:
      self.skipTest("bleak not installed in this Python env")

    async def _run() -> None:
      ctrl = WebAppController(demo=True)
      srv = await create_web_server(ctrl, host="127.0.0.1", port=0)
      port = srv.sockets[0].getsockname()[1]
      try:
        async def fetch(path: str, method: str = "GET", body: bytes | None = None) -> tuple[int, bytes]:
          def _sync() -> tuple[int, bytes]:
            req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", data=body, method=method)
            if body is not None:
              req.add_header("Content-Type", "application/json")
            with urllib.request.urlopen(req, timeout=5) as r:
              return r.status, r.read()
          return await asyncio.to_thread(_sync)

        st, html_body = await fetch("/")
        self.assertEqual(st, 200)
        self.assertIn(b"open-reach", html_body)
        self.assertIn(b"btn-sidebar-toggle", html_body)
        self.assertIn(b"sidebar-collapsed", html_body)
        self.assertIn(b"@media (max-width: 768px)", html_body)

        st, state_raw = await fetch("/api/state")
        self.assertEqual(st, 200)
        state = json.loads(state_raw)
        self.assertTrue(state["demo_mode"])
        self.assertEqual(state["device"]["sos_status"], "OFF")
        self.assertEqual(len(state["messages"]), 2)

        st, gpx_raw = await fetch("/api/tracks.gpx")
        self.assertEqual(st, 200)
        self.assertIn(b"<gpx", gpx_raw)
        self.assertIn(b"<trkpt", gpx_raw)

        st, send_raw = await fetch(
          "/api/send",
          method="POST",
          body=json.dumps({"to": "+15551234567", "text": "Demo GPS msg", "include_location": True}).encode(),
        )
        self.assertEqual(st, 200)
        send_res = json.loads(send_raw)
        self.assertTrue(send_res["ok"])
        self.assertEqual(len(ctrl.state["messages"]), 3)

        # Quick Texts edit endpoint
        st, qt_raw = await fetch(
          "/api/quick_texts",
          method="POST",
          body=json.dumps({"quick_texts": ["Made camp", "Heading down"]}).encode(),
        )
        self.assertEqual(st, 200)
        self.assertEqual(json.loads(qt_raw)["quick_texts"], ["Made camp", "Heading down"])
        self.assertEqual(ctrl.state["quick_texts"], ["Made camp", "Heading down"])

        # Presets edit endpoint
        st, pr_raw = await fetch(
          "/api/presets",
          method="POST",
          body=json.dumps({
            "presets": [{"code": 1, "text": "Checking in", "addresses": ["+15559990000"]}]
          }).encode(),
        )
        self.assertEqual(st, 200)
        self.assertEqual(json.loads(pr_raw)["presets"][0]["addresses"], ["+15559990000"])

        # Contacts add/edit/delete endpoint
        st, ct_raw = await fetch(
          "/api/contacts",
          method="POST",
          body=json.dumps({
            "contacts": [{"first_name": "Sam", "last_name": "Peak", "mobile": "+15558887777"}],
            "deleted_uuids": ["00000000-0000-4000-8000-000000000101"],
          }).encode(),
        )
        self.assertEqual(st, 200)
        self.assertEqual(len(ctrl.state["contacts"]), 1)
        self.assertEqual(ctrl.state["contacts"][0]["name"], "Sam Peak")
        self.assertTrue(ctrl.state["contacts"][0]["uuid"])

        # Mailbox check endpoint
        st, mb_raw = await fetch("/api/mailbox_check", method="POST", body=b"{}")
        self.assertEqual(st, 200)
        self.assertTrue(json.loads(mb_raw)["ok"])

        # Send Check-In / Preset endpoint
        st, sp_raw = await fetch(
          "/api/send_preset",
          method="POST",
          body=json.dumps({"code": 1, "include_location": True}).encode(),
        )
        self.assertEqual(st, 200)
        sp_res = json.loads(sp_raw)
        self.assertTrue(sp_res["ok"])
        self.assertEqual(sp_res["preset_code"], 1)
        self.assertEqual(ctrl.state["messages"][-1]["preset_mesg_id"], 1)
      finally:
        srv.close()
        await srv.wait_closed()

    asyncio.run(_run())

  def test_contact_sync_reverse_push_protocol(self) -> None:
    try:
      from openreach.client import InReachClient
    except ImportError:
      self.skipTest("bleak not installed in this Python env")

    async def _run() -> None:
      cli = InReachClient(target_id="MOCK")
      sent_responses: list[gdi_smart_pb2.Smart] = []

      async def fake_send_smart_response(_rid: int, msg: gdi_smart_pb2.Smart) -> None:
        sent_responses.append(msg)

      async def fake_request_smart(msg: gdi_smart_pb2.Smart, timeout: float = 4.0, label: str = "") -> gdi_smart_pb2.Smart:
        sr = msg.inreach_contact_sync_service.sync_request
        dtype = sr.request_info.data_type
        # Simulate device replying OK then pulling via reverse GIT 31.3 -> 31.5 -> 31.11
        async def _device_pull() -> None:
          await asyncio.sleep(0.01)
          # 1) Device sends ItemListRequest (31.3)
          ilr_msg = gdi_smart_pb2.Smart()
          ilr = ilr_msg.generic_item_transfer_service.item_list_request
          ilr.max_item_ref_count = 10
          ext = ilr.config.Extensions[gdi_inreach_contacts_pb2.contact_sync_config]
          ext.request_info.CopyFrom(sr.request_info)
          sent_responses.clear()
          await cli._handle_device_protobuf(10, ilr_msg.SerializeToString())
          lr = sent_responses[-1].generic_item_transfer_service.item_list_response
          self.assertEqual(lr.status, gdi_generic_item_transfer_pb2.ITEM_LIST_SUCCESS)
          sid = lr.session_id

          # 2) For contacts & presets, device requests full data (31.5)
          if dtype in (gdi_inreach_contacts_pb2.DATA_CONTACT, gdi_inreach_contacts_pb2.DATA_PRESET_MESSAGE):
            idr_msg = gdi_smart_pb2.Smart()
            idr = idr_msg.generic_item_transfer_service.item_data_request
            idr.session_id = sid
            idr.items.extend(lr.items)
            await cli._handle_device_protobuf(11, idr_msg.SerializeToString())
            dr = sent_responses[-1].generic_item_transfer_service.item_data_response
            self.assertEqual(dr.status, gdi_generic_item_transfer_pb2.ITEM_DATA_SUCCESS)
            self.assertGreater(len(dr.items), 0)

          # 3) Device sends SessionCompletedNotification (31.11)
          done_msg = gdi_smart_pb2.Smart()
          done_msg.generic_item_transfer_service.session_completed_notification.session_id = sid
          done_msg.generic_item_transfer_service.session_completed_notification.reason = gdi_generic_item_transfer_pb2.REASON_COMPLETE
          await cli._handle_device_protobuf(12, done_msg.SerializeToString())

        asyncio.create_task(_device_pull())
        ok_resp = gdi_smart_pb2.Smart()
        ok_resp.inreach_contact_sync_service.sync_response.status = gdi_inreach_contacts_pb2.SYNC_STATUS_OK
        return ok_resp

      cli.send_smart_response = fake_send_smart_response  # type: ignore[method-assign]
      cli.request_smart = fake_request_smart  # type: ignore[method-assign]

      r_qt = await cli.push_quick_texts(["On trail", "At camp"])
      self.assertTrue(r_qt["ok"])
      self.assertEqual(r_qt["pushed_count"], 2)

      r_pr = await cli.push_presets([{"code": 1, "text": "Checking in", "addresses": ["+15551234567"]}])
      self.assertTrue(r_pr["ok"])
      self.assertEqual(r_pr["items_served"], 1)

      r_ct = await cli.push_contacts(
        [{"first_name": "Jane", "last_name": "Doe", "mobile": "+15551234567"}],
        deleted_uuids=["00000000-0000-4000-8000-000000000999"],
      )
      self.assertTrue(r_ct["ok"])
      self.assertEqual(r_ct["pushed_count"], 2)
      self.assertEqual(r_ct["items_served"], 1)

    asyncio.run(_run())


if __name__ == "__main__":
  unittest.main()
