"""Canonical protobuf-backed model helpers and enum decoders for Garmin inReach."""
from __future__ import annotations

import secrets
import uuid as uuid_mod
from typing import Any

from .pb import (
  gdi_core_pb2,
  gdi_data_types_pb2,
  gdi_inreach_contacts_pb2,
  gdi_inreach_messaging_pb2,
  gdi_inreach_tracking_pb2,
  gdi_inreach_weather_pb2,
)
from .protobuf import fmt_ts

# Default messagingCapabilities bitmask sent in GenericItemTransfer ext100 ItemListRequest
MSG_LIST_FILTER_MASK = 0x213F

SEMICIRCLE_TO_DEG = 180.0 / (1 << 31)

EMERGENCY_STATUS_NAMES: dict[int, str] = {
  1: "NOT_AVAILABLE",
  2: "OFF",
  3: "DECLARED",
  4: "CONFIRMED",
  5: "ATTEMPTING_TO_CANCEL",
  6: "CANCELED",
}

ACTIVATION_STATUS_NAMES: dict[int, str] = {
  0: "UNKNOWN",
  1: "INACTIVE",
  2: "ACTIVE",
  3: "ACTIVE_BYPASSED",
  4: "SUSPENDED",
  5: "ACTIVE_SOS_ONLY",
}

TRANSPORT_TYPE_NAMES: dict[int, str] = {
  0: "UNKNOWN",
  1: "SBD",
  2: "IMT",
  3: "NTN",
  4: "LTE",
  5: "PHONE",
  6: "WIFI",
}

TEXT_MSG_TYPE_NAMES: dict[int, str] = {
  1: "CASUAL",
  2: "EMERGENCY",
  3: "CASUAL_MAPSHARE_SUFFIX",
  4: "CASUAL_REFERENCE_POINT",
  5: "INFO",
}

FIX_TYPE_NAMES: dict[int, str] = {
  1: "FORCE_NO_SOLUTION",
  2: "NO_SOLUTION",
  3: "DEAD_RECKONING",
  4: "TWO_D",
  5: "THREE_D",
  6: "TWO_D_DIFFERENTIAL",
  7: "THREE_D_DIFFERENTIAL",
}

TRACKING_STATE_NAMES: dict[int, str] = {
  1: "OFF",
  2: "NORMAL",
  3: "EMERGENCY",
}

WEATHER_TYPE_NAMES: dict[int, str] = {
  0: "INVALID",
  1: "BASIC",
  2: "PREMIUM",
  3: "MARINE",
  4: "WBL_LAND",
}

WEATHER_PROVIDER_NAMES: dict[int, str] = {
  0: "UNKNOWN",
  1: "DARK_SKY",
  2: "OCENS",
  3: "METEOBLUE",
}


def uuid_pb_to_str(u: gdi_data_types_pb2.UUID | None) -> str | None:
  if u is None or (u.most_significant == 0 and u.least_significant == 0 and not u.HasField("most_significant")):
    return None
  return str(uuid_mod.UUID(int=(u.most_significant << 64) | u.least_significant))


def fill_uuid_pb(dst: gdi_data_types_pb2.UUID, u: uuid_mod.UUID) -> None:
  dst.most_significant = (u.int >> 64) & 0xFFFFFFFFFFFFFFFF
  dst.least_significant = u.int & 0xFFFFFFFFFFFFFFFF


def fill_garmin_msg_uuid(dst: gdi_data_types_pb2.UUID, unix_ts: int) -> str:
  """Populate a Garmin time-prefixed version-8 message UUID and return its string form."""
  hi = ((unix_ts & 0xFFFFFFFF) << 32) | (secrets.randbits(16) << 16) | 0x8000 | secrets.randbits(8)
  lo = (0x80 << 56) | (secrets.randbits(40) << 16) | 0x8000
  dst.most_significant = hi
  dst.least_significant = lo
  return str(uuid_mod.UUID(int=(hi << 64) | lo))


def scpoint_to_latlon(pt: gdi_data_types_pb2.ScPoint | None) -> tuple[float | None, float | None]:
  if pt is None or not pt.HasField("lat"):
    return None, None
  return round(pt.lat * SEMICIRCLE_TO_DEG, 6), round(pt.lon * SEMICIRCLE_TO_DEG, 6)


