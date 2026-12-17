"""Command-line interface for open-reach."""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time

from .client import InReachClient, scan_garmin_devices
from .models import (
  EMERGENCY_STATUS_NAMES,
  decode_mediums,
  decode_message_status,
  message_pb_to_dict,
  uuid_pb_to_str,
)
from .pb import gdi_smart_pb2
from .protobuf import SMART_SERVICES, fmt_ts, pb_try_parse
from .web_ui import run_web_ui


async def cmd_scan(args: argparse.Namespace) -> None:
  devs = await scan_garmin_devices(timeout=args.timeout)
  clean = [{k: v for k, v in d.items() if k != "device"} for d in devs]
  if args.json:
    print(json.dumps(clean, indent=2))
    return
  if not clean:
    print("No Garmin BLE devices found. (If paired to a phone, disconnect Bluetooth on the phone first.)")
    return
  for d in clean:
    ml = " [Multi-Link]" if d["has_multilink_uuid"] else ""
    print(f"{d['address']}  {d['name']:24s}  RSSI={d['rssi']}  mfr={','.join(d['manufacturer_ids'])}{ml}")


async def cmd_info(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    batt = await dev.read_battery()
    info = await dev.get_device_account_info()
    plan = await dev.get_plan_info()
    trk = await dev.get_tracking_status()
    data = {"battery_pct": batt, "device": info, "plan": plan, "tracking": trk}
    if args.json:
      print(json.dumps(data, indent=2))
      return
    print(f"Model:           {info.get('model_name', 'Garmin inReach')}")
    print(f"Firmware:        {info.get('firmware', '?')}  (Product ID: {info.get('product_id', '?')})")
    print(f"Unit ID:         {info.get('unit_id', '?')}")
    print(f"Battery:         {batt}%")
    print(f"IMEI:            {info.get('imei', '?')}")
    print(f"Activation:      {info.get('activation_status', '?')}")
    print(f"Transports:      {', '.join(info.get('transports', [])) or '?'}")
    print(f"Account UUID:    {info.get('account_uuid', '?')}")
    print(f"inReach Address: {info.get('inreach_address', '?')}")
    print(f"Messenger Phone: {info.get('messenger_phone', '?')}")
    print(f"Plan:            {plan.get('plan_name', '?')} (cycle start: {plan.get('usage_cycle_start', '?')})")
    print(f"SOS Status:      {info.get('sos_status', '?')}")
    print(f"Tracking:        {trk.get('tracking_state', '?')} (last end: {trk.get('last_track_end', '-')})")


async def cmd_messages(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    since = int(time.time()) - args.days * 86400 if args.days is not None else 0
    msgs = await dev.list_and_read_messages(since_unix=since, limit=args.limit)
    msgs.sort(key=lambda m: m.get("created_unix") or 0)
    if args.json:
      print(json.dumps(msgs, indent=2))
      return
    if not msgs:
      print("No messages found on device.")
      return
    print(f"Found {len(msgs)} message(s) on device:\n")
    for i, m in enumerate(msgs, 1):
      loc = f"  GPS=({m['lat']}, {m['lon']}, {m['alt_m']}m)" if m["lat"] is not None else ""
      mod = f"  updated={m['modified']}" if m.get("modified") and m["modified"] != m["created"] else ""
      arrow = "<-" if m["direction"] == "INBOUND" else "->"
      print(f"[{i}] {m['created']}  {m['direction']:8s} {arrow} {m['address']}  [{m['state']} via {m['transport']}]{mod}{loc}")
      print(f"    {m['text']}")
      print(f"    uuid={m['uuid']}")


async def cmd_contacts(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    res = await dev.read_contacts_presets_quicktexts(limit=args.limit)
    if args.json:
      print(json.dumps(res, indent=2))
      return
    print(f"=== Contacts ({len(res['contacts'])}) ===")
    for c in res["contacts"]:
      parts = [x for x in (c.get("mobile"), c.get("email"), c.get("inreach")) if x]
      print(f"  - {c.get('name')}: {', '.join(parts) or '(no addresses)'}")
    print(f"\n=== Check-In / Preset Messages ({len(res['presets'])}) ===")
    for p in res["presets"]:
      print(f"  - [{p.get('code')}] {p.get('text')!r} -> {', '.join(p.get('addresses', []))}")
    print(f"\n=== Quick Texts ({len(res['quick_texts'])}) ===")
    for q in res["quick_texts"]:
      print(f"  - {q!r}")


async def cmd_tracks(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    pts = await dev.read_tracks(limit=args.limit)
    if args.json:
      print(json.dumps(pts, indent=2))
      return
    print(f"Found {len(pts)} track point(s):")
    for p in pts:
      print(f"  {p['timestamp']}  lat={p['lat']}  lon={p['lon']}  alt={p['alt_m']}m  fix={p['fix']}")


async def cmd_weather(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    caps = await dev.get_weather_capabilities()
    if args.json:
      print(json.dumps(caps, indent=2))
      return
    print(f"Weather Protocol Version: {caps.get('max_protocol_version', '?')}")
    print(f"Forecast Types:           {', '.join(caps.get('forecast_types', [])) or '-'}")
    print(f"Forecast Providers:       {', '.join(caps.get('forecast_providers', [])) or '-'}")
    print(f"Sync Forecast Types:      {', '.join(caps.get('sync_forecast_types', [])) or '-'}")


def _print_smart_event(rid: int, smart: gdi_smart_pb2.Smart, raw: bytes) -> None:
  if smart.HasField("inreach_messaging_service"):
    m = smart.inreach_messaging_service
    if m.HasField("message_received_notification"):
      msg = message_pb_to_dict(m.message_received_notification.mesg)
      print(
        f"[EVENT 29.21 MESSAGE] {msg['created']} {msg['direction']} {msg['address']} "
        f"[{msg['state']} via {msg['transport']}]: {msg['text']!r} (uuid={msg['uuid']})",
        flush=True,
      )
      return
    if m.HasField("message_status_notification"):
      st = m.message_status_notification
      print(
        f"[EVENT 29.20 STATUS] uuid={uuid_pb_to_str(st.uuid)} "
        f"state={decode_message_status(st.status)} "
        f"transport={decode_mediums(st.mediums if st.HasField('mediums') else 0)} "
        f"at={fmt_ts(st.modified_time if st.HasField('modified_time') else None)}",
        flush=True,
      )
      return
    if m.HasField("emergency_messaging_status_notification"):
      es = m.emergency_messaging_status_notification.session
      print(f"[EVENT 29.22 SOS_STATUS] status={EMERGENCY_STATUS_NAMES.get(es.status, es.status)}", flush=True)
      return
    if m.HasField("mailbox_check_status_notification"):
      mb = m.mailbox_check_status_notification
      print(f"[EVENT 29.19 MAILBOX] status={mb.status} last={fmt_ts(mb.last_mailbox_check)}", flush=True)
      return
  svcs = [f"{fn}:{SMART_SERVICES.get(fn, '?')}" for fn, _, _ in (pb_try_parse(raw) or [])]
  print(f"[EVENT #{rid}] svcs={svcs} len={len(raw)}B", flush=True)


async def cmd_listen(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    dev.on_smart_event = _print_smart_event
    ok = await dev.subscribe_messaging()
    print(f"Subscribed to messaging notifications (29.17): ok={ok}. Listening (Ctrl-C to stop)...", flush=True)
    if args.duration <= 0:
      while True:
        await asyncio.sleep(1.0)
    else:
      await asyncio.sleep(args.duration)


async def cmd_send(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    chk = await dev.check_recipient(args.to)
    if not chk.get("ok"):
      sys.exit(f"Recipient check failed for {args.to!r}: {chk}")
    max_chars = chk.get("max_chars") or 160
    if len(args.text) > max_chars:
      sys.exit(f"Message too long ({len(args.text)} > {max_chars} chars)")
    print(f"Recipient OK (max_chars={max_chars}). Queueing outbound message (supplyLocation={not args.no_location})...")
    res = await dev.send_message(args.to, args.text, include_location=not args.no_location)
    if args.json:
      print(json.dumps(res, indent=2))
    else:
      print(f"SendMessageResponse: ok={res['ok']} status={res.get('status')} uuid={res.get('uuid')}")
    if args.wait > 0 and res.get("ok"):
      dev.on_smart_event = _print_smart_event
      await dev.subscribe_messaging()
      print(f"Waiting {args.wait}s for delivery updates...", flush=True)
      await asyncio.sleep(args.wait)


async def cmd_preset(args: argparse.Namespace) -> None:
  async with InReachClient(args.id, verbose=args.verbose) as dev:
    include_loc = not args.no_location
    res = await dev.send_preset(args.code, include_location=include_loc)
    if args.json:
      print(json.dumps(res, indent=2))
    else:
      print(f"SendPreset({args.code}) -> ok={res['ok']} status={res.get('status')} uuid={res.get('uuid')}")
    if args.wait > 0 and res.get("ok"):
      dev.on_smart_event = _print_smart_event
      await dev.subscribe_messaging()
      print(f"Waiting {args.wait}s for delivery updates...", flush=True)
      await asyncio.sleep(args.wait)


async def cmd_ui(args: argparse.Namespace) -> None:
  await run_web_ui(
    target_id=args.id,
    host=args.host,
    port=args.port,
    demo=args.demo,
    auto_connect=args.connect,
    open_browser=not args.no_browser,
    verbose=args.verbose,
  )


def main() -> None:
  ap = argparse.ArgumentParser(description="open-reach: Garmin inReach BLE CLI & Web UI")
  ap.add_argument("--id", default=None, help="BLE device address / CoreBluetooth UUID (default: auto-scan)")
  ap.add_argument("-v", "--verbose", action="store_true", help="Verbose BLE/GFDI logs")
  ap.add_argument("--json", action="store_true", help="Output JSON")
  sub = ap.add_subparsers(dest="cmd", required=True)

  p_scan = sub.add_parser("scan", help="Scan for nearby Garmin BLE devices")
  p_scan.add_argument("--timeout", type=float, default=5.0)

  sub.add_parser("info", help="Device, battery, IMEI, account, plan, tracking & read-only SOS status")

  p_msg = sub.add_parser("messages", help="List and read messages stored on the device")
  p_msg.add_argument("--days", type=int, default=None, help="Only fetch messages from last N days")
  p_msg.add_argument("--limit", type=int, default=50)

  p_cnt = sub.add_parser("contacts", help="Read contacts, check-in presets, and quick texts")
  p_cnt.add_argument("--limit", type=int, default=50)

  p_trk = sub.add_parser("tracks", help="Read stored GPS track points")
  p_trk.add_argument("--limit", type=int, default=20)

  sub.add_parser("weather", help="Read weather service capabilities")

  p_lis = sub.add_parser("listen", help="Subscribe and stream live message & status notifications")
  p_lis.add_argument("--duration", type=int, default=0, help="Seconds to listen (0 = until Ctrl-C)")

  p_snd = sub.add_parser("send", help="Queue an outbound casual message via the inReach (uses satellite)")
  p_snd.add_argument("--to", required=True, help="Recipient phone (+1...), email, or inReach address")
  p_snd.add_argument("--text", required=True, help="Message text")
  p_snd.add_argument("--no-location", action="store_true", help="Do not request device GPS (supplyLocation=false)")
  p_snd.add_argument("--wait", type=int, default=5, help="Seconds to watch for status updates after queueing")

  p_pre = sub.add_parser("preset", help="Queue a Check-In / Preset message (1..3) via the inReach")
  p_pre.add_argument("code", type=int, help="Preset / Check-In code (e.g. 1, 2, or 3)")
  p_pre.add_argument("--no-location", action="store_true", help="Do not request device GPS (supplyLocation=false)")
  p_pre.add_argument("--wait", type=int, default=5, help="Seconds to watch for status updates after queueing")

  p_ui = sub.add_parser("ui", help="Launch local Web UI dashboard (http://127.0.0.1:8765)")
  p_ui.add_argument("--host", default="127.0.0.1")
  p_ui.add_argument("--port", type=int, default=8765)
  p_ui.add_argument("--demo", action="store_true", help="Run with synthetic demo data (no BLE hardware needed)")
  p_ui.add_argument("--connect", action="store_true", help="Auto-connect to inReach on startup")
  p_ui.add_argument("--no-browser", action="store_true", help="Do not automatically open web browser")

  args = ap.parse_args()
  dispatch = {
    "scan": cmd_scan,
    "info": cmd_info,
    "messages": cmd_messages,
    "contacts": cmd_contacts,
    "tracks": cmd_tracks,
    "weather": cmd_weather,
    "listen": cmd_listen,
    "send": cmd_send,
    "preset": cmd_preset,
    "ui": cmd_ui,
  }
  try:
    asyncio.run(dispatch[args.cmd](args))
  except KeyboardInterrupt:
    sys.exit(130)


if __name__ == "__main__":
  main()
