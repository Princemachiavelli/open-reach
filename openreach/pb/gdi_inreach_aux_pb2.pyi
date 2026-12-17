import gdi_data_types_pb2 as _gdi_data_types_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor
CALLS_CONFIG_FIELD_NUMBER: _ClassVar[int]
calls_config: _descriptor.FieldDescriptor
CALLS_DATA_FIELD_NUMBER: _ClassVar[int]
calls_data: _descriptor.FieldDescriptor
CHAT_EVENT_DATA_FIELD_NUMBER: _ClassVar[int]
chat_event_data: _descriptor.FieldDescriptor

class ConfigFileRef(_message.Message):
    __slots__ = ("id", "size")
    ID_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    id: int
    size: int
    def __init__(self, id: _Optional[int] = ..., size: _Optional[int] = ...) -> None: ...

class ConfigureRequest(_message.Message):
    __slots__ = ("uuid", "configuration_file")
    UUID_FIELD_NUMBER: _ClassVar[int]
    CONFIGURATION_FILE_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    configuration_file: ConfigFileRef
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., configuration_file: _Optional[_Union[ConfigFileRef, _Mapping]] = ...) -> None: ...

class ConfigureResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class ConfigStatusRequest(_message.Message):
    __slots__ = ("uuid",)
    UUID_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class ConfigStatusResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class InReachConfigurationService(_message.Message):
    __slots__ = ("configure_request", "configure_response", "status_request", "status_response")
    CONFIGURE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONFIGURE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    STATUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    STATUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    configure_request: ConfigureRequest
    configure_response: ConfigureResponse
    status_request: ConfigStatusRequest
    status_response: ConfigStatusResponse
    def __init__(self, configure_request: _Optional[_Union[ConfigureRequest, _Mapping]] = ..., configure_response: _Optional[_Union[ConfigureResponse, _Mapping]] = ..., status_request: _Optional[_Union[ConfigStatusRequest, _Mapping]] = ..., status_response: _Optional[_Union[ConfigStatusResponse, _Mapping]] = ...) -> None: ...

