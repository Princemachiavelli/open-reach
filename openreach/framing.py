"""Low-level Garmin Multi-Link (MLR), COBS, CRC-16/ARC, and GFDI framing."""
from __future__ import annotations

import asyncio
import struct
import sys
from typing import Any

GFDI_MESSAGES: dict[int, str] = {
  5000: "RESPONSE",
  5002: "FILE_TRANSFER_INIT",
  5023: "BATTERY_STATUS",
  5024: "DEVICE_INFORMATION",
  5030: "SYSTEM_EVENT",
  5031: "SUPPORTED_FILE_TYPES_REQUEST",
  5037: "SYNCHRONIZATION",
  5043: "PROTOBUF_REQUEST",
  5044: "PROTOBUF_RESPONSE",
  5045: "CANCEL_PROTOBUF",
  5050: "CONFIGURATION",
  5052: "CURRENT_TIME_REQUEST",
  5054: "FILE_TRANSFER_DATA",
  5101: "AUTH_NEGOTIATION",
}

ML_SERVICES: dict[int, str] = {
  1: "GFDI",
  2: "NFC",
  3: "HEALTH_SDK",
  4: "REGISTRATION",
  5: "CONNEXT",
  14: "AUTH_STATUS",
  15: "ECHO",
  17: "REAL_TIME_SPAM",
  22: "KEEP_ALIVE",
}


def crc16_arc(data: bytes) -> int:
  """Compute CRC-16/ARC (reflected poly 0xA001, init 0x0000)."""
  crc = 0
  for b in data:
    crc ^= b
    for _ in range(8):
      crc = (crc >> 1) ^ 0xA001 if (crc & 1) else (crc >> 1)
  return crc


def cobs_encode(data: bytes) -> bytes:
  """COBS-encode data and frame with leading and trailing 0x00 delimiters."""
  out = bytearray([0])
  code_idx = 0
  code = 1
  for b in data:
    if b == 0:
      out[code_idx] = code
      code_idx = len(out)
      out.append(0)
      code = 1
    else:
      out.append(b)
      code += 1
      if code == 0xFF:
        out[code_idx] = code
        code_idx = len(out)
        out.append(0)
        code = 1
  out[code_idx] = code
  return b"\x00" + bytes(out) + b"\x00"


def cobs_decode(frame: bytes) -> bytes:
  """Decode a single COBS frame (without 0x00 delimiters)."""
  out = bytearray()
  i = 0
  n = len(frame)
  while i < n:
    code = frame[i]
    if code == 0:
      raise ValueError("unexpected zero byte in COBS frame")
    i += 1
    end = i + code - 1
    if end > n:
      raise ValueError("truncated COBS frame")
    out.extend(frame[i:end])
    i = end
    if code < 0xFF and i < n:
      out.append(0)
  return bytes(out)


def build_gfdi_packet(msg_type: int, payload: bytes = b"", seq: int | None = None) -> bytes:
  """Build a GFDI packet with length, compact type/seq header, payload, and CRC-16/ARC."""
  if seq is not None and 5000 <= msg_type < 5256:
    hdr_type = bytes([msg_type - 5000, 0x80 | (seq & 0x1F)])
  else:
    hdr_type = struct.pack("<H", msg_type)
  total_len = 2 + 2 + len(payload) + 2
  body = struct.pack("<H", total_len) + hdr_type + payload
  return body + struct.pack("<H", crc16_arc(body))


def parse_gfdi_frame(raw: bytes) -> dict[str, Any]:
  """Parse a COBS-decoded GFDI frame and verify its CRC-16/ARC."""
  if len(raw) < 6:
    return {"error": "frame too short", "raw": raw.hex(" ")}
  declared_len = struct.unpack_from("<H", raw, 0)[0]
  raw_type = struct.unpack_from("<H", raw, 2)[0]
  if raw_type & 0x8000:
    seq = (raw_type >> 8) & 0x1F
    msg_type = (raw_type & 0xFF) + 5000
  else:
    seq = None
    msg_type = raw_type
  crc_rx = struct.unpack_from("<H", raw, len(raw) - 2)[0]
  crc_calc = crc16_arc(raw[:-2])
  return {
    "declared_len": declared_len,
    "msg_type": msg_type,
    "msg_name": GFDI_MESSAGES.get(msg_type, f"UNKNOWN_{msg_type}"),
    "seq": seq,
    "crc_ok": (crc_rx == crc_calc),
    "payload": raw[4:-2],
  }


