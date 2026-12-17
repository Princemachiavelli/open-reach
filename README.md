# open-reach

Clean-room BLE protocol documentation, canonical `.proto` + compiled Python `google.protobuf` bindings, packet decoder, CLI, and offline-capable local Web UI for **Garmin inReach** satellite communicators (verified on **Garmin inReach Messenger**, firmware `4.12`, Multi-Link `2.2.1` / GFDI v1.50 / `GDI.Proto.Smart`).

> [!CAUTION]
> **Safety & Emergency (SOS) Notice**
> Garmin inReach devices can declare a real Search & Rescue (SOS) emergency over Iridium satellite via BLE (`InReachMessagingService`, `Smart.29` field `13`).
> - `open-reach` documents the SOS protobuf schema strictly for protocol completeness and **read-only status monitoring** (`MessagingStatusResponse.emergency_session` and `29.22` notifications).
> - The Python library, CLI, and Web UI intentionally **do not** implement any SOS trigger, cancel, or resend commands.
> - **Never** fuzz or send speculative write requests to unknown `GDI.Proto.Smart` fields on a live inReach device.

## What's Inside

- **Complete Protocol Documentation ([docs/](docs/)):**
  - [Architecture](docs/architecture.md) — End-to-end 7-layer stack from BLE GATT to Protobuf RPCs and satellite vs. IP routing.
  - [BLE GATT, Multi-Link (MLR), COBS & GFDI](docs/transport-ble-mlr.md) — GATT UUIDs, pairing quirks, Multi-Link control channel, MLR 2-byte reliable headers & deferred ACK timer, COBS framing, CRC-16/ARC, and GFDI packet/fragmentation formats.
  - [GDI.Proto.Smart Services Overview](docs/services-overview.md) — All **16** `GDI.Proto.Smart` services (`Smart.2` through `Smart.93`), `Core.FeatureCapabilities` extensions, and `GenericItemTransfer` (`Smart.31`) extensions `ext100`–`ext106`.
  - [Messaging & SOS Protocol](docs/messaging-and-sos.md) — Full `InReachMessagingService` (`Smart.29`, 72 fields), `ext100` message sync, sending over Iridium satellite with onboard GPS (`TextMessage.supply_location = true`), transport mediums (`SATELLITE` vs. `INTERNET`), live notifications, and static SOS schema reference.
  - [Tracking, Contacts, Weather & Auxiliary Services](docs/tracking-contacts-weather.md) — `InReachTracking` (`Smart.28`/`ext101`), `InReachContactSync` (`Smart.32`/`ext102`), `InReachWeather` (`Smart.34`/`ext103`), `ConnectIQHTTP` (`Smart.2` AES-128-GCM IP proxy), `DataTransfer`, `DeviceStatus`, `RealtimeSettings`, `FileAccess`, `InReachConfiguration`, `MessengerOnDevice`, `InReachCalls`, `ConnectedDevicesReporting`, and `InReachChatEventSync`.
  - [Enums & Capability Bitmasks](docs/enums-and-bitmasks.md) — Complete wire integer tables for Multi-Link services, capability bitmasks, message statuses/mediums, GPS fix types, emergency states, and weather codes.
- **Canonical Protobuf Schemas ([proto/](proto/) & [openreach/pb/](openreach/pb/)):**
  - 14 wire-accurate `proto2` schemas covering all 16 `GDI.Proto.Smart` services and `ext100`–`ext106`.
  - Compiled with `protoc --python_out --pyi_out` into canonical `google.protobuf` Python bindings + `.pyi` type stubs (regenerate anytime via `./scripts/gen-protos.sh`).
- **Python Library, CLI & Local Web UI ([openreach/](openreach/), [tools/open-reach](tools/open-reach)):**
  - **Local Web UI (`open-reach ui`):** Zero-CDN offline dashboard at `http://127.0.0.1:8765` with threaded conversations, `Iridium Sat` / `Internet` badges, compose bar with `Include device GPS (supplyLocation)` toggle, Contacts/Presets/Quick Texts, SVG GPS track plot + GPX export, read-only SOS status indicator, live SSE event feed, and `--demo` mode.
  - **CLI:** `scan`, `info`, `messages`, `contacts`, `tracks`, `weather`, `listen`, `send`, `ui`.
- **PacketLogger Decoder ([tools/decode-pklg](tools/decode-pklg)):** Stdlib-only Apple PacketLogger `.pklg` → HCI ACL → L2CAP → ATT → Multi-Link/MLR → COBS → GFDI → recursive Protobuf decoder.

## Quick Start

### With Nix (Zero Setup — macOS / Linux)

```bash
# Launch the local Web UI (add --demo to preview without hardware)
./tools/open-reach ui --demo
./tools/open-reach ui --connect

# Or run via Nix flake
nix run . -- ui --demo
nix run . -- info

# CLI commands
./tools/open-reach scan
./tools/open-reach info
./tools/open-reach messages
./tools/open-reach contacts
./tools/open-reach tracks --limit 20
./tools/open-reach weather
./tools/open-reach listen

# Queue a real outbound message over Iridium satellite (attaches onboard GPS via supplyLocation=true by default)
./tools/open-reach send --to +15551234567 --text "Hello from open-reach"
./tools/open-reach send --to +15551234567 --text "No GPS attached" --no-location
```

### With pip / Python 3.10+

```bash
pip install -e .
open-reach ui
open-reach info
```

### Pairing Notes

- Garmin inReach Messenger supports **only one active BLE connection at a time**. Disconnect the Garmin Messenger phone app (or turn off Bluetooth on your phone) before connecting from a computer.
- On macOS, CoreBluetooth requires bonding before reading the encrypted Garmin Multi-Link service (`6a4e2800-...`). Put the inReach into pairing mode (`Settings → Phone → Pair Phone`) and connect; macOS will show the 6-digit PIN pairing prompt.

## Development & Tests

```bash
# Run offline unit tests (framing, canonical protobufs, models, Web UI HTTP/GPX API)
nix develop --command python3 -m unittest discover -s tests -v

# Regenerate canonical Python protobuf bindings from proto/*.proto
nix develop --command ./scripts/gen-protos.sh
```

## Disclaimer & License

`open-reach` is an independent, clean-room interoperability project and is not affiliated with, endorsed by, or sponsored by Garmin Ltd. or its subsidiaries. "Garmin" and "inReach" are registered trademarks of Garmin Ltd.

Licensed under the [MIT License](LICENSE).