class HermesTokenRequest(_message.Message):
    __slots__ = ("phone_number", "instance_id")
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    phone_number: str
    instance_id: _gdi_data_types_pb2.UUID
    def __init__(self, phone_number: _Optional[str] = ..., instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class HermesTokenResponse(_message.Message):
    __slots__ = ("status", "phone_number", "instance_id", "bearer_token", "bearer_token_expiration", "refresh_token", "environment")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    BEARER_TOKEN_FIELD_NUMBER: _ClassVar[int]
    BEARER_TOKEN_EXPIRATION_FIELD_NUMBER: _ClassVar[int]
    REFRESH_TOKEN_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    status: int
    phone_number: str
    instance_id: _gdi_data_types_pb2.UUID
    bearer_token: str
    bearer_token_expiration: int
    refresh_token: str
    environment: int
    def __init__(self, status: _Optional[int] = ..., phone_number: _Optional[str] = ..., instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., bearer_token: _Optional[str] = ..., bearer_token_expiration: _Optional[int] = ..., refresh_token: _Optional[str] = ..., environment: _Optional[int] = ...) -> None: ...

class HermesProviderNotification(_message.Message):
    __slots__ = ("service_status", "hermes_token_available", "phone_number", "environment")
    SERVICE_STATUS_FIELD_NUMBER: _ClassVar[int]
    HERMES_TOKEN_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    service_status: int
    hermes_token_available: bool
    phone_number: str
    environment: int
    def __init__(self, service_status: _Optional[int] = ..., hermes_token_available: _Optional[bool] = ..., phone_number: _Optional[str] = ..., environment: _Optional[int] = ...) -> None: ...

class LocatePayload(_message.Message):
    __slots__ = ("session_start_time", "session_end_time")
    SESSION_START_TIME_FIELD_NUMBER: _ClassVar[int]
    SESSION_END_TIME_FIELD_NUMBER: _ClassVar[int]
    session_start_time: int
    session_end_time: int
    def __init__(self, session_start_time: _Optional[int] = ..., session_end_time: _Optional[int] = ...) -> None: ...

class LocateNotification(_message.Message):
    __slots__ = ("type", "locate_payload")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LOCATE_PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    type: int
    locate_payload: LocatePayload
    def __init__(self, type: _Optional[int] = ..., locate_payload: _Optional[_Union[LocatePayload, _Mapping]] = ...) -> None: ...

class MessengerOnDeviceService(_message.Message):
    __slots__ = ("hermes_token_request", "hermes_token_response", "hermes_provider_notifications", "locate_notification")
    HERMES_TOKEN_REQUEST_FIELD_NUMBER: _ClassVar[int]
    HERMES_TOKEN_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    HERMES_PROVIDER_NOTIFICATIONS_FIELD_NUMBER: _ClassVar[int]
    LOCATE_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    hermes_token_request: HermesTokenRequest
    hermes_token_response: HermesTokenResponse
    hermes_provider_notifications: HermesProviderNotification
    locate_notification: LocateNotification
    def __init__(self, hermes_token_request: _Optional[_Union[HermesTokenRequest, _Mapping]] = ..., hermes_token_response: _Optional[_Union[HermesTokenResponse, _Mapping]] = ..., hermes_provider_notifications: _Optional[_Union[HermesProviderNotification, _Mapping]] = ..., locate_notification: _Optional[_Union[LocateNotification, _Mapping]] = ...) -> None: ...

class CallSyncRequestInfo(_message.Message):
    __slots__ = ("protocol_version", "app_uuid", "sync_type")
    PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    APP_UUID_FIELD_NUMBER: _ClassVar[int]
    SYNC_TYPE_FIELD_NUMBER: _ClassVar[int]
    protocol_version: int
    app_uuid: _gdi_data_types_pb2.UUID
    sync_type: int
    def __init__(self, protocol_version: _Optional[int] = ..., app_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., sync_type: _Optional[int] = ...) -> None: ...

class CallRecord(_message.Message):
    __slots__ = ("sip_call_id", "source", "category", "sip_address", "phone_number", "from_device_id", "to_device_id", "call_time", "updated_time", "duration", "state")
    SIP_CALL_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    SIP_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    FROM_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    TO_DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    CALL_TIME_FIELD_NUMBER: _ClassVar[int]
    UPDATED_TIME_FIELD_NUMBER: _ClassVar[int]
    DURATION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    sip_call_id: str
    source: int
    category: int
    sip_address: str
    phone_number: str
    from_device_id: str
    to_device_id: str
    call_time: int
    updated_time: int
    duration: int
    state: int
    def __init__(self, sip_call_id: _Optional[str] = ..., source: _Optional[int] = ..., category: _Optional[int] = ..., sip_address: _Optional[str] = ..., phone_number: _Optional[str] = ..., from_device_id: _Optional[str] = ..., to_device_id: _Optional[str] = ..., call_time: _Optional[int] = ..., updated_time: _Optional[int] = ..., duration: _Optional[int] = ..., state: _Optional[int] = ...) -> None: ...

class InReachCallsService(_message.Message):
    __slots__ = ("sync_request", "sync_response", "subscribe_request", "subscribe_response", "delete_call_request", "delete_call_response", "call_updated_notification")
    class SyncRequest(_message.Message):
        __slots__ = ("request_info",)
        REQUEST_INFO_FIELD_NUMBER: _ClassVar[int]
        request_info: CallSyncRequestInfo
        def __init__(self, request_info: _Optional[_Union[CallSyncRequestInfo, _Mapping]] = ...) -> None: ...
    class SyncResponse(_message.Message):
        __slots__ = ("status",)
        STATUS_FIELD_NUMBER: _ClassVar[int]
        status: int
        def __init__(self, status: _Optional[int] = ...) -> None: ...
    class SubscribeRequest(_message.Message):
        __slots__ = ("want_call_updated",)
        WANT_CALL_UPDATED_FIELD_NUMBER: _ClassVar[int]
        want_call_updated: bool
        def __init__(self, want_call_updated: _Optional[bool] = ...) -> None: ...
    class SubscribeResponse(_message.Message):
        __slots__ = ("status",)
        STATUS_FIELD_NUMBER: _ClassVar[int]
        status: int
        def __init__(self, status: _Optional[int] = ...) -> None: ...
    class DeleteCallRequest(_message.Message):
        __slots__ = ("sip_call_id",)
        SIP_CALL_ID_FIELD_NUMBER: _ClassVar[int]
        sip_call_id: str
        def __init__(self, sip_call_id: _Optional[str] = ...) -> None: ...
    class DeleteCallResponse(_message.Message):
        __slots__ = ("status",)
        STATUS_FIELD_NUMBER: _ClassVar[int]
        status: int
        def __init__(self, status: _Optional[int] = ...) -> None: ...
    class CallUpdatedNotification(_message.Message):
        __slots__ = ("updated_time",)
        UPDATED_TIME_FIELD_NUMBER: _ClassVar[int]
        updated_time: int
        def __init__(self, updated_time: _Optional[int] = ...) -> None: ...
    SYNC_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SYNC_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    DELETE_CALL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    DELETE_CALL_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CALL_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    sync_request: InReachCallsService.SyncRequest
    sync_response: InReachCallsService.SyncResponse
    subscribe_request: InReachCallsService.SubscribeRequest
    subscribe_response: InReachCallsService.SubscribeResponse
    delete_call_request: InReachCallsService.DeleteCallRequest
    delete_call_response: InReachCallsService.DeleteCallResponse
    call_updated_notification: InReachCallsService.CallUpdatedNotification
    def __init__(self, sync_request: _Optional[_Union[InReachCallsService.SyncRequest, _Mapping]] = ..., sync_response: _Optional[_Union[InReachCallsService.SyncResponse, _Mapping]] = ..., subscribe_request: _Optional[_Union[InReachCallsService.SubscribeRequest, _Mapping]] = ..., subscribe_response: _Optional[_Union[InReachCallsService.SubscribeResponse, _Mapping]] = ..., delete_call_request: _Optional[_Union[InReachCallsService.DeleteCallRequest, _Mapping]] = ..., delete_call_response: _Optional[_Union[InReachCallsService.DeleteCallResponse, _Mapping]] = ..., call_updated_notification: _Optional[_Union[InReachCallsService.CallUpdatedNotification, _Mapping]] = ...) -> None: ...

class CallsDataTypeConfig(_message.Message):
    __slots__ = ("request_info", "updated_time", "max_item_count")
    REQUEST_INFO_FIELD_NUMBER: _ClassVar[int]
    UPDATED_TIME_FIELD_NUMBER: _ClassVar[int]
    MAX_ITEM_COUNT_FIELD_NUMBER: _ClassVar[int]
    request_info: CallSyncRequestInfo
    updated_time: int
    max_item_count: int
    def __init__(self, request_info: _Optional[_Union[CallSyncRequestInfo, _Mapping]] = ..., updated_time: _Optional[int] = ..., max_item_count: _Optional[int] = ...) -> None: ...

class CallsItemData(_message.Message):
    __slots__ = ("call",)
    CALL_FIELD_NUMBER: _ClassVar[int]
    call: CallRecord
    def __init__(self, call: _Optional[_Union[CallRecord, _Mapping]] = ...) -> None: ...

class ConnectedDevice(_message.Message):
    __slots__ = ("device_name", "unit_id")
    DEVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    device_name: str
    unit_id: int
    def __init__(self, device_name: _Optional[str] = ..., unit_id: _Optional[int] = ...) -> None: ...

class ConnectedDevicesReportingService(_message.Message):
    __slots__ = ("connected_devices_request", "connected_devices_response")
    Extensions: _python_message._ExtensionDict
    class ConnectedDevicesRequest(_message.Message):
        __slots__ = ()
        def __init__(self) -> None: ...
    class ConnectedDevicesResponse(_message.Message):
        __slots__ = ("connected_devices",)
        CONNECTED_DEVICES_FIELD_NUMBER: _ClassVar[int]
        connected_devices: _containers.RepeatedCompositeFieldContainer[ConnectedDevice]
        def __init__(self, connected_devices: _Optional[_Iterable[_Union[ConnectedDevice, _Mapping]]] = ...) -> None: ...
    CONNECTED_DEVICES_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_DEVICES_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    connected_devices_request: ConnectedDevicesReportingService.ConnectedDevicesRequest
    connected_devices_response: ConnectedDevicesReportingService.ConnectedDevicesResponse
    def __init__(self, connected_devices_request: _Optional[_Union[ConnectedDevicesReportingService.ConnectedDevicesRequest, _Mapping]] = ..., connected_devices_response: _Optional[_Union[ConnectedDevicesReportingService.ConnectedDevicesResponse, _Mapping]] = ...) -> None: ...

class ChatEventUser(_message.Message):
    __slots__ = ("user_id", "address")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    user_id: _gdi_data_types_pb2.UUID
    address: str
    def __init__(self, user_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., address: _Optional[str] = ...) -> None: ...

class LiveTrackSessionData(_message.Message):
    __slots__ = ("session_uuid", "session_name", "session_start_time", "session_end_time", "customer_uuid")
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    SESSION_NAME_FIELD_NUMBER: _ClassVar[int]
    SESSION_START_TIME_FIELD_NUMBER: _ClassVar[int]
    SESSION_END_TIME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_UUID_FIELD_NUMBER: _ClassVar[int]
    session_uuid: _gdi_data_types_pb2.UUID
    session_name: str
    session_start_time: int
    session_end_time: int
    customer_uuid: _gdi_data_types_pb2.UUID
    def __init__(self, session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., session_name: _Optional[str] = ..., session_start_time: _Optional[int] = ..., session_end_time: _Optional[int] = ..., customer_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class ChatEvent(_message.Message):
    __slots__ = ("uuid", "sender", "recipient", "type", "should_notify", "received_time", "read_time", "updated_time", "livetrack_data")
    UUID_FIELD_NUMBER: _ClassVar[int]
    SENDER_FIELD_NUMBER: _ClassVar[int]
    RECIPIENT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    SHOULD_NOTIFY_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_TIME_FIELD_NUMBER: _ClassVar[int]
    READ_TIME_FIELD_NUMBER: _ClassVar[int]
    UPDATED_TIME_FIELD_NUMBER: _ClassVar[int]
    LIVETRACK_DATA_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    sender: ChatEventUser
    recipient: ChatEventUser
    type: int
    should_notify: bool
    received_time: int
    read_time: int
    updated_time: int
    livetrack_data: LiveTrackSessionData
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., sender: _Optional[_Union[ChatEventUser, _Mapping]] = ..., recipient: _Optional[_Union[ChatEventUser, _Mapping]] = ..., type: _Optional[int] = ..., should_notify: _Optional[bool] = ..., received_time: _Optional[int] = ..., read_time: _Optional[int] = ..., updated_time: _Optional[int] = ..., livetrack_data: _Optional[_Union[LiveTrackSessionData, _Mapping]] = ...) -> None: ...

class InReachChatEventSyncService(_message.Message):
    __slots__ = ("capabilities_request", "capabilities_response", "subscribe_request", "subscribe_response", "chat_events_updated_notification")
    Extensions: _python_message._ExtensionDict
    class Capabilities(_message.Message):
        __slots__ = ("chat_event_types",)
        CHAT_EVENT_TYPES_FIELD_NUMBER: _ClassVar[int]
        chat_event_types: _containers.RepeatedScalarFieldContainer[int]
        def __init__(self, chat_event_types: _Optional[_Iterable[int]] = ...) -> None: ...
    class CapabilitiesRequest(_message.Message):
        __slots__ = ("capabilities",)
        CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
        capabilities: InReachChatEventSyncService.Capabilities
        def __init__(self, capabilities: _Optional[_Union[InReachChatEventSyncService.Capabilities, _Mapping]] = ...) -> None: ...
    class CapabilitiesResponse(_message.Message):
        __slots__ = ("capabilities",)
        CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
        capabilities: InReachChatEventSyncService.Capabilities
        def __init__(self, capabilities: _Optional[_Union[InReachChatEventSyncService.Capabilities, _Mapping]] = ...) -> None: ...
    class SubscribeRequest(_message.Message):
        __slots__ = ("want_chat_events_updated",)
        WANT_CHAT_EVENTS_UPDATED_FIELD_NUMBER: _ClassVar[int]
        want_chat_events_updated: bool
        def __init__(self, want_chat_events_updated: _Optional[bool] = ...) -> None: ...
    class SubscribeResponse(_message.Message):
        __slots__ = ("status",)
        STATUS_FIELD_NUMBER: _ClassVar[int]
        status: int
        def __init__(self, status: _Optional[int] = ...) -> None: ...
    class ChatEventsUpdatedNotification(_message.Message):
        __slots__ = ("updated_time",)
        UPDATED_TIME_FIELD_NUMBER: _ClassVar[int]
        updated_time: int
        def __init__(self, updated_time: _Optional[int] = ...) -> None: ...
    CAPABILITIES_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CHAT_EVENTS_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    capabilities_request: InReachChatEventSyncService.CapabilitiesRequest
    capabilities_response: InReachChatEventSyncService.CapabilitiesResponse
    subscribe_request: InReachChatEventSyncService.SubscribeRequest
    subscribe_response: InReachChatEventSyncService.SubscribeResponse
    chat_events_updated_notification: InReachChatEventSyncService.ChatEventsUpdatedNotification
    def __init__(self, capabilities_request: _Optional[_Union[InReachChatEventSyncService.CapabilitiesRequest, _Mapping]] = ..., capabilities_response: _Optional[_Union[InReachChatEventSyncService.CapabilitiesResponse, _Mapping]] = ..., subscribe_request: _Optional[_Union[InReachChatEventSyncService.SubscribeRequest, _Mapping]] = ..., subscribe_response: _Optional[_Union[InReachChatEventSyncService.SubscribeResponse, _Mapping]] = ..., chat_events_updated_notification: _Optional[_Union[InReachChatEventSyncService.ChatEventsUpdatedNotification, _Mapping]] = ...) -> None: ...

class ChatEventItemData(_message.Message):
    __slots__ = ("chat_event",)
    CHAT_EVENT_FIELD_NUMBER: _ClassVar[int]
    chat_event: ChatEvent
    def __init__(self, chat_event: _Optional[_Union[ChatEvent, _Mapping]] = ...) -> None: ...
