# Wire Enums & Capability Bitmasks

All integer values below were extracted statically from Garmin Messenger (`3.3.1`) protobuf enum definitions and cross-verified against live inReach Messenger BLE sessions.

---

## Multi-Link Service IDs

| ID | Name | Supported on inReach Messenger |
|---:|---|---|
| `1` | `GFDI` | Yes (primary MLR channel) |
| `2` | `NFC` | No |
| `3` | `HEALTH_SDK` | No |
| `4` | `REGISTRATION` | Yes |
| `5` | `CONNEXT` | No |
| `6`–`13` | `REAL_TIME_HR`..`REAL_TIME_STRESS` | No |
| `14` | `AUTH_STATUS` | No |
| `15` | `ECHO` | Yes |
| `16` | `REAL_TIME_ACCELEROMETER` | No |
| `17` | `REAL_TIME_SPAM` | Yes |
| `18`–`21` | `REAL_TIME_BMX_RAW`..`REAL_TIME_RESPIRATION` | No |
| `22` | `KEEP_ALIVE` | Yes |
| `26` | `REAL_TIME_ACTIVE_TIME` | No |

---

## Messaging Capability Bitmasks (`Smart.29 -> 1/2` & `ext100`)

### `inreachCapabilities` (bitmask)
| Bit | Value | Name |
|---:|---:|---|
| 0 | `0x01` | `TRACKING` |
| 1 | `0x02` | `CONTACT_SYNC` |
| 2 | `0x04` | `WEATHER` |
| 3 | `0x08` | `CONFIGURATION` |
| 4 | `0x10` | `CALLS` |
| 5 | `0x20` | `CHAT_EVENTS` |

### `messagingCapabilities` (bitmask — also used as `ext100` `mesgDateRange` filter!)
| Bit | Value | Name |
|---:|---:|---|
| 0 | `0x00001` | `CASUAL` |
| 1 | `0x00002` | `EMERGENCY` |
| 2 | `0x00004` | `GENERIC_BINARY` |
| 3 | `0x00008` | `CASUAL_MAPSHARE_SUFFIX` |
| 4 | `0x00010` | `CASUAL_REFERENCE_POINT` |
| 5 | `0x00020` | `BIDIRECTIONAL_SYNC` |
| 6 | `0x00040` | `PROVIDES_IRIS_SERVICE` |
| 7 | `0x00080` | `USES_IRIS_SERVICE` |
| 8 | `0x00100` | `GROUP_MESSAGING` |
| 9 | `0x00200` | `MEDIA_MESSAGING` |
| 10 | `0x00400` | `ACTIVATION` |
| 11 | `0x00800` | `RESEND` |
| 12 | `0x01000` | `PLAN_INFO` |
| 13 | `0x02000` | `RICH_OTA` |
| 14 | `0x04000` | `MEDIA_LONG_TEXT_SYNC` |
| 15 | `0x08000` | `DELETE_ALL` |
| 16 | `0x10000` | `ATTACHMENT_SATELLITE_DOWNLOAD` |
| 17 | `0x20000` | `MESSAGE_OWNERSHIP` |
| 18 | `0x40000` | `PLAN_CHANGE` |
| 19 | `0x80000` | `INFO_MESSAGES` |

*(Garmin Messenger requests `0x213F` = bits `0,1,2,3,4,5,8,13` in `ext100` `ItemListRequest`.)*

### `addressCapabilities` & `specialAddressCapabilities`
- **`addressCapabilities`:** `SMS = 1`, `EMAIL = 2`, `INREACH = 4`, `IMEI = 8`
- **`specialAddressCapabilities`:** `MAPSHARE = 1`, `FACEBOOK = 2`, `TWITTER = 4`, `INSTAGRAM = 8`

---

## Messaging & SOS Enums