def encode_mlr_header(handle: int, req_num: int, seq_num: int) -> bytes:
  """Encode 2-byte Garmin Multi-Link Reliable (MLR) header: 1HHH RRRR RRSS SSSS."""
  h = handle & 0x07
  b0 = 0x80 | (h << 4) | ((req_num >> 2) & 0x0F)
  b1 = ((req_num & 0x03) << 6) | (seq_num & 0x3F)
  return bytes([b0, b1])


def decode_mlr_header(hdr: bytes) -> tuple[int, int, int]:
  """Decode 2-byte MLR header into (handle_3bit, req_num, seq_num)."""
  b0, b1 = hdr[0], hdr[1]
  h = (b0 >> 4) & 0x07
  req_num = ((b0 & 0x0F) << 2) | ((b1 >> 6) & 0x03)
  seq_num = b1 & 0x3F
  return h, req_num, seq_num


class MlrChannel:
  """Multi-Link Reliable (MLR) channel with COBS reassembly and deferred ACK timer."""

  def __init__(self, handle: int, reliable: bool, write_fn: Any, mtu: int = 20):
    self.handle = handle
    self.reliable = reliable
    self.write_fn = write_fn
    self.mtu = mtu
    self.next_send_seq = 0
    self.next_rcv_seq = 0
    self.cobs_buf = bytearray()
    self.frames: asyncio.Queue[bytes] = asyncio.Queue()
    self._write_lock = asyncio.Lock()
    self._unacked_rx = 0
    self._ack_task: asyncio.Task[None] | None = None

  def _schedule_ack(self) -> None:
    if self._ack_task and not self._ack_task.done():
      return

    async def _delayed() -> None:
      await asyncio.sleep(0.04)
      if self._unacked_rx > 0:
        await self.send_ack()

    self._ack_task = asyncio.create_task(_delayed())

  async def send_ack(self) -> None:
    if not self.reliable:
      return
    async with self._write_lock:
      self._unacked_rx = 0
      await self.write_fn(encode_mlr_header(self.handle, self.next_rcv_seq, 0))

  async def send_gfdi(self, raw_gfdi: bytes) -> None:
    encoded = cobs_encode(raw_gfdi)
    async with self._write_lock:
      if not self.reliable:
        chunk_sz = self.mtu - 1
        for i in range(0, len(encoded), chunk_sz):
          await self.write_fn(bytes([self.handle]) + encoded[i:i + chunk_sz])
      else:
        chunk_sz = self.mtu - 2
        self._unacked_rx = 0
        for i in range(0, len(encoded), chunk_sz):
          hdr = encode_mlr_header(self.handle, self.next_rcv_seq, self.next_send_seq)
          self.next_send_seq = (self.next_send_seq + 1) & 0x3F
          await self.write_fn(hdr + encoded[i:i + chunk_sz])
          await asyncio.sleep(0.012)

  async def on_rx(self, data: bytes) -> None:
    if not self.reliable:
      self._feed_cobs(data[1:])
      return
    if len(data) < 2:
      return
    _h, _req_num, seq_num = decode_mlr_header(data)
    payload = data[2:]
    if not payload:
      return
    if seq_num == self.next_rcv_seq:
      self.next_rcv_seq = (self.next_rcv_seq + 1) & 0x3F
      self._unacked_rx += 1
      self._feed_cobs(payload)
      if self._unacked_rx >= 4 or (0x00 in payload):
        await self.send_ack()
      else:
        self._schedule_ack()
    else:
      await self.send_ack()

  def _feed_cobs(self, chunk: bytes) -> None:
    for b in chunk:
      if b == 0:
        if self.cobs_buf:
          try:
            self.frames.put_nowait(cobs_decode(bytes(self.cobs_buf)))
          except Exception as exc:
            print(f"[COBS error: {exc}]", file=sys.stderr, flush=True)
          self.cobs_buf.clear()
      else:
        self.cobs_buf.append(b)
