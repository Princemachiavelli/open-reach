# Tracking, Contacts, Weather & Auxiliary Services

Beyond messaging and SOS (`Smart.29`), Garmin inReach devices expose rich BLE services for GPS tracking, contact/preset/quick-text synchronization, marine & land weather forecasts, encrypted IP proxying, device configuration, and live settings.

---

## `InReachTrackingService` (`Smart.28` & `Smart.31` `ext101`)

### RPCs & Notifications (`Smart.28`)
| Fields | Name | Key Fields |
|---:|---|---|
| `1` / `2` | `trackingStateRequest` / `Response` | Resp: `1: status`, `2: tracking` (`1=OFF, 2=NORMAL, 3=EMERGENCY`), `3: settings` (`settingsVersion`, repeated `UintListValue { setting, value, special }`), `4: sessionUuid`, `5: sessionInfo { uuid, startTime, lastSentTimestamp, sendPending, totalDistanceM }`, `6: unifiedLivetrackCapabilities`. |
| `3` / `4` | `startTrackingRequest` / `Response` | Req: `1: publisherType`. Resp: `1: status` (`1=OK, 3=ALREADY_TRACKING, 4=NOT_ACTIVATED, 5=MOVING_INTERVAL_IS_OFF, 6=UNSUPPORTED_BY_PLAN`). |
| `5` / `6` | `stopTrackingRequest` / `Response` | Req: empty. Resp: `1: status` (`1=OK, 3=STOP_DISALLOWED`). |
| `7` / `8` | `currentSettingsRequest` / `Response` | Req: `1: maxSettingsVersion`. Resp: `1: status`, `2: settings`. |
| `9` / `10` | `legalUintListValuesRequest` / `Response` | Query legal interval options for `MOVING_INTERVAL=1`, `RESTING_INTERVAL=2`, `RESTING_DISTANCE=3`. |
| `11` / `12` | `changeUintListSettingRequest` / `Response` | Update tracking interval/distance setting. |
| `13` / `14` | `trackingSubscribeRequest` / `Response` | `1: wantStatus`, `2: wantLegalValuesChanged`, `3: wantSession`, `4: wantPoint`. |
| `15` | `trackingStatusNotification` | `1: tracking`, `2: settings`, `3: sessionUuid`. |
| `16` | `legalValuesChangedNotification` | `1: repeated setting`. |
| `17` | `trackingSessionNotification` | `1: sessionInfo`. |
| `18` | `trackingPointNotification` | `1: repeated Core.Location points`. |

### Reading Stored Track Points (`Smart.31` `ext101`)
- `ItemListRequest` with `DataTypeConfig.ext101` (can be empty `{}` for all points, or `1: pointDateRange { 1: fixed32 dateBegin, 2: fixed32 dateEnd, 3: uint32 pointLimit, 4: UUID sessionUuid }`).
- Each returned `ItemData.ext101.field 1` is a `Core.Location`:
  - `1: position (ScPoint { sint32 lat, sint32 lon })`
  - `2: float altitude` (meters)
  - `3: uint32 timestamp` (Unix seconds)
  - `4: float horizontalAccuracy`, `5: float verticalAccuracy`
  - `6: enum datatype` (`3 = INREACH_TRACKING`)
  - `7: UUID sessionUuid`, `8: enum gpsFix`, `9: float course`, `10: float speed`
  - Extension `1000`: `TrackingPointMetadata { 1: state, 2: type (1=START, 2=NORMAL, 3=STOP), 3: status (1=FAILED, 2=PENDING, 3=COMPLETE) }`.

---

## `InReachContactSyncService` (`Smart.32` & `Smart.31` `ext102`)