| Enum | Values |
|---|---|
| **`Message.status` (bitmask)** | `0 = READ/SENT`, `1 = UNREAD`, `2 = NOT_SENT`, `4 = CANCELED` |
| **`Message.mediums` (bitmask)** | `0 = NONE`, `1 = SATELLITE`, `2 = INTERNET`, `3 = SATELLITE + INTERNET` |
| **`TextMessage.type`** | `1 = CASUAL`, `2 = EMERGENCY`, `3 = CASUAL_MAPSHARE_SUFFIX`, `4 = CASUAL_REFERENCE_POINT`, `5 = INFO` |
| **`TextMessage.groupType`** | `1 = POST`, `2 = GROUP` |
| **`TextMessage.infoType`** | `0 = UNKNOWN`, `1 = EMERGENCY_CONFIRMED`, `2 = EMERGENCY_CANCELED`, `3 = SAR_CONTACT_ADDED_SOS_ONLY`, `4 = SAR_CONTACT_REMOVED`, `5 = SAR_CONTACT_REMOVED_SOS_ONLY` |
| **`EmergencySession.status`** | `1 = NOT_AVAILABLE`, `2 = OFF`, `3 = DECLARED`, `4 = CONFIRMED`, `5 = ATTEMPTING_TO_CANCEL`, `6 = CANCELED` |
| **`ActivationStatus`** | `0 = UNKNOWN`, `1 = INACTIVE`, `2 = ACTIVE`, `3 = ACTIVE_BYPASSED`, `4 = SUSPENDED`, `5 = ACTIVE_SOS_ONLY` |
| **`TransportType`** | `0 = UNKNOWN`, `1 = TRANSPORT_SBD` (Iridium SBD), `2 = TRANSPORT_IMT` (Iridium IMT), `3 = TRANSPORT_NTN` (3GPP NTN), `4 = TRANSPORT_LTE`, `5 = TRANSPORT_PHONE`, `6 = TRANSPORT_WIFI` |
| **`MailboxCheckStatus`** | `1 = CHECKING`, `2 = NOT_CHECKING` |
| **`MessageQueryType` (`ext100`)** | `1 = ALL_MESSAGES`, `2 = READ_STATUS_UPDATED` |
| **`AttachmentType`** | `0 = UNKNOWN`, `1 = PICTURE`, `2 = VOICE` |
| **`AttachmentFormat`** | `0 = UNKNOWN`, `1 = AVIF`, `2 = OPUS` |
| **`AttachmentQuality`** | `0 = UNKNOWN`, `1 = SATELLITE_PREVIEW`, `2 = SATELLITE_STANDARD`, `3 = INTERNET_STANDARD`, `4 = WEARABLE_STANDARD` |
| **`SendMessageStatus` (`29.10`)** | `1 = OK`, `2 = GENERIC_ERROR`, `3 = BAD_MESG_UUID`, `4 = DUPE_MESG_UUID`, `8 = MESG_TOO_LARGE`, `9 = NO_RECIPIENT`, `10 = NO_TEXT`, `11 = INVALID_ADDRESS`, `15 = NOT_ACTIVATED`, `36 = UNSUPPORTED_BY_PLAN` |
| **`SendEmergencyStatus` (`29.14`)** | `1 = OK`, `2 = GENERIC_ERROR`, `3 = NOT_AVAILABLE`, `4 = ALREADY_IN_EMERGENCY`, `8 = EMERGENCY_NOT_STARTED`, `10 = AMBIGUOUS_REQUEST` |
| **`CancelEmergencyStatus` (`29.16`)** | `1 = OK`, `2 = GENERIC_ERROR`, `3 = SESSION_MISMATCH` |

---

## GPS, Tracking, Contacts, Weather & Transfer Enums

