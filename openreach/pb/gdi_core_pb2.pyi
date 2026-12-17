import gdi_data_types_pb2 as _gdi_data_types_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LocationDataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SIGNIFICANT_LOCATION: _ClassVar[LocationDataType]
    GENERAL_LOCATION: _ClassVar[LocationDataType]
    REALTIME_TRACKING: _ClassVar[LocationDataType]
    INREACH_TRACKING: _ClassVar[LocationDataType]
    TRACKING_EVENT: _ClassVar[LocationDataType]
SIGNIFICANT_LOCATION: LocationDataType
GENERAL_LOCATION: LocationDataType
REALTIME_TRACKING: LocationDataType
INREACH_TRACKING: LocationDataType
TRACKING_EVENT: LocationDataType

class Location(_message.Message):
    __slots__ = ("position", "altitude", "timestamp", "horizontal_accuracy", "vertical_accuracy", "datatype", "session_uuid", "gps_fix", "course", "speed")
    Extensions: _python_message._ExtensionDict
    POSITION_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    HORIZONTAL_ACCURACY_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_ACCURACY_FIELD_NUMBER: _ClassVar[int]
    DATATYPE_FIELD_NUMBER: _ClassVar[int]
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    GPS_FIX_FIELD_NUMBER: _ClassVar[int]
    COURSE_FIELD_NUMBER: _ClassVar[int]
    SPEED_FIELD_NUMBER: _ClassVar[int]
    position: _gdi_data_types_pb2.ScPoint
    altitude: float
    timestamp: int
    horizontal_accuracy: float
    vertical_accuracy: float
    datatype: LocationDataType
    session_uuid: _gdi_data_types_pb2.UUID
    gps_fix: _gdi_data_types_pb2.GpsFix
    course: float
    speed: float
    def __init__(self, position: _Optional[_Union[_gdi_data_types_pb2.ScPoint, _Mapping]] = ..., altitude: _Optional[float] = ..., timestamp: _Optional[int] = ..., horizontal_accuracy: _Optional[float] = ..., vertical_accuracy: _Optional[float] = ..., datatype: _Optional[_Union[LocationDataType, str]] = ..., session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., gps_fix: _Optional[_Union[_gdi_data_types_pb2.GpsFix, str]] = ..., course: _Optional[float] = ..., speed: _Optional[float] = ...) -> None: ...

class SyncRequest(_message.Message):
    __slots__ = ("use_this_connection",)
    USE_THIS_CONNECTION_FIELD_NUMBER: _ClassVar[int]
    use_this_connection: bool
    def __init__(self, use_this_connection: _Optional[bool] = ...) -> None: ...

class SyncResponse(_message.Message):
    __slots__ = ("status",)
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNKNOWN: _ClassVar[SyncResponse.Status]
        OK: _ClassVar[SyncResponse.Status]
        BUSY_WITH_ANOTHER_APP: _ClassVar[SyncResponse.Status]
    UNKNOWN: SyncResponse.Status
    OK: SyncResponse.Status
    BUSY_WITH_ANOTHER_APP: SyncResponse.Status
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: SyncResponse.Status
    def __init__(self, status: _Optional[_Union[SyncResponse.Status, str]] = ...) -> None: ...

class GetLocationRequest(_message.Message):
    __slots__ = ("request_type",)
    class RequestType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        STANDARD: _ClassVar[GetLocationRequest.RequestType]
        EMERGENCY: _ClassVar[GetLocationRequest.RequestType]
    STANDARD: GetLocationRequest.RequestType
    EMERGENCY: GetLocationRequest.RequestType
    REQUEST_TYPE_FIELD_NUMBER: _ClassVar[int]
    request_type: GetLocationRequest.RequestType
    def __init__(self, request_type: _Optional[_Union[GetLocationRequest.RequestType, str]] = ...) -> None: ...

class GetLocationResponse(_message.Message):
    __slots__ = ("status", "location_data")
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        OK: _ClassVar[GetLocationResponse.Status]
        NO_VALID_LOCATION: _ClassVar[GetLocationResponse.Status]
        LOCATION_SERVICES_UNAVAILABLE: _ClassVar[GetLocationResponse.Status]
        LOCATION_SERVICES_DISABLED: _ClassVar[GetLocationResponse.Status]
        TRY_AGAIN_LATER: _ClassVar[GetLocationResponse.Status]
    OK: GetLocationResponse.Status
    NO_VALID_LOCATION: GetLocationResponse.Status
    LOCATION_SERVICES_UNAVAILABLE: GetLocationResponse.Status
    LOCATION_SERVICES_DISABLED: GetLocationResponse.Status
    TRY_AGAIN_LATER: GetLocationResponse.Status
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LOCATION_DATA_FIELD_NUMBER: _ClassVar[int]
    status: GetLocationResponse.Status
    location_data: Location
    def __init__(self, status: _Optional[_Union[GetLocationResponse.Status, str]] = ..., location_data: _Optional[_Union[Location, _Mapping]] = ...) -> None: ...