### RPCs & Notifications (`Smart.32`)
- `1` / `2`: `syncRequest` / `syncResponse` (`1: requestInfo { protocolVersion, appUuid, syncType, dataType }`, `2: endingTransactionId`, `3: timestamp`)
- `3` / `4`: `subscribeRequest` / `subscribeResponse` (`1..7` booleans for contacts, presets, quicktexts, messenger accounts, trusted contacts, trusting contacts, contact locations)
- `5`–`11`: Change notifications (`contactUpdated`, `presetsUpdated`, `quicktextsUpdated`, `messengerAccountsUpdated`, `trustedContactsUpdated`, `trustingContactsUpdated`, `contactLocationsUpdated`)

### Reading Contacts, Presets & Quick Texts (`Smart.31` `ext102`)
Pass `DataTypeConfig.ext102`:
```text
ext102:
  field 1 (requestInfo):
    field 1 [varint]: 1              # protocolVersion
    field 2 [msg]:    appUuid        # client UUID
    field 3 [varint]: 1              # syncType: 1=FULL, 2=INCREMENTAL
    field 4 [varint]: dataType       # 1=CONTACT, 2=PRESET_MESSAGE, 3=QUICK_TEXT, 4=MESSENGER_ACCOUNT, 5=TRUSTED, 6=TRUSTING, 7=CONTACT_LOCATION
  field 2 [varint]:  0               # minTransactionId
  field 3 [varint]:  0xFFFFFFFF      # maxTransactionId
  field 4 [fixed32]: 0               # lowWatermarkTimestamp
  field 5 [fixed32]: now_unix        # highWatermarkTimestamp
```
- **Contacts (`dataType=1`):** `ItemData.ext102.field 1` has `1: uuid`, `2: readOnly`, `4: firstName`, `5: lastName`, `6: organization`, `8: email`, `10: mobile`, `12: inreach`, `14: imei` (with per-field edit timestamps `3, 7, 9, 11, 13`).
- **Preset / Check-In Messages (`dataType=2`):** `ItemData.ext102.field 2` has `1: code`, `2: repeated string addresses`, `3: repeated enum specialAddresses`, `4: string text`.
- **Quick Texts (`dataType=3`):** Returned directly in `ItemListResponse` refs (`ext102.field 3 -> { 1: string text }`).

### Pushing Presets & Quick Texts (`Smart.32` → Reverse `Smart.31` `ext102`)
`InReachContactSyncService` supports bidirectional sync from host to device:
1. Host sends `Smart.32 -> field 1` (`SyncRequest`) with `requestInfo.dataType` set to `PRESET_MESSAGE (2)` or `QUICK_TEXT (3)`, `syncType = FULL (1)`, and `field 3: fixed32 timestamp` newer than the device's current sync watermark.
2. If accepted (`SyncResponse.status = 1 OK`; `2 = UP_TO_DATE` if timestamp is not newer), the **device** sends a reverse `Smart.31 -> field 3` (`ItemListRequest` with `ext102`) to pull items from the host.
3. Host responds with `31.4` (`ItemListResponse` carrying `ext102.presetCode` or `ext102.quickText`) and `31.6` (`ItemDataResponse` carrying `ext102.presetMessage`).

> **Important Check-In Messages caveat (inReach Messenger & modern Garmin plans):**
> Newer Garmin accounts use **Check-In Messages** instead of legacy editable-text Preset Messages. When an inReach sends Check-In code `1–3` over Iridium SBD, the satellite payload carries the preset ID (`Message.preset_mesg_id`), and Garmin's servers expand the recipient-facing text using the account's Check-In language. Pushing a modified `PresetMessage.text` locally over BLE only affects what is displayed on-device (and can be overwritten on the next Garmin Messenger sync) — for custom recipient-facing text, use **Quick Texts (`dataType=3`)** or standard `CASUAL` text messages (`Smart.29 -> field 9`).

---

## `InReachWeatherService` (`Smart.34` & `Smart.31` `ext103`)

