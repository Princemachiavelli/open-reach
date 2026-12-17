# BLE GATT, Multi-Link (MLR), COBS & GFDI Transport

This document specifies the wire formats for Layers 1–5 of the Garmin inReach BLE stack, verified against live hardware (Garmin inReach Messenger, Product ID `4134`, Firmware `4.12`, Multi-Link `2.2.1`) and Apple PacketLogger captures.

---

## BLE GATT Services

Garmin inReach Messenger advertises manufacturer ID **`0x0087`** (Garmin International, Inc.) and exposes two CoreBluetooth-visible services (plus standard `0x1800` Generic Access and `0x1801` Generic Attribute):

### 1. Garmin Multi-Link Service
- **Service UUID:** `6a4e2800-667b-11e3-949a-0800200c9a66`

| Characteristic UUID | Properties | Role |
|---|---|---|
| `6a4e2803-667b-11e3-949a-0800200c9a66` | Read (Encrypted) | Multi-Link supported services bitmask (4 bytes; e.g., `00 12 80 42`). Reading while unbonded triggers OS PIN pairing on macOS/iOS. |
| `6a4e2810-667b-11e3-949a-0800200c9a66` | Notify | Pipe 0 RX (Device → Host) |
| `6a4e2820-667b-11e3-949a-0800200c9a66` | Write Without Response | Pipe 0 TX (Host → Device) |
| `6a4e2811-667b-11e3-949a-0800200c9a66` | Notify | Pipe 1 RX (Device → Host) |
| `6a4e2821-667b-11e3-949a-0800200c9a66` | Write Without Response | Pipe 1 TX (Host → Device) |
| `6a4e2812-667b-11e3-949a-0800200c9a66` | Notify | Pipe 2 RX (Device → Host) |
| `6a4e2822-667b-11e3-949a-0800200c9a66` | Write Without Response | Pipe 2 TX (Host → Device) |

> **Connection Notes:**
> - Any pipe pair (`0`, `1`, or `2`) can host the Multi-Link control channel and GFDI session (Garmin Messenger on iOS commonly uses Pipe 1; Pipe 0 works identically).
> - Only **one** BLE central may be connected at a time. If a phone is connected, the inReach stops advertising until the phone disconnects.
> - Right after another central disconnects, the first macOS CoreBluetooth connection attempt occasionally drops during service discovery; a single retry after ~1 second succeeds reliably.

### 2. Battery Service
- **Service UUID:** `0000180f-0000-1000-8000-00805f9b34fb`
- **Characteristic `00002a19-0000-1000-8000-00805f9b34fb` (Battery Level):** 1-byte unsigned integer (`0`–`100`%).

---

## Multi-Link Control Plane & MLR

Every GATT notification/write on a pipe starts with a header byte whose top bit indicates whether the packet is unreliable (`bit 7 = 0`) or **Multi-Link Reliable / MLR** (`bit 7 = 1`).

### Control Channel (`handle = 0x00`)

Control packets always start with `0x00`, followed by a 1-byte opcode and an 8-byte `client_uuid` (Garmin Messenger sends `b"inReach\x00"` = `69 6e 52 65 61 63 68 00`):

| Opcode | Name | Direction | Format |
|---|---|---|---|
| `0x00` | `REGISTER_REQ` | Host → Dev | `00 00 <8B client_uuid> <uint16 LE service_id> <uint8 req_reliability>` |
| `0x01` | `REGISTER_RESP` | Dev → Host | `00 01 <8B client_uuid> <uint16 LE service_id> <uint8 status> <uint8 handle> <uint8 reliable> [<uint8 ...>]` |
| `0x02` | `UNREGISTER_REQ` | Host → Dev | `00 02 <8B client_uuid> <uint8 handle>` |
| `0x03` | `UNREGISTER_RESP` | Dev → Host | `00 03 <8B client_uuid> <uint8 handle> <uint8 status>` |
| `0x05` | `CLOSE_ALL_REQ` | Host → Dev | `00 05 <8B client_uuid> 00 00` |
| `0x06` | `CLOSE_ALL_RESP` | Dev → Host | `00 06 <8B client_uuid> 00 00 <uint8 status>` |

