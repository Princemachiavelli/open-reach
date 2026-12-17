# GDI.Proto.Smart Services Overview

All application-level RPCs and notifications are serialized as Protocol Buffers (`proto2`) inside a root `GDI.Proto.Smart` extendable message (`proto/gdi_smart.proto`). Each top-level field tag selects one service.

---

## Complete `GDI.Proto.Smart` Service Map

Extracted statically from Garmin Messenger (`3.3.1`) extension registrations and verified against live inReach Messenger BLE traffic:

| Smart Tag | Service Name | Purpose |
|---:|---|---|
| **2** | `ConnectIQHTTPService` | Phone HTTP proxy (`rawResourceRequest` / `rawResourceResponse` with AES-128-GCM encrypted payloads, plus ConnectIQ HTTP/Image/OAuth). Used by the inReach to relay messages/data over the phone's cellular/Wi-Fi connection. |
| **7** | `DataTransferService` | Generic chunked binary download/upload (`dataDownload`, `initiateDataUpload`, `dataUpload`, `fileAccessItem`) used for attachments, firmware, and config files. |
| **8** | `DeviceStatusService` | Remote device battery status, activity status, initial setup state, and device passcode management. |
| **13** | `CoreService` | Sync trigger, live GPS location requests/updates, `FeatureCapabilities` negotiation (with 8 service extensions), Garmin GUID, dual pairing, connection ready, pending software check, time sync, and power off. |
| **28** | `InReachTrackingService` | Tracking state (`OFF` / `NORMAL` / `EMERGENCY`), start/stop tracking, interval settings, subscriptions, live session & trackpoint pushes. |
| **29** | `InReachMessagingService` | Core inReach service (72 RPC/notification fields): capabilities, account/device status, mailbox check, message sizing, send/delete/resend messages, **SOS emergency sessions**, subscriptions, sync, IRIS tokens, media attachments, device activation, plan info/changes/pricing, delete all, and voice calls. |
| **31** | `GenericItemTransferService` | Session-based paginated list + batch item fetch protocol extended by `ext100`–`ext106`. |
| **32** | `InReachContactSyncService` | Contact, preset message, quick text, messenger account, trusted/trusting contact, and contact location sync & change subscriptions. |
| **34** | `InReachWeatherService` | Weather capabilities, forecast requests (Basic, Premium, Marine), sync, and forecast/location notifications. |
| **42** | `RealtimeSettingsService` | Dynamic UI compositions and live device settings modification. |
| **43** | `FileAccessService` | Pull/push/delete/list files, modify flags, MD5 checksums, and firmware update part numbers. |
| **50** | `InReachConfigurationService` | Push and track status of device configuration blobs (transferred via `DataTransferService`). |
| **53** | `MessengerOnDeviceService` | Hermes bearer/refresh token exchange, Hermes provider status, and Garmin Locate notifications. |
| **68** | `InReachCallsService` | SIP/voice call history sync, subscriptions, and call deletion. |
| **77** | `ConnectedDevicesReportingService` | Multi-device connection reporting and connection alerts. |
| **93** | `InReachChatEventSyncService` | Chat event sync & notifications (LiveTrack sessions, trusted contact events). |

---

## `CoreService.FeatureCapabilities` Extensions (`Smart.13 -> field 8 / 9`)

During initial connection, the host sends `CoreService.FeatureCapabilitiesRequest` (`Smart.13 -> field 8`), which itself is an extendable message carrying per-service capability extensions:

| Extension Tag | Target Service | Request Fields | Response Fields |
|---:|---|---|---|
| **13** | `ConnectIQHTTP` | `1: uint32 serviceVersion`, **`2: bytes encryptionKey`** (16-byte AES-128-GCM key for `Smart.2` encrypted requests!) | empty |
| **14** | `DataTransfer` | `1: uint32 serviceVersion` | empty |
| **16** | `FileAccess` | `1: serverPushFileBundleSupport`, `2: softwareUpdatePartNumberRequestSupport`, `3: serverFileChecksumMethod`, `4: checksumMaxFileSizeByte`, `5: customFlagSupport` | same |
| **18** | `Location` | `1: enum notificationDisabledReason` | — |
| **19** | `DeviceStatus` | empty | `1: bool initialSetupStatusSupport` |
| **20** | `InReachSync` | `1: inreachContactSyncSupport`, `2: inreachMessageSyncSupport`, `3: inreachCallSyncSupport`, `4: inreachChatEventSyncSupport` | same |
| **32** | `ConnectedDevicesReporting` | `1: deviceConnectionAlertsSupported`, `2: requestsSupported` | `1: maxConnectedDevices`, `2: ConnectedDevice self` |
| **46** | `InReachMessaging` | `1: Capabilities` | `1: Capabilities` |