### RPCs & Notifications (`Smart.34`)
- `1` / `2`: `capabilitiesRequest` / `Response` (`1: maxProtocolVersion`, `2: repeated forecastTypes`, `3: repeated forecastProviders`, `4: maxLocationCount`, `5: repeated syncForecastTypes`).
  - Supported forecast types on inReach Messenger: `1=INREACH_BASIC`, `2=INREACH_PREMIUM`, `3=INREACH_MARINE` (`4=WBL_LAND` on newer firmware).
  - Providers: `1=DARK_SKY`, `2=OCENS`, `3=METEOBLUE`.
- `3` / `4`: `requestForecastRequest` / `Response` (`1: WeatherLocation { uuid, deleted, modifiedTime, point (ScPoint), name }`, `2: repeated forecastTypes`). *(Note: requesting a weather forecast transmits over satellite/plan quota.)*
- `5` / `6`: `syncRequest` / `Response`
- `7` / `8`: `subscribeRequest` / `Response` (`1: wantLocationModified`, `2: wantForecastStatus`)
- `9` / `10`: `locationModifiedNotification`, `forecastStatusNotification`

### Reading Cached Weather (`Smart.31` `ext103`)
`DataTypeConfig.ext103`:
- `1: requestInfo { 1: protocolVersion=1, 2: appUuid, 3: syncType (1=FULL, 2=INCREMENTAL) }`
- `2: locsAndForecastsQuery { 1: fixed32 modifiedAfter }` (returns `location` + `forecast` metadata)
- `3: forecastDetailQuery { 1: UUID forecastUuid, 2: fixed32 detailTimeBegin, 3: fixed32 detailTimeEnd }` (returns `daySummary`, `landDetail` with temp/feels-like/pressure/wind/gust/humidity/cloud/precip/UV/dewpoint/AQI/visibility/ceiling, and `marineDetail` with visibility/wind/gust/current/wave height & period!)

---

## Auxiliary Services

| Service | Smart Tag | Role |
|---|---:|---|
| **`ConnectIQHTTPService`** | `2` | Encrypted HTTP proxy (`5: rawResourceRequest` → `6: rawResourceResponse`). Uses `field 11: encryptedRequest { 1: cipherText, 2: iv (12B), 3: tag (16B) }` with the 16-byte AES-128-GCM key exchanged in `Core.FeatureCapabilities` ext `13`. Replying `{ status: 0, httpStatusCode: 0 }` signals no internet so the inReach routes over satellite. |
| **`DataTransferService`** | `7` | Chunked binary transfer (`dataDownload`, `initiateDataUpload`, `dataUpload`, `fileAccessItem`) used by attachments (`AVIF`/`OPUS`), configuration blobs, and files. |
| **`DeviceStatusService`** | `8` | Battery level & estimated hours (`remoteDeviceBatteryStatusRequest`), activity state, initial setup status, and passcode unlock. |
| **`CoreService`** | `13` | `syncRequest`, `getLocationRequest`, `locationUpdatedSetEnabledRequest`, `featureCapabilitiesRequest` (extensions `13, 14, 16, 18, 19, 20, 32, 46`), `connectionReadyNotification`, `checkPendingSoftwareRequest`, `timeSyncRequest`, `powerOffRequest`. |
| **`RealtimeSettingsService`** | `42` | Dynamic settings menus (`compositionRequest`, `settingsRequest`, `settingsChangeRequest`, `settingsUpdatedNotification`). |
| **`FileAccessService`** | `43` | General file pull/push/list/delete/flag/checksum management and firmware part number queries. |
| **`InReachConfigurationService`** | `50` | Push & poll status of device configuration blobs (`1: configureRequest`, `3: statusRequest`). |
| **`MessengerOnDeviceService`** | `53` | Hermes token exchange (`hermesTokenRequest`/`Response`), provider status, and Garmin Locate notifications. |
| **`InReachCallsService`** | `68` | SIP/voice call history sync (`ext105`), subscribe, and delete. |
| **`ConnectedDevicesReportingService`** | `77` | Multi-device connection status and connection alerts. |
| **`InReachChatEventSyncService`** | `93` | Chat event sync (`ext106`) for LiveTrack sessions and trusted-contact events. |
