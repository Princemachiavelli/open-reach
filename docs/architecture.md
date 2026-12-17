# Garmin inReach BLE Protocol Architecture

Garmin inReach Messenger (and modern GarminOS-based inReach devices) exposes a **BLE-only** Bluetooth stack (no Classic BT RFCOMM/SPP) built on six clean protocol layers:

```mermaid
flowchart TD
    L1["1. BLE GATT (Garmin Multi-Link Service 6a4e2800-... + Battery 0x180F)"]
    L2["2. Multi-Link Multiplexer & MLR (handle 0x00 ctrl, 2-byte reliable header 1HHH RRRR RRSS SSSS)"]
    L3["3. COBS Stream Framing (0x00 frame delimiters, zero-free payload)"]
    L4["4. GFDI Framing (uint16 len + msg_type/seq + payload + CRC-16/ARC)"]
    L5["5. GFDI Protobuf Transport (5043 Request / 5044 Response / 5045 Cancel, chunked reassembly)"]
    L6["6. GDI.Proto.Smart Envelope (Protobuf2 extensions: Smart.2..Smart.93)"]
    L7["7. inReach Domain Services (Messaging/SOS 29, Tracking 28, GIT 31, Contacts 32, Weather 34, HTTP Proxy 2, ...)"]

    L1 --> L2 --> L3 --> L4 --> L5 --> L6 --> L7
```

## Summary of Each Layer

| Layer | Specification | Key Details |
|---|---|---|
| **1. BLE GATT** | [transport-ble-mlr.md](transport-ble-mlr.md#ble-gatt-services) | Primary vendor service `6a4e2800-667b-11e3-949a-0800200c9a66` with 3 RX/TX pipe pairs (`2810/2820`, `2811/2821`, `2812/2822`) and capability characteristic `2803`. Standard Battery Service `0x180F` (`0x2A19`) is also exposed. |
| **2. Multi-Link & MLR** | [transport-ble-mlr.md](transport-ble-mlr.md#multi-link-control-plane--mlr) | Multiplexes logical services (`1:GFDI`, `4:REGISTRATION`, `15:ECHO`, `17:REAL_TIME_SPAM`, `22:KEEP_ALIVE`) onto GATT pipes. `GFDI` negotiates **Multi-Link Reliable (MLR)**: 2-byte header with 3-bit handle, 6-bit cumulative ACK (`req_num`), 6-bit sequence number (`seq_num`), sliding window, and deferred ACK timer. |
| **3. COBS** | [transport-ble-mlr.md](transport-ble-mlr.md#cobs-framing) | Consistent Overhead Byte Stuffing framed with leading and trailing `0x00` bytes so GFDI packets can span arbitrary ATT MTU chunks (typically 20 bytes on ATT MTU 23). |
| **4. GFDI** | [transport-ble-mlr.md](transport-ble-mlr.md#gfdi-framing--crc-16arc) | Garmin FIT Device Interface framing: `[uint16 LE length][uint16 LE type/seq][payload][uint16 LE CRC-16/ARC]`. Handshake exchanges `5024 DEVICE_INFORMATION` and `5050 CONFIGURATION`. |
| **5. Protobuf Transport** | [transport-ble-mlr.md](transport-ble-mlr.md#gfdi-protobuf-transport-5043--5044) | `5043 PROTOBUF_REQUEST` and `5044 PROTOBUF_RESPONSE` carry a 14-byte header (`<HIII`: `request_id`, `data_offset`, `total_length`, `chunk_length`) followed by protobuf wire bytes. Multi-chunk payloads use per-chunk `5000 RESPONSE` ACKs. |
| **6. `GDI.Proto.Smart`** | [services-overview.md](services-overview.md) | Root `ExtendableMessage` where each top-level protobuf field tag selects a service (e.g., `2` = ConnectIQHTTP, `13` = Core, `28` = Tracking, `29` = Messaging/SOS, `31` = GenericItemTransfer, `32` = Contacts, `34` = Weather). |
| **7. Bulk Sync (`Smart.31`)** | [services-overview.md](services-overview.md#genericitemtransferservice-smart31) | Paginated session protocol (`ItemListRequest` → `ItemDataRequest` → `SessionCompletedNotification`) extended via protobuf tags `100` (Messages), `101` (Tracks), `102` (Contacts/Presets/QuickTexts), `103` (Weather), `105` (Calls), and `106` (Chat Events). |

## Typical Connection Lifecycle

1. **BLE Connect & Bond**: Connect to the inReach (only one BLE central may connect at a time) and enable notifications on a pipe's RX characteristic (Pipe 0: `6a4e2810`, or Pipe 1: `6a4e2811`).
2. **Multi-Link Control (`0x00`)**:
   - Send `CLOSE_ALL_REQ` (`0x05`) to clear stale handles.
   - Optionally register `svc=4 (REGISTRATION)` (`req_rel=0`) to query supported ML service bitmask.
   - Register `svc=1 (GFDI)` with `req_rel=2` (request MLR reliability). Device assigns a handle (e.g. `0x84`) with `rel=1`.
3. **GFDI Handshake**:
   - Device sends `5024 DEVICE_INFORMATION` → host replies `5000 RESPONSE` containing host protocol version (`150`) and client metadata.
   - Device sends `5050 CONFIGURATION` (supported GFDI capability bitfield) → host ACKs (`5000`) and sends its own `5050 CONFIGURATION`.
4. **Protobuf Session Setup**:
   - Optional `CoreService.FeatureCapabilitiesRequest` (`Smart.13 -> field 8`), including `field 13` (16-byte AES-128-GCM key for `ConnectIQHTTP` IP proxy) and `field 20` (inReach sync capability flags).
   - `InReachMessagingService.CapabilitiesRequest` (`Smart.29 -> field 1`) to negotiate messaging capability flags.
   - `InReachMessagingService.MessagingStatusRequest` (`Smart.29 -> field 3`) with `locale` (`en_US`) to read IMEI, account UUID, activation status, emergency (SOS) session state, and transports.
   - `InReachMessagingService.MessagingSubscribeRequest` (`Smart.29 -> field 17`) to enable asynchronous pushes (`29.19`–`29.23`, `29.61`).
   - `GenericItemTransferService.ItemListRequest` (`Smart.31 -> field 3`) with `ext100`/`101`/`102`/`103` to pull messages, tracks, contacts, presets, quick texts, and weather.

## Satellite vs. Phone IP Relay Routing

When an outbound message is queued on the inReach (`Smart.29 -> field 9`, `SendMessageRequest`):
- If a connected phone advertises `ConnectIQHTTP` (`Smart.2`) internet capability, the inReach attempts to relay the encrypted payload through the phone every ~11 seconds via `Smart.2 -> field 5` (`rawResourceRequest.encryptedRequest`, AES-128-GCM encrypted using the session key exchanged in `Core.FeatureCapabilities` extension `13`).
- If the phone replies offline (`Smart.2 -> field 6 = { status: 0, httpStatusCode: 0 }`) or no IP relay is advertised, the inReach transmits directly over **Iridium SBD** (or IMT/NTN on newer hardware).
- Once sent, the device updates the message record (`status` bit `NOT_SENT` cleared, `mediums` bitmask set to `1 = SATELLITE` or `2 = INTERNET`, `modifiedTime` updated) and emits `Smart.29 -> field 20` (`MessageStatusNotification`) to subscribed BLE clients.