def decode_message_status(mask: int | None) -> str:
  """Decode Message.status bitmask (0=SENT/READ, 1=UNREAD, 2=NOT_SENT, 4=CANCELED)."""
  if mask is None:
    return "UNKNOWN"
  if mask == 0:
    return "SENT"
  parts: list[str] = []
  if mask & 1:
    parts.append("UNREAD")
  if mask & 2:
    parts.append("PENDING")
  if mask & 4:
    parts.append("CANCELED")
  if mask & ~7:
    parts.append(f"0x{mask & ~7:x}")
  return "+".join(parts)


def decode_mediums(mask: int | None) -> str:
  """Decode Message.mediums bitmask (1=SATELLITE, 2=INTERNET)."""
  if not mask:
    return "NONE"
  parts: list[str] = []
  if mask & 1:
    parts.append("SATELLITE")
  if mask & 2:
    parts.append("INTERNET")
  if mask & ~3:
    parts.append(f"0x{mask & ~3:x}")
  return "+".join(parts)


def message_pb_to_dict(msg: gdi_inreach_messaging_pb2.Message) -> dict[str, Any]:
  """Convert a canonical InReachMessaging.Message protobuf into a clean JSON-ready dict."""
  tm = msg.text_mesg if msg.HasField("text_mesg") else None
  lat, lon = scpoint_to_latlon(tm.location) if (tm and tm.HasField("location")) else (None, None)
  addrs = list(tm.addresses) if tm else []
  sender = tm.sender_address if (tm and tm.HasField("sender_address") and tm.sender_address) else None
  primary_addr = sender or (", ".join(addrs) if addrs else None)
  created_ts = tm.create_time if (tm and tm.HasField("create_time")) else None
  mod_ts = tm.modified_time if (tm and tm.HasField("modified_time")) else None
  status_mask = msg.status if msg.HasField("status") else 0
  mediums = msg.mediums if msg.HasField("mediums") else 0
  direction = "INBOUND" if msg.received else "OUTBOUND"

  return {
    "uuid": uuid_pb_to_str(msg.uuid),
    "direction": direction,
    "msg_type": TEXT_MSG_TYPE_NAMES.get(tm.type, str(tm.type)) if (tm and tm.HasField("type")) else None,
    "address": primary_addr,
    "addresses": addrs,
    "text": tm.text if tm else "",
    "created": fmt_ts(created_ts),
    "created_unix": created_ts,
    "modified": fmt_ts(mod_ts) if mod_ts else None,
    "modified_unix": mod_ts,
    "state": decode_message_status(status_mask),
    "status_mask": status_mask,
    "transport": decode_mediums(mediums),
    "mediums_mask": mediums,
    "fix": FIX_TYPE_NAMES.get(tm.gps_fix) if (tm and tm.HasField("gps_fix")) else None,
    "lat": lat,
    "lon": lon,
    "alt_m": round(tm.altitude, 1) if (tm and tm.HasField("altitude")) else None,
    "unit_id": msg.unit_id if msg.HasField("unit_id") else None,
  }


def contact_pb_to_dict(c: gdi_inreach_contacts_pb2.Contact) -> dict[str, Any]:
  name = f"{c.first_name} {c.last_name}".strip() or c.organization
  return {
    "type": "contact",
    "uuid": uuid_pb_to_str(c.uuid),
    "name": name,
    "organization": c.organization or None,
    "mobile": c.mobile or None,
    "email": c.email or None,
    "inreach": c.inreach or None,
    "imei": c.imei or None,
  }


def preset_pb_to_dict(p: gdi_inreach_contacts_pb2.PresetMessage) -> dict[str, Any]:
  return {
    "type": "preset",
    "code": p.code if p.HasField("code") else None,
    "addresses": list(p.addresses),
    "text": p.text,
  }


def track_location_pb_to_dict(pt: gdi_core_pb2.Location) -> dict[str, Any]:
  lat, lon = scpoint_to_latlon(pt.position) if pt.HasField("position") else (None, None)
  ts = pt.timestamp if pt.HasField("timestamp") else None
  return {
    "timestamp": fmt_ts(ts),
    "unix_ts": ts,
    "lat": lat,
    "lon": lon,
    "alt_m": round(pt.altitude, 1) if pt.HasField("altitude") else None,
    "course_deg": round(pt.course, 1) if pt.HasField("course") else None,
    "speed_mps": round(pt.speed, 2) if pt.HasField("speed") else None,
    "fix": FIX_TYPE_NAMES.get(pt.gps_fix) if pt.HasField("gps_fix") else None,
  }
