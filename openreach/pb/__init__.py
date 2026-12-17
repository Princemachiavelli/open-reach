"""Generated canonical protobuf bindings for Garmin inReach GDI.Proto.Smart.

Regenerate from proto/*.proto via: ./scripts/gen-protos.sh
"""
from __future__ import annotations

import os
import sys

# Ensure protoc's sibling absolute imports (e.g. `import gdi_data_types_pb2`) resolve cleanly
_PB_DIR = os.path.dirname(os.path.abspath(__file__))
if _PB_DIR not in sys.path:
  sys.path.insert(0, _PB_DIR)
