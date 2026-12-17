# Messaging & SOS Protocol (`Smart.29` & `Smart.31` `ext100`)

`InReachMessagingService` (`GDI.Proto.Smart` field `29`) is the primary service for satellite/IP messaging, mailbox checks, account & plan state, media attachments, device activation, and emergency (SOS) sessions. Bulk message history retrieval uses `GenericItemTransferService` (`Smart.31`) with extension tag **`100`**.

---

## Complete `InReachMessagingService` (`Smart.29`) Field Map

| Fields | RPC / Notification | Description |
|---:|---|---|
| `1` / `2` | `capabilitiesRequest` / `capabilitiesResponse` | Negotiate `inreachCapabilities`, `messagingCapabilities`, `addressCapabilities`, `specialAddressCapabilities`, max message sizes, attachment support, IRIS versions, and `endpointType`. |
| `3` / `4` | `messagingStatusRequest` / `messagingStatusResponse` | Exchange locale (`en_US`) and read IMEI, `customerUuid`, `inreachAddress`, `phoneNumber`, `activationStatus`, **`emergencySession`** (read-only SOS state!), `mailboxCheckStatus`, `lastMailboxCheck`, `transports`, `disabledTransports`, `unitId`, `friendlyName`, and firmware version. |
| `5` / `6` | `mailboxCheckRequest` / `mailboxCheckResponse` | Trigger a satellite/IP mailbox check for inbound messages. |
| `7` / `8` | `messageSizeRequest` / `messageSizeResponse` | Validate recipient address(es) and query `maxSize` (e.g. `160`), `size`, `maxAttachmentSize`, `maxAddressesSize`, and `addressesSize`. |
| `9` / `10` | `sendMessageRequest` / `sendMessageResponse` | Queue an outbound casual/preset/binary message on the device (`SendMessageRequest { 1: required Message message }`). |
| `11` / `12` | `deleteMessageRequest` / `deleteMessageResponse` | Delete a single message on the device by `UUID`. |
| **`13` / `14`** | **`sendEmergencyMessageRequest` / `sendEmergencyMessageResponse`** | **SOS declaration & active-SOS chat messaging (see [SOS Emergency Protocol](#sos-emergency-protocol-static-reference) below).** |
| **`15` / `16`** | **`cancelEmergencyMessagingRequest` / `cancelEmergencyMessagingResponse`** | **Cancel an active SOS emergency session by `sessionUuid`.** |
| `17` / `18` | `messagingSubscribeRequest` / `messagingSubscribeResponse` | Subscribe to asynchronous device push notifications (12 boolean flags). |
| `19` | `mailboxCheckStatusNotification` | Push update for mailbox check state (`CHECKING=1` / `NOT_CHECKING=2`) and timestamp. |
| `20` | `messageStatusNotification` | Push delivery confirmation (`uuid`, `status`, GPS fix/location if supplied, `mediums`, `modifiedTime`, `sentTime`, `unitId`). |
| `21` | `messageReceivedNotification` | Push full `Message` when an inbound message arrives or when the user initiates a message from the device's physical buttons (also used Host → Dev to mirror phone-sent IP messages). |
| **`22`** | **`emergencyMessagingStatusNotification`** | **Push `EmergencySession` state changes (read-only SOS monitoring).** |
| `23` | `activationStatusNotification` | Push activation state transitions (`customerUuid`, `inreachAddress`, `activationStatus`). |
| `24` / `25` | `startMessageSyncRequest` / `startMessageSyncResponse` | Prompt the device to initiate a reverse `ext100` sync pull from the host. |
| `26` / `27` / `28` | `irisTokenRequest` / `Response` / `irisProviderNotification` | Exchange IRIS/IP messaging bearer & refresh tokens and queued count. |
| `29`–`39` | `attachmentDownload*`, `cancelAttachmentTransfer*`, `attachmentTransfer*`, `attachmentFileSync*`, `generateAttachmentFile*` | Picture (`AVIF`) and voice (`OPUS`) attachment upload/download and transfer progress (paired with `DataTransferService` `Smart.7`). |
| `40`–`46` | `activationStart*`, `activationStop*`, `activationStep*` | Over-the-air device activation flow. |
| `47` / `48` | `resendMessageRequest` / `resendMessageResponse` | Retry sending a failed regular message by `UUID`. |
| **`49` / `50`** | **`resendEmergencyMessageRequest` / `resendEmergencyMessageResponse`** | **Retry a failed emergency/SOS message (`1: uuid`, `2: appInfo`, `3: declare`).** |
| `51` / `52` / `53` | `planInfoRequest` / `Response` / `Notification` | Read subscription `PlanInfo` (`planName`, `planId`, `billingDayOfMonth`, limits, `unreliableEmergencyService`) and `DataUsage` (`bytesUsed`, `textMessagesUsed`, `presetsUsed`, `trackPointsUsed`, `mediaMessagesUsed`). |
| `54`–`58` | `deleteAllRequest` / `Response` / `Status*` / `Notification` | Bulk wipe selected data types (`MESSAGES=1`, `CONTACTS=2`, `PRESETS=4`, `QUICKTEXTS=8`, tokens, calls, chat events). |
| `59` / `60` | `placeCallRequest` / `placeCallResponse` | Initiate voice call (`1: phoneNumber`, `2: name`). |
| `61` | `messagingStatusNotification` | Push updated device/account status metadata. |
| `62`–`72` | `planChange*`, `planPriceInfo*`, `proUpgradeablePlanIdNotification` | Over-the-air subscription plan changes and pricing queries. |

---

## Message Wire Format & Garmin UUID Layout

### `Message` (`Smart.29` & `ext100`)
```protobuf
message Message {
  required GDI.Proto.DataTypes.UUID uuid = 1;
  optional bool received = 2;          // true = INBOUND, false = OUTBOUND
  optional uint32 status = 3;          // Bitmask: 0 = done/read, 1 = UNREAD, 2 = NOT_SENT, 4 = CANCELED
  optional TextMessage textMesg = 4;
  optional BinaryMessage binaryMesg = 5;
  optional uint32 presetMesgId = 6;
  optional uint64 mtmsn = 7;           // Iridium Mobile-Terminated Message Sequence Number
  optional uint32 mediums = 8;         // Bitmask: 1 = SATELLITE, 2 = INTERNET, 3 = SATELLITE+INTERNET
  optional bool encrypted = 9;
  optional bool isOtaUuid = 10;
  optional uint64 unitId = 11;
}
```

### `TextMessage`
```protobuf
message TextMessage {
  optional TextMessageType type = 1;              // 1=CASUAL, 2=EMERGENCY, 3=MAPSHARE_SUFFIX, 4=REF_POINT, 5=INFO
  optional GDI.Proto.DataTypes.UUID emergencySessionUuid = 2;
  repeated string addresses = 3;                  // E.164 phone ("+15551234567"), email, or inReach address
  optional uint32 specialAddresses = 4;           // Bitmask: 1=MAPSHARE, 2=FACEBOOK, 4=TWITTER, 8=INSTAGRAM
  optional string text = 5;                       // UTF-8 (emoji supported over Iridium!)
  optional fixed32 createTime = 6;                // Unix timestamp (seconds)
  optional GpsFix gpsFix = 7;                     // 4=TWO_D, 5=THREE_D, ...
  optional GDI.Proto.DataTypes.ScPoint location = 8; // sint32 ZigZag semicircles: deg = sint32 * (180 / 2^31)
  optional float altitude = 9;                    // meters
  optional float course = 10;                     // degrees
  optional float speed = 11;                      // m/s
  optional fixed32 modifiedTime = 12;             // Unix timestamp of last status/send update
  optional bool supplyLocation = 13;              // true = ask inReach device to attach its onboard GPS fix!
  repeated uint32 unresolvedAddresses = 14;
  optional fixed32 receivedTime = 15;             // Unix timestamp when received
  optional GroupType groupType = 16;              // 1=POST, 2=GROUP
  optional string senderAddress = 17;             // Sender address for inbound messages
  optional uint32 unresolvedSenderAddress = 18;
  optional ExclusiveAddress exclusiveAddress = 19;
  optional Attachment attachment = 20;
  repeated ExtraText extraText = 21;              // e.g. VOICE_TRANSCRIPTION
  optional uint32 groupIndex = 22;
  optional uint32 fragmentIndex = 23;
  optional InfoType infoType = 24;                // EMERGENCY_CONFIRMED=1, EMERGENCY_CANCELED=2, ...
  optional uint64 sentTime = 25;
}
```

### Garmin Message UUID Format
`GDI.Proto.DataTypes.UUID` encodes two little-endian `fixed64` integers (`mostSignificant`, `leastSignificant`). Outbound messages created by Garmin Messenger use a time-prefixed version-8 UUID:

```python
hi = ((unix_ts & 0xFFFFFFFF) << 32) | (rand16 << 16) | 0x8000 | rand8
lo = (0x80 << 56) | (rand40 << 16) | 0x8000
```

---

## Reading Stored Messages (`Smart.31` `ext100`)

1. **Negotiate Capabilities (`29.1`)** after the GFDI handshake (recommended so the device knows the client's messaging capability flags).
2. **Send `ItemListRequest` (`Smart.31 -> field 3`)** — omitting `sessionId` and `listOffset`:
   ```text
   Smart.31:
     field 3 (ItemListRequest):
       field 2 (DataTypeConfig):
         field 100 (InReachMessaging.DataTypeConfigExt):
           field 1 (mesgDateRange):
             field 1 [varint]:  0x213F (8511)  # messagingCapabilities filter bitmask!
             field 2 [fixed32]: dateBegin      # Unix seconds (e.g. 0 for all history)
             field 3 [fixed32]: dateEnd        # Unix seconds (e.g. now + 3600)
   ```
   > **Important:** `field 1` (`messagingCapabilities`) must be a non-zero bitmask of the message types to retrieve (e.g., `0x213F` = `CASUAL | EMERGENCY | GENERIC_BINARY | CASUAL_MAPSHARE_SUFFIX | CASUAL_REFERENCE_POINT | BIDIRECTIONAL_SYNC | GROUP_MESSAGING | RICH_OTA`). Passing `0` returns `status = 2 (NO_ITEMS)`.
3. **Parse `ItemListResponse` (`Smart.31 -> field 4`):**
   - `field 1 = 1 (SUCCESS)`, `field 3 = sessionId`, `field 4` repeated `GenericItemReference`:
     - `field 100 -> field 2` (`mesgMetadata`) contains the message `uuid` (`field 1`), `received` (`field 2`), `status` (`field 3`), `hasLocation` (`field 4`), `modifiedTime` (`field 5`), `mediums` (`field 9`), and `unitId` (`field 13`).
4. **Fetch Full Bodies via `ItemDataRequest` (`Smart.31 -> field 5`):**
   - **Critical detail:** Do **not** echo `field 100 -> field 2` (`mesgMetadata`) back to the device. Wrap each requested `UUID` in **`field 100 -> field 1` (`requestDetail`)**:
   ```text
   Smart.31:
     field 5 (ItemDataRequest):
       field 1 [varint]: sessionId
       field 6 (items):
         field 100:
           field 1 (requestDetail):
             field 1 [msg]:    UUID { 1: fixed64 hi, 2: fixed64 lo }
             field 2 [varint]: 0   # metadataOnly = false
   ```
5. **Receive `ItemDataResponse` (`Smart.31 -> field 6`):** Each `field 4 -> field 100 -> field 1` is a complete `Message`.
6. **Close Session (`Smart.31 -> field 11`):** Send one-way `SessionCompletedNotification { 1: sessionId, 2: 1 (COMPLETE) }`.

---

## Sending an Outbound Message (`Smart.29 -> field 9 / 10`)

1. **Optional recipient/size check (`29.7 -> 29.8`):**
   - Request: `{ 1: 1 (CASUAL), 2: "+15551234567", 6: 1 (POST) }`
   - Response: `{ 1: 1 (OK), 2: 160 (maxSize), 3: 0, 5: 240 (maxAddressesSize), 6: 12 (addressesSize) }`
2. **Send `SendMessageRequest` (`Smart.29 -> field 9`):**
   ```text
   Smart.29:
     field 9 (SendMessageRequest):
       field 1 (Message):
         field 1: UUID (Garmin time-prefixed UUID)
         field 4 (TextMessage):
           field 1 [varint]:  1              # CASUAL
           field 3 [str]:     "+15551234567" # recipient
           field 5 [str]:     "Hello!"       # message text
           field 6 [fixed32]: unix_ts        # creation time
           field 13 [varint]: 1              # supplyLocation = true (device attaches onboard GPS!)
           field 16 [varint]: 1              # groupType = POST
         field 10 [varint]: 1                # isOtaUuid = true
   ```
3. **Receive `SendMessageResponse` (`Smart.29 -> field 10`):**
   - `field 1 = 1 (OK)`, `field 2 = echoed UUID`.
4. **Delivery Confirmation:**
   - Subscribe via `29.17` (`wantMessageStatus = true`, `wantMessageReceived = true`, etc.).
   - Once the Iridium SBD burst succeeds, the device beeps and pushes **`29.20` (`MessageStatusNotification`)** with `status = 0` (`NOT_SENT` cleared), `mediums = 1` (`SATELLITE`), `modifiedTime = sent_unix_ts`, and the attached GPS fix if `supplyLocation` was set.

---

## SOS Emergency Protocol (Static Reference)

> [!CAUTION]
> **DO NOT TEST AGAINST A LIVE ACTIVATED DEVICE.** Sending `SendEmergencyMessageRequest` (`29.13`) with `declare = true` initiates a real Search & Rescue emergency with Garmin Response. All information below was obtained purely through static protobuf schema analysis—never tested live.

### Read-Only SOS Monitoring (Safe)
1. **Poll current SOS state:** Call `MessagingStatusRequest` (`Smart.29 -> field 3`). In `MessagingStatusResponse` (`29.4`), inspect **`field 4` (`emergencySession`)**:
   ```protobuf
   message EmergencySession {
     required EmergencySessionStatus status = 1; // 1=NOT_AVAILABLE, 2=OFF, 3=DECLARED, 4=CONFIRMED, 5=ATTEMPTING_TO_CANCEL, 6=CANCELED
     optional GDI.Proto.DataTypes.UUID sessionUuid = 2;
     repeated SarContact sarContacts = 3;        // { 1: string address }
   }
   ```
   A normal idle device reports `status = 2 (OFF)` with no `sessionUuid`.
2. **Subscribe to live SOS state changes:** Set `wantEmergencyMessageStatus = true` (`field 4`) in `MessagingSubscribeRequest` (`29.17`). Any transition (e.g., physical SOS button pressed on the device) pushes **`29.22` (`EmergencyMessagingStatusNotification`)** carrying `{ 1: required EmergencySession session }`.

### SOS Action RPCs (Documented for Protocol Completeness Only)
- **Declare SOS / Send Emergency Chat (`29.13` → `29.14`):**
  ```protobuf
  message SendEmergencyMessageRequest {
    optional GDI.Proto.DataTypes.UUID uuid = 1;
    optional TextMessage textMesg = 2;  // type = EMERGENCY (2), emergencySessionUuid, text, supplyLocation, ...
    optional string appInfo = 3;
    optional bool declare = 4;          // true = initiate/declare SOS; false = chat message within active session
  }
  message SendEmergencyMessageResponse {
    required SendEmergencyMessageStatus status = 1; // 1=OK, 4=ALREADY_IN_EMERGENCY, 8=EMERGENCY_NOT_STARTED, ...
    optional GDI.Proto.DataTypes.UUID uuid = 2;
  }
  ```
- **Cancel Active SOS (`29.15` → `29.16`):**
  ```protobuf
  message CancelEmergencyMessagingRequest {
    required GDI.Proto.DataTypes.UUID sessionUuid = 1;
  }
  message CancelEmergencyMessagingResponse {
    required CancelEmergencyStatus status = 1; // 1=OK, 2=GENERIC_ERROR, 3=SESSION_MISMATCH
  }
  ```
- **Resend Failed SOS Message (`29.49` → `29.50`):**
  ```protobuf
  message ResendEmergencyMessageRequest {
    required GDI.Proto.DataTypes.UUID uuid = 1;
    optional string appInfo = 2;
    optional bool declare = 3;
  }
  ```
- **Emergency Info Messages (`TextMessage.type = INFO (5)`):** Garmin Response confirmation/cancellation updates arrive as `TextMessage` records with `infoType` (`field 24`): `1 = EMERGENCY_CONFIRMED`, `2 = EMERGENCY_CANCELED`, `3 = SAR_CONTACT_ADDED_SOS_ONLY`, `4 = SAR_CONTACT_REMOVED`, `5 = SAR_CONTACT_REMOVED_SOS_ONLY`.
