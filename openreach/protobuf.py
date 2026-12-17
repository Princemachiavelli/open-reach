"""Zero-dependency Protobuf wire codec and Garmin GDI data-type helpers."""
from __future__ import annotations

import datetime
import secrets
import struct
import uuid as uuid_mod
from typing import Any

SMART_SERVICES: dict[int, str] = {
  2: "connectiq_http_service",
  7: "data_transfer_service",
  8: "device_status_service",
  13: "core_service",
  28: "inreach_tracking_service",
  29: "inreach_messaging_service",
  31: "generic_item_transfer_service",
  32: "inreach_contact_sync_service",
  34: "inreach_weather_service",
  42: "realtime_settings_service",
  43: "file_access_service",
  50: "inreach_configuration_service",
  53: "messenger_on_device_service",
  68: "inreach_calls_service",
  77: "connected_devices_reporting_service",
  93: "inreach_chat_event_sync_service",
}


def pb_varint(val: int) -> bytes:
  if val < 0:
    val &= (1 << 64) - 1
  out = bytearray()
  while True:
    b = val & 0x7F
    val >>= 7
    if val:
      out.append(b | 0x80)
    else:
      out.append(b)
      return bytes(out)


def pb_field_varint(fnum: int, val: int) -> bytes:
  return pb_varint((fnum << 3) | 0) + pb_varint(val)


def pb_field_fixed64(fnum: int, val: int) -> bytes:
  return pb_varint((fnum << 3) | 1) + struct.pack("<Q", val & 0xFFFFFFFFFFFFFFFF)


def pb_field_fixed32(fnum: int, val: int) -> bytes:
  return pb_varint((fnum << 3) | 5) + struct.pack("<I", val & 0xFFFFFFFF)


def pb_field_bytes(fnum: int, payload: bytes) -> bytes:
  return pb_varint((fnum << 3) | 2) + pb_varint(len(payload)) + payload


def pb_field_str(fnum: int, text: str) -> bytes:
  return pb_field_bytes(fnum, text.encode("utf-8"))


def pb_gdi_uuid(u: uuid_mod.UUID) -> bytes:
  hi = (u.int >> 64) & 0xFFFFFFFFFFFFFFFF
  lo = u.int & 0xFFFFFFFFFFFFFFFF
  return pb_field_fixed64(1, hi) + pb_field_fixed64(2, lo)


def make_garmin_msg_uuid(unix_ts: int) -> tuple[int, int, bytes]:
  """Build a Garmin time-prefixed version-8 message UUID matching the Messenger wire format."""
  rand16 = secrets.randbits(16)
  rand8 = secrets.randbits(8)
  rand40 = secrets.randbits(40)
  hi = ((unix_ts & 0xFFFFFFFF) << 32) | (rand16 << 16) | 0x8000 | rand8
  lo = (0x80 << 56) | (rand40 << 16) | 0x8000
  return hi, lo, pb_field_fixed64(1, hi) + pb_field_fixed64(2, lo)


def format_gdi_uuid(buf: bytes) -> str:
  hi = 0
  lo = 0
  for fn, wt, val in pb_try_parse(buf) or []:
    if fn == 1 and wt == 1:
      hi = struct.unpack("<Q", val)[0]
    elif fn == 2 and wt == 1:
      lo = struct.unpack("<Q", val)[0]
  return str(uuid_mod.UUID(int=(hi << 64) | lo))


def pb_decode_varint(buf: bytes, pos: int) -> tuple[int, int]:
  val = 0
  shift = 0
  while pos < len(buf):
    b = buf[pos]
    pos += 1
    val |= (b & 0x7F) << shift
    if not (b & 0x80):
      return val, pos
    shift += 7
    if shift > 70:
      raise ValueError("varint too long")
  raise ValueError("truncated varint")


def pb_parse(buf: bytes) -> list[tuple[int, int, Any]]:
  fields: list[tuple[int, int, Any]] = []
  pos = 0
  n = len(buf)
  while pos < n:
    tag, pos = pb_decode_varint(buf, pos)
    fnum = tag >> 3
    wt = tag & 0x07
    if fnum == 0 or fnum > 536870911:
      raise ValueError(f"bad field num {fnum}")
    if wt == 0:
      val, pos = pb_decode_varint(buf, pos)
      fields.append((fnum, 0, val))
    elif wt == 1:
      if pos + 8 > n:
        raise ValueError("truncated fixed64")
      fields.append((fnum, 1, buf[pos:pos + 8]))
      pos += 8
    elif wt == 2:
      ln, pos = pb_decode_varint(buf, pos)
      if pos + ln > n:
        raise ValueError("truncated length-delimited field")
      fields.append((fnum, 2, buf[pos:pos + ln]))
      pos += ln
    elif wt == 5:
      if pos + 4 > n:
        raise ValueError("truncated fixed32")
      fields.append((fnum, 5, buf[pos:pos + 4]))
      pos += 4
    else:
      raise ValueError(f"unsupported wire type {wt}")
  return fields