| Enum | Values |
|---|---|
| **`GpsFix`** | `1 = FORCE_NO_SOLUTION`, `2 = NO_SOLUTION`, `3 = DEAD_RECKONING`, `4 = TWO_D`, `5 = THREE_D`, `6 = TWO_D_DIFFERENTIAL`, `7 = THREE_D_DIFFERENTIAL` |
| **`TrackingState`** | `1 = OFF`, `2 = NORMAL`, `3 = EMERGENCY` |
| **`TrackingSetting`** | `1 = MOVING_INTERVAL`, `2 = RESTING_INTERVAL`, `3 = RESTING_DISTANCE` |
| **`TrackingSpecialValue`** | `1 = MOVING_INTERVAL_OFF`, `2 = RESTING_INTERVAL_SAME_AS_MOVING`, `3 = RESTING_DISTANCE_OFF` |
| **`TrackingPointType`** | `0 = UNKNOWN`, `1 = START`, `2 = NORMAL`, `3 = STOP` |
| **`TrackingPointStatus`** | `0 = UNKNOWN`, `1 = FAILED`, `2 = PENDING`, `3 = COMPLETE` |
| **`ContactSyncDataType` (`ext102`)** | `1 = CONTACT`, `2 = PRESET_MESSAGE`, `3 = QUICK_TEXT`, `4 = MESSENGER_ACCOUNT`, `5 = TRUSTED_CONTACT`, `6 = TRUSTING_CONTACT`, `7 = CONTACT_LOCATION` |
| **`SyncType`** | `1 = FULL`, `2 = INCREMENTAL` |
| **`WeatherForecastType`** | `0 = INVALID`, `1 = INREACH_BASIC`, `2 = INREACH_PREMIUM`, `3 = INREACH_MARINE`, `4 = WBL_LAND` |
| **`WeatherProvider`** | `0 = UNKNOWN`, `1 = DARK_SKY`, `2 = OCENS`, `3 = METEOBLUE` |
| **`WeatherForecastStatus`** | `0 = UNKNOWN`, `1 = REQUEST_ERROR`, `2 = WAITING_FOR_GPS`, `3 = QUEUED`, `4 = WAITING_FOR_REPLY`, `5 = RECEIVED` |
| **`PrecipitationType`** | `0 = UNKNOWN`, `1 = NONE`, `2 = RAIN`, `3 = SNOW`, `4 = SLEET` |
| **`AirQuality`** | `0 = INVALID`, `1 = GOOD`, `2 = MODERATE`, `3 = UNHEALTHY_SENSITIVE`, `4 = UNHEALTHY`, `5 = VERY_UNHEALTHY`, `6 = HAZARDOUS` |
| **`GIT ItemListStatus` (`31.4`)** | `1 = SUCCESS`, `2 = NO_ITEMS`, `3 = ABORT`, `4 = ERROR`, `5 = INVALID_SESSION_ID`, `6 = INVALID_LIST_OFFSET`, `7 = WRONG_SESSION_TYPE`, `8 = UNSUPPORTED_DATA_TYPE`, `10 = DATA_TYPE_IS_BUSY`, `11 = SYSTEM_IS_BUSY`, `12 = TRANSFER_LIMIT` |
| **`GIT ItemDataStatus` (`31.6`)** | `1 = SUCCESS`, `2 = INVALID_ITEM`, `3 = ABORT`, `4 = ERROR`, `5 = INVALID_SESSION_ID`, `6 = UNSUPPORTED_REQUEST_TYPE`, `7 = REQUEST_TOO_LARGE` |
| **`GIT SessionEndReason` (`31.9`/`31.11`)** | `1 = COMPLETE`, `2 = ERROR`, `3 = TIMEOUT`, `4 = USER_CANCEL`, `5 = SHUTDOWN`, `6 = RESTART`, `7 = APP_RESTRICTION`, `8 = APP_CLOSE` |
| **`BatteryStatus` (`Smart.8`)** | `0 = UNKNOWN`, `1 = NORMAL`, `2 = LOW`, `3 = CRITICAL`, `4 = CHARGING`, `5 = FULLY_CHARGED`, `6 = ERROR` |
