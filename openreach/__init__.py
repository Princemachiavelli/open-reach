"""open-reach: Clean-room Python BLE library for Garmin inReach devices."""
from __future__ import annotations

from typing import Any

__all__ = ["InReachClient", "scan_garmin_devices"]
__version__ = "0.1.0"


def __getattr__(name: str) -> Any:
  if name in ("InReachClient", "scan_garmin_devices"):
    from . import client
    return getattr(client, name)
  raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