def pb_try_parse(buf: bytes) -> list[tuple[int, int, Any]] | None:
  try:
    return pb_parse(buf)
  except ValueError:
    return None


def pb_get_first(buf: bytes | None, fnum: int, wt: int | None = None) -> Any | None:
  if not buf:
    return None
  for fn, w, v in pb_try_parse(buf) or []:
    if fn == fnum and (wt is None or w == wt):
      return v
  return None


def pb_get_all(buf: bytes | None, fnum: int, wt: int | None = None) -> list[Any]:
  if not buf:
    return []
  return [v for fn, w, v in (pb_try_parse(buf) or []) if fn == fnum and (wt is None or w == wt)]


def sc_to_deg(val: int) -> float:
  """Decode Garmin ScPoint ZigZag sint32 semicircles to signed WGS84 degrees."""
  signed = (val >> 1) ^ -(val & 1)
  return signed * (180.0 / (1 << 31))


def deg_to_sc(deg: float) -> int:
  """Encode signed WGS84 degrees to Garmin ScPoint ZigZag sint32 semicircles."""
  signed = int(round(deg * ((1 << 31) / 180.0)))
  return ((signed << 1) ^ (signed >> 31)) & 0xFFFFFFFF


def u32(b: bytes | None) -> int | None:
  if b is None or len(b) != 4:
    return None
  return struct.unpack("<I", b)[0]


def f32(b: bytes | None) -> float | None:
  if b is None or len(b) != 4:
    return None
  return struct.unpack("<f", b)[0]


def fmt_ts(ts: int | None) -> str:
  if not ts:
    return "-"
  return datetime.datetime.fromtimestamp(ts, tz=datetime.timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")


def pb_format(buf: bytes, indent: int = 4, top_level: bool = True) -> str:
  """Recursively pretty-print arbitrary protobuf wire bytes without a compiled schema."""
  fields = pb_try_parse(buf)
  if fields is None:
    return " " * indent + f"<non-protobuf raw={buf.hex(' ')}>"
  if not fields:
    return " " * indent + "{}"
  lines: list[str] = []
  pad = " " * indent
  for fnum, wtype, val in fields:
    label = f"{fnum} ({SMART_SERVICES[fnum]})" if (top_level and fnum in SMART_SERVICES) else str(fnum)
    if wtype == 0:
      lines.append(f"{pad}field {label} [varint]: {val} (0x{val:x})")
    elif wtype == 1:
      u64 = struct.unpack("<Q", val)[0]
      f64 = struct.unpack("<d", val)[0]
      lines.append(f"{pad}field {label} [fixed64]: 0x{u64:016x} (double={f64:g})")
    elif wtype == 5:
      v32 = struct.unpack("<I", val)[0]
      vf32 = struct.unpack("<f", val)[0]
      lines.append(f"{pad}field {label} [fixed32]: 0x{v32:08x} (u32={v32}, float={vf32:g})")
    elif wtype == 2:
      b: bytes = val
      if len(b) == 0:
        lines.append(f"{pad}field {label} [bytes/msg]: <empty>")
      else:
        is_text = False
        try:
          txt = b.decode("utf-8")
          if txt and all((0x20 <= ord(ch) <= 0x7E) or ch in "\r\n\t" or ord(ch) >= 0xA0 for ch in txt):
            is_text = True
        except UnicodeDecodeError:
          txt = ""
        sub = pb_try_parse(b)
        if sub is not None and (not is_text or (len(b) >= 4 and any(sf[1] == 2 for sf in sub))):
          lines.append(f"{pad}field {label} [msg {len(b)}B]:")
          lines.append(pb_format(b, indent + 2, top_level=False))
          if is_text:
            lines.append(f"{pad}  (as text: {txt!r})")
        elif is_text:
          lines.append(f"{pad}field {label} [str {len(b)}B]: {txt!r}")
        else:
          lines.append(f"{pad}field {label} [bytes {len(b)}B]: {b.hex(' ')}")
  return "\n".join(lines)