- **`req_reliability` values:** `0` = unreliable, `2` = request MLR reliable channel.
- **`REGISTER_RESP` `status`:** `0` = success. When `reliable == 1`, `handle` has bit 7 set (e.g., `0x84`, where the 3-bit MLR channel index is `handle & 0x07`).
- **Common Multi-Link Service IDs** (full table in [enums-and-bitmasks.md](enums-and-bitmasks.md#multi-link-service-ids)):
  - `1` = `GFDI` (primary protobuf/control channel)
  - `4` = `REGISTRATION` (returns ML version, product ID, firmware, unit ID, and supported ML service bitmask)
  - `15` = `ECHO`
  - `17` = `REAL_TIME_SPAM`
  - `22` = `KEEP_ALIVE`

### Multi-Link Reliable (MLR) 2-Byte Header

When a service is registered with `reliable = 1`, every data or ACK packet on that channel starts with a **2-byte bit-packed header**:

```text
Byte 0:  1  H2 H1 H0  R5 R4 R3 R2
Byte 1:  R1 R0 S5 S4  S3 S2 S1 S0
```

- **Bit 15 (`0x80` in Byte 0):** Always `1` (MLR marker).
- **`H[2:0]` (`(b0 >> 4) & 0x07`):** 3-bit channel handle (`handle & 0x07`).
- **`R[5:0]` (`((b0 & 0x0F) << 2) | ((b1 >> 6) & 0x03)`):** 6-bit cumulative ACK (`req_num`, mod 64) — the **next sequence number expected** from the peer.
- **`S[5:0]` (`b1 & 0x3F`):** 6-bit packet sequence number (`seq_num`, mod 64) for payloads; `0` for standalone ACK-only packets (2 bytes total, empty payload).

**Implementation Details (confirmed via `libreliable-ml.so`):**
- Payload chunk size per BLE write is `min(20, att_mtu - 3) - 2` (18 bytes when ATT MTU = 23).
- When receiving in-order data (`seq_num == next_rcv_seq`), increment `next_rcv_seq = (next_rcv_seq + 1) & 0x3F`.
- Send a standalone 2-byte ACK (`req_num = next_rcv_seq`, `seq_num = 0`) either:
  - Immediately when 4+ unacked packets accumulate or a `0x00` COBS terminator arrives,
  - Immediately on out-of-order/duplicate `seq_num` (triggers selective/go-back-N recovery), or
  - Via a **deferred ACK timer** (~40 ms) if an RX burst ends without a `0x00` delimiter, preventing unnecessary retransmissions.

---

## COBS Framing

Inside the MLR (or unreliable ML) byte stream, each GFDI frame is encoded with **Consistent Overhead Byte Stuffing (COBS)** and wrapped with both a leading and trailing `0x00` byte:

```text
0x00  <COBS-encoded GFDI packet (contains no 0x00 bytes)>  0x00
```

On receive, accumulate non-zero bytes until `0x00`; if the buffer is non-empty, COBS-decode it to obtain one raw GFDI frame.

---

## GFDI Framing & CRC-16/ARC

Each decoded COBS frame has the following layout:

```text
Offset  Size  Type       Field
------  ----  ---------  ---------------------------------------------
0       2     uint16 LE  total_length (2 + 2 + len(payload) + 2)
2       2     uint16 LE  msg_type_or_compact_seq
4       N     bytes      payload
4+N     2     uint16 LE  crc16_arc over bytes[0 : 4+N]
```

### Compact Message Type & Sequence Encoding
For GFDI message types in the range `5000..5255`:
- If bit 15 (`0x8000`) is set in `raw_type`:
  - `msg_type = (raw_type & 0x00FF) + 5000`
  - `seq = (raw_type >> 8) & 0x1F` (5-bit rolling GFDI sequence number `0..31`)
- Otherwise: `msg_type = raw_type`, `seq = None`.

### CRC-16/ARC Parameters
- Polynomial: `0x8005` (reflected `0xA001`)
- Initial value: `0x0000`, Final XOR: `0x0000`, Input/Output reflected: `True`
- Appended as little-endian `uint16`.

### Observed GFDI Message Types

| ID | Name | Payload / Purpose |
|---|---|---|
| `5000` | `RESPONSE` | `<uint16 LE orig_msg_type><uint8 status>[extra...]`. `status = 0` is OK. |
| `5002` | `FILE_TRANSFER_INIT` | Legacy FIT/file download request. |
| `5023` | `BATTERY_STATUS` | Device battery notification. ACK with `5000` (`status=0`). |
| `5024` | `DEVICE_INFORMATION` | Sent by device immediately after GFDI registration: `<u16 proto_ver><u16 product_id><u32 unit_id><u16 sw_ver>...` plus length-prefixed model strings. Host replies with `5000` containing `<u16 5024><u8 0><u16 150><u16 0xFFFF><u32 0xFFFFFFFF><u16 7791><u16 0xFFFF>` + 3 length-prefixed client strings + `<u8 proto_flags>`. |
| `5030` | `SYSTEM_EVENT` | 2-byte system state events (e.g., `[08 00]`, `[06 00]`, `[07 00]`). |
| `5037` | `SYNCHRONIZATION` | Sync trigger/notification. |
| `5043` | `PROTOBUF_REQUEST` | Carries a `GDI.Proto.Smart` request or notification (bidirectional). |
| `5044` | `PROTOBUF_RESPONSE` | Carries a `GDI.Proto.Smart` response matching `request_id` (bidirectional). |
| `5045` | `CANCEL_PROTOBUF` | Cancels an in-flight chunked protobuf transfer. |
| `5050` | `CONFIGURATION` | Capability bitfield bitmap exchanged right after `5024`. Host ACKs device's `5050` with `5000` and transmits its own `5050`. |
| `5052` | `CURRENT_TIME_REQUEST` | Device requests host wall-clock time. Reply with `5000`: `<u16 5052><u8 0><u32 garmin_ts><i16 tz_offset_min><u8 0><u8 0>` where `garmin_ts = unix_ts - 631065600` (Garmin epoch `1989-12-31T00:00:00Z`). |
| `5054` | `FILE_TRANSFER_DATA` | Compressed/chunked FIT/diagnostic data payload. |

---

## GFDI Protobuf Transport (`5043` / `5044`)

Both `5043 PROTOBUF_REQUEST` and `5044 PROTOBUF_RESPONSE` begin with a **14-byte header**:

```text
Offset  Size  Type       Field
------  ----  ---------  ---------------------------------------------
0       2     uint16 LE  request_id (correlates 5043 request to 5044 response)
2       4     uint32 LE  data_offset (byte offset within total protobuf blob)
6       4     uint32 LE  total_length (total bytes of serialized GDI.Proto.Smart)
10      4     uint32 LE  chunk_length (bytes in this GFDI frame)
14      M     bytes      protobuf chunk (M == chunk_length)
```

### Acknowledgement & Reassembly Rules
- **Single-chunk message (`data_offset == 0` and `chunk_length == total_length`):**
  - Receiver sends a 3-byte `5000 RESPONSE`: `struct.pack("<HB", mtype, 0)`.
- **Multi-chunk message (`chunk_length < total_length`):**
  - For **each** chunk, receiver sends an 11-byte `5000 RESPONSE`:
    `struct.pack("<HBHIBB", mtype, 0, request_id, data_offset, 0, 0)`
  - Receiver copies `chunk` into `buf[data_offset : data_offset + chunk_length]` and delivers the complete `GDI.Proto.Smart` blob once `data_offset + chunk_length >= total_length`.
- **Notifications (`5043` one-way):** One-way notifications (such as `31.11 SessionCompletedNotification` or `29.20 MessageStatusNotification`) are sent as `5043` and acknowledged only at the GFDI layer (`5000`), with no `5044` protobuf reply.