---

## `GenericItemTransferService` (`Smart.31`)

Bulk structured data on an inReach (messages, track points, contacts, presets, quick texts, weather forecasts, calls, chat events) is read via `GenericItemTransferService` (`Smart.31`):

### RPC & Notification Fields
| Field | Name | Direction | Key Fields |
|---:|---|---|---|
| `1` / `2` | `arbitraryItemRequest` / `Response` | Req / Resp | `1: DataTypeConfig config`, `2: itemRequestCount` |
| **`3`** | `itemListRequest` | Host ↔ Dev | `1: uint32 sessionId`, `2: DataTypeConfig config`, `3: uint32 listOffset`, `4: uint32 maxItemRefCount` |
| **`4`** | `itemListResponse` | Resp | `1: enum status`, `2: DataTypeStatus dataTypeStatus`, `3: uint32 sessionId`, `4: repeated GenericItemReference items`, `5: uint32 maxRequestCount`, `6: uint32 nextListOffset` |
| **`5`** | `itemDataRequest` | Host ↔ Dev | `1: uint32 sessionId`, **`6: repeated GenericItemReference items`** |
| **`6`** | `itemDataResponse` | Resp | `1: enum status`, `2: DataTypeStatus`, `3: uint32 sessionId`, `4: repeated GenericItemData items`, `5: repeated GenericItemReference invalidItems`, `6: uint32 maxRequestCount` |
| `9` / `10` | `cancelSessionRequest` / `Response` | Req / Resp | `1: required uint32 sessionId`, `2: enum reason`, `3: DataTypeStatus` |
| **`11`** | `sessionCompletedNotification` | One-way | `1: required uint32 sessionId`, `2: required enum reason` (`1 = COMPLETE`) |

> [!IMPORTANT]
> **Firmware Quirk (`listOffset`):** On the initial `ItemListRequest` (`31.3`), **omit `sessionId` (`field 1`) and `listOffset` (`field 3`)**. Explicitly encoding `listOffset = 0` on an initial request causes inReach Messenger firmware `4.12` to silently drop the request! Only pass `sessionId` and `listOffset = nextListOffset` when paginating subsequent pages.

### Registered Extension Tags (`100`–`106`)

`DataTypeConfig`, `DataTypeStatus`, `GenericItemReference`, and `GenericItemData` are extendable messages whose extension tag identifies the domain:

| Ext Tag | Domain | `DataTypeConfig` | `DataTypeStatus` | `GenericItemReference` | `GenericItemData` |
|---:|---|---|---|---|---|
| **`100`** | **InReachMessaging** | `1: mesgDateRange { 1: messagingCapabilities, 2: dateBegin, 3: dateEnd, 4: mesgLimit, 5: queryType }` | `1: mesgMaxRequestCount`, `2: mesgMetadataMaxRequestCount` | `1: requestDetail { 1: uuid, 2: metadataOnly }`, `2: mesgMetadata` | `1: Message mesg`, `2: MessageMetadata mesgMetadata` |
| **`101`** | **InReachTracking** | `1: pointDateRange { 1: dateBegin, 2: dateEnd, 3: pointLimit, 4: sessionUuid }` | — | `1: Core.Location trackingPoint` | `1: Core.Location trackingPoint` *(with `ext1000` TrackingInfo)* |
| **`102`** | **InReachContactSync** | `1: requestInfo`, `2: minTransactionId`, `3: maxTransactionId`, `4: lowWatermarkTs`, `5: highWatermarkTs` | `1: status`, `2: timestamp` | `1: contactRef`, `2: presetCode`, `3: quickText`, `4: messengerAccountRef`, `5: trustedContactRef`, `6: trustingContactRef`, `7: contactLocationRef` | `1: contact`, `2: presetMessage`, `3: messengerAccount`, `4: trustedContact`, `5: trustingContact`, `6: contactLocation` |
| **`103`** | **InReachWeather** | `1: requestInfo`, `2: locsAndForecastsQuery`, `3: forecastDetailQuery` | `1: status` | `1: location`, `2: forecast`, `3: daySummary`, `4: landDetail`, `5: marineDetail` | same |
| **`105`** | **InReachCalls** | `1: requestInfo`, `2: updatedTime`, `3: maxItemCount` | `1: status` | `1: sipCallId`, `2: updatedTime` | `1: Call call` |
| **`106`** | **InReachChatEvents** | `1: requestInfo`, `2: updatedTime`, `3: maxItemCount` | `1: status` | `1: uuid`, `2: updatedTime` | `1: ChatEvent chatEvent` |