class FeatureCapabilitiesRequest(_message.Message):
    __slots__ = ("garmin_guid", "client_version", "display_name", "power_off_support")
    Extensions: _python_message._ExtensionDict
    GARMIN_GUID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    POWER_OFF_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    garmin_guid: bytes
    client_version: int
    display_name: str
    power_off_support: bool
    def __init__(self, garmin_guid: _Optional[bytes] = ..., client_version: _Optional[int] = ..., display_name: _Optional[str] = ..., power_off_support: _Optional[bool] = ...) -> None: ...

class FeatureCapabilitiesResponse(_message.Message):
    __slots__ = ("guid_status", "version", "power_off_support")
    Extensions: _python_message._ExtensionDict
    class GuidStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        UNSET: _ClassVar[FeatureCapabilitiesResponse.GuidStatus]
        MATCH: _ClassVar[FeatureCapabilitiesResponse.GuidStatus]
        NO_MATCH: _ClassVar[FeatureCapabilitiesResponse.GuidStatus]
    UNSET: FeatureCapabilitiesResponse.GuidStatus
    MATCH: FeatureCapabilitiesResponse.GuidStatus
    NO_MATCH: FeatureCapabilitiesResponse.GuidStatus
    GUID_STATUS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    POWER_OFF_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    guid_status: FeatureCapabilitiesResponse.GuidStatus
    version: int
    power_off_support: bool
    def __init__(self, guid_status: _Optional[_Union[FeatureCapabilitiesResponse.GuidStatus, str]] = ..., version: _Optional[int] = ..., power_off_support: _Optional[bool] = ...) -> None: ...

class InReachSyncCapabilities(_message.Message):
    __slots__ = ("inreach_contact_sync_support", "inreach_message_sync_support", "inreach_call_sync_support", "inreach_chat_event_sync_support")
    INREACH_CONTACT_SYNC_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    INREACH_MESSAGE_SYNC_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    INREACH_CALL_SYNC_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    INREACH_CHAT_EVENT_SYNC_SUPPORT_FIELD_NUMBER: _ClassVar[int]
    inreach_contact_sync_support: bool
    inreach_message_sync_support: bool
    inreach_call_sync_support: bool
    inreach_chat_event_sync_support: bool
    def __init__(self, inreach_contact_sync_support: _Optional[bool] = ..., inreach_message_sync_support: _Optional[bool] = ..., inreach_call_sync_support: _Optional[bool] = ..., inreach_chat_event_sync_support: _Optional[bool] = ...) -> None: ...

class ConnectionReadyNotification(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TimeSyncRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TimeSyncResponse(_message.Message):
    __slots__ = ("current_time",)
    CURRENT_TIME_FIELD_NUMBER: _ClassVar[int]
    current_time: int
    def __init__(self, current_time: _Optional[int] = ...) -> None: ...

class CoreService(_message.Message):
    __slots__ = ("sync_request", "sync_response", "get_location_request", "get_location_response", "feature_capabilities_request", "feature_capabilities_response", "connection_ready_notification", "time_sync_request", "time_sync_response")
    SYNC_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SYNC_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    GET_LOCATION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GET_LOCATION_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    FEATURE_CAPABILITIES_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FEATURE_CAPABILITIES_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_READY_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    TIME_SYNC_REQUEST_FIELD_NUMBER: _ClassVar[int]
    TIME_SYNC_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    sync_request: SyncRequest
    sync_response: SyncResponse
    get_location_request: GetLocationRequest
    get_location_response: GetLocationResponse
    feature_capabilities_request: FeatureCapabilitiesRequest
    feature_capabilities_response: FeatureCapabilitiesResponse
    connection_ready_notification: ConnectionReadyNotification
    time_sync_request: TimeSyncRequest
    time_sync_response: TimeSyncResponse
    def __init__(self, sync_request: _Optional[_Union[SyncRequest, _Mapping]] = ..., sync_response: _Optional[_Union[SyncResponse, _Mapping]] = ..., get_location_request: _Optional[_Union[GetLocationRequest, _Mapping]] = ..., get_location_response: _Optional[_Union[GetLocationResponse, _Mapping]] = ..., feature_capabilities_request: _Optional[_Union[FeatureCapabilitiesRequest, _Mapping]] = ..., feature_capabilities_response: _Optional[_Union[FeatureCapabilitiesResponse, _Mapping]] = ..., connection_ready_notification: _Optional[_Union[ConnectionReadyNotification, _Mapping]] = ..., time_sync_request: _Optional[_Union[TimeSyncRequest, _Mapping]] = ..., time_sync_response: _Optional[_Union[TimeSyncResponse, _Mapping]] = ...) -> None: ...
