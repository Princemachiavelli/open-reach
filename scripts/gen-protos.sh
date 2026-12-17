#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$ROOT/openreach/pb"
protoc \
  -I "$ROOT/proto" \
  --python_out="$ROOT/openreach/pb" \
  --pyi_out="$ROOT/openreach/pb" \
  "$ROOT/proto"/*.proto
echo "Generated $(ls "$ROOT/openreach/pb"/*_pb2.py | wc -l | tr -d ' ') protobuf Python modules in openreach/pb/"
