import gdi_data_types_pb2 as _gdi_data_types_pb2
import gdi_core_pb2 as _gdi_core_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TrackingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_STATE_OFF: _ClassVar[TrackingState]
    TRACKING_STATE_NORMAL: _ClassVar[TrackingState]
    TRACKING_STATE_EMERGENCY: _ClassVar[TrackingState]

class TrackingSetting(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MOVING_INTERVAL: _ClassVar[TrackingSetting]
    RESTING_INTERVAL: _ClassVar[TrackingSetting]
    RESTING_DISTANCE: _ClassVar[TrackingSetting]

class TrackingSpecialValue(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MOVING_INTERVAL_OFF: _ClassVar[TrackingSpecialValue]
    RESTING_INTERVAL_SAME_AS_MOVING: _ClassVar[TrackingSpecialValue]
    RESTING_DISTANCE_OFF: _ClassVar[TrackingSpecialValue]

class TrackingPointType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_POINT_TYPE_UNKNOWN: _ClassVar[TrackingPointType]
    TRACKING_POINT_START: _ClassVar[TrackingPointType]
    TRACKING_POINT_NORMAL: _ClassVar[TrackingPointType]
    TRACKING_POINT_STOP: _ClassVar[TrackingPointType]

class TrackingPointStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TRACKING_POINT_STATUS_UNKNOWN: _ClassVar[TrackingPointStatus]
    TRACKING_POINT_FAILED: _ClassVar[TrackingPointStatus]
    TRACKING_POINT_PENDING: _ClassVar[TrackingPointStatus]
    TRACKING_POINT_COMPLETE: _ClassVar[TrackingPointStatus]
TRACKING_STATE_OFF: TrackingState
TRACKING_STATE_NORMAL: TrackingState
TRACKING_STATE_EMERGENCY: TrackingState
MOVING_INTERVAL: TrackingSetting
RESTING_INTERVAL: TrackingSetting
RESTING_DISTANCE: TrackingSetting
MOVING_INTERVAL_OFF: TrackingSpecialValue
RESTING_INTERVAL_SAME_AS_MOVING: TrackingSpecialValue
RESTING_DISTANCE_OFF: TrackingSpecialValue
TRACKING_POINT_TYPE_UNKNOWN: TrackingPointType
TRACKING_POINT_START: TrackingPointType
TRACKING_POINT_NORMAL: TrackingPointType
TRACKING_POINT_STOP: TrackingPointType
TRACKING_POINT_STATUS_UNKNOWN: TrackingPointStatus
TRACKING_POINT_FAILED: TrackingPointStatus
TRACKING_POINT_PENDING: TrackingPointStatus
TRACKING_POINT_COMPLETE: TrackingPointStatus
TRACKING_CONFIG_FIELD_NUMBER: _ClassVar[int]
tracking_config: _descriptor.FieldDescriptor
TRACKING_REF_FIELD_NUMBER: _ClassVar[int]
tracking_ref: _descriptor.FieldDescriptor
TRACKING_DATA_FIELD_NUMBER: _ClassVar[int]
tracking_data: _descriptor.FieldDescriptor
TRACKING_METADATA_FIELD_NUMBER: _ClassVar[int]
tracking_metadata: _descriptor.FieldDescriptor

class UintListValue(_message.Message):
    __slots__ = ("setting", "value", "special")
    SETTING_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_FIELD_NUMBER: _ClassVar[int]
    setting: TrackingSetting
    value: int
    special: TrackingSpecialValue
    def __init__(self, setting: _Optional[_Union[TrackingSetting, str]] = ..., value: _Optional[int] = ..., special: _Optional[_Union[TrackingSpecialValue, str]] = ...) -> None: ...

class TrackingSettings(_message.Message):
    __slots__ = ("settings_version", "uint_list_values")
    SETTINGS_VERSION_FIELD_NUMBER: _ClassVar[int]
    UINT_LIST_VALUES_FIELD_NUMBER: _ClassVar[int]
    settings_version: int
    uint_list_values: _containers.RepeatedCompositeFieldContainer[UintListValue]
    def __init__(self, settings_version: _Optional[int] = ..., uint_list_values: _Optional[_Iterable[_Union[UintListValue, _Mapping]]] = ...) -> None: ...

class TrackingSessionInfo(_message.Message):
    __slots__ = ("uuid", "start_time", "last_sent_timestamp", "send_pending", "total_distance_m")
    UUID_FIELD_NUMBER: _ClassVar[int]
    START_TIME_FIELD_NUMBER: _ClassVar[int]
    LAST_SENT_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    SEND_PENDING_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DISTANCE_M_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    start_time: int
    last_sent_timestamp: int
    send_pending: bool
    total_distance_m: float
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., start_time: _Optional[int] = ..., last_sent_timestamp: _Optional[int] = ..., send_pending: _Optional[bool] = ..., total_distance_m: _Optional[float] = ...) -> None: ...

class TrackingStateRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TrackingStateResponse(_message.Message):
    __slots__ = ("status", "tracking", "settings", "session_uuid", "session_info")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    SESSION_INFO_FIELD_NUMBER: _ClassVar[int]
    status: int
    tracking: TrackingState
    settings: TrackingSettings
    session_uuid: _gdi_data_types_pb2.UUID
    session_info: TrackingSessionInfo
    def __init__(self, status: _Optional[int] = ..., tracking: _Optional[_Union[TrackingState, str]] = ..., settings: _Optional[_Union[TrackingSettings, _Mapping]] = ..., session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., session_info: _Optional[_Union[TrackingSessionInfo, _Mapping]] = ...) -> None: ...

class StartTrackingRequest(_message.Message):
    __slots__ = ("publisher_type",)
    PUBLISHER_TYPE_FIELD_NUMBER: _ClassVar[int]
    publisher_type: str
    def __init__(self, publisher_type: _Optional[str] = ...) -> None: ...

class StartTrackingResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class StopTrackingRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopTrackingResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class TrackingSubscribeRequest(_message.Message):
    __slots__ = ("want_status", "want_legal_values_changed", "want_session", "want_point")
    WANT_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_LEGAL_VALUES_CHANGED_FIELD_NUMBER: _ClassVar[int]
    WANT_SESSION_FIELD_NUMBER: _ClassVar[int]
    WANT_POINT_FIELD_NUMBER: _ClassVar[int]
    want_status: bool
    want_legal_values_changed: bool
    want_session: bool
    want_point: bool
    def __init__(self, want_status: _Optional[bool] = ..., want_legal_values_changed: _Optional[bool] = ..., want_session: _Optional[bool] = ..., want_point: _Optional[bool] = ...) -> None: ...

class TrackingSubscribeResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class TrackingStatusNotification(_message.Message):
    __slots__ = ("tracking", "settings", "session_uuid")
    TRACKING_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    tracking: TrackingState
    settings: TrackingSettings
    session_uuid: _gdi_data_types_pb2.UUID
    def __init__(self, tracking: _Optional[_Union[TrackingState, str]] = ..., settings: _Optional[_Union[TrackingSettings, _Mapping]] = ..., session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class TrackingSessionNotification(_message.Message):
    __slots__ = ("session_info",)
    SESSION_INFO_FIELD_NUMBER: _ClassVar[int]
    session_info: TrackingSessionInfo
    def __init__(self, session_info: _Optional[_Union[TrackingSessionInfo, _Mapping]] = ...) -> None: ...

class TrackingPointNotification(_message.Message):
    __slots__ = ("points",)
    POINTS_FIELD_NUMBER: _ClassVar[int]
    points: _containers.RepeatedCompositeFieldContainer[_gdi_core_pb2.Location]
    def __init__(self, points: _Optional[_Iterable[_Union[_gdi_core_pb2.Location, _Mapping]]] = ...) -> None: ...

class InReachTrackingService(_message.Message):
    __slots__ = ("tracking_state_request", "tracking_state_response", "start_tracking_request", "start_tracking_response", "stop_tracking_request", "stop_tracking_response", "tracking_subscribe_request", "tracking_subscribe_response", "tracking_status_notification", "tracking_session_notification", "tracking_point_notification")
    TRACKING_STATE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    TRACKING_STATE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    START_TRACKING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    START_TRACKING_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    STOP_TRACKING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    STOP_TRACKING_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    TRACKING_SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_STATUS_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    TRACKING_SESSION_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    TRACKING_POINT_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    tracking_state_request: TrackingStateRequest
    tracking_state_response: TrackingStateResponse
    start_tracking_request: StartTrackingRequest
    start_tracking_response: StartTrackingResponse
    stop_tracking_request: StopTrackingRequest
    stop_tracking_response: StopTrackingResponse
    tracking_subscribe_request: TrackingSubscribeRequest
    tracking_subscribe_response: TrackingSubscribeResponse
    tracking_status_notification: TrackingStatusNotification
    tracking_session_notification: TrackingSessionNotification
    tracking_point_notification: TrackingPointNotification
    def __init__(self, tracking_state_request: _Optional[_Union[TrackingStateRequest, _Mapping]] = ..., tracking_state_response: _Optional[_Union[TrackingStateResponse, _Mapping]] = ..., start_tracking_request: _Optional[_Union[StartTrackingRequest, _Mapping]] = ..., start_tracking_response: _Optional[_Union[StartTrackingResponse, _Mapping]] = ..., stop_tracking_request: _Optional[_Union[StopTrackingRequest, _Mapping]] = ..., stop_tracking_response: _Optional[_Union[StopTrackingResponse, _Mapping]] = ..., tracking_subscribe_request: _Optional[_Union[TrackingSubscribeRequest, _Mapping]] = ..., tracking_subscribe_response: _Optional[_Union[TrackingSubscribeResponse, _Mapping]] = ..., tracking_status_notification: _Optional[_Union[TrackingStatusNotification, _Mapping]] = ..., tracking_session_notification: _Optional[_Union[TrackingSessionNotification, _Mapping]] = ..., tracking_point_notification: _Optional[_Union[TrackingPointNotification, _Mapping]] = ...) -> None: ...

class PointDateRange(_message.Message):
    __slots__ = ("date_begin", "date_end", "point_limit", "session_uuid")
    DATE_BEGIN_FIELD_NUMBER: _ClassVar[int]
    DATE_END_FIELD_NUMBER: _ClassVar[int]
    POINT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    date_begin: int
    date_end: int
    point_limit: int
    session_uuid: _gdi_data_types_pb2.UUID
    def __init__(self, date_begin: _Optional[int] = ..., date_end: _Optional[int] = ..., point_limit: _Optional[int] = ..., session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class TrackingDataTypeConfig(_message.Message):
    __slots__ = ("point_date_range",)
    POINT_DATE_RANGE_FIELD_NUMBER: _ClassVar[int]
    point_date_range: PointDateRange
    def __init__(self, point_date_range: _Optional[_Union[PointDateRange, _Mapping]] = ...) -> None: ...

class TrackingItemData(_message.Message):
    __slots__ = ("tracking_point",)
    TRACKING_POINT_FIELD_NUMBER: _ClassVar[int]
    tracking_point: _gdi_core_pb2.Location
    def __init__(self, tracking_point: _Optional[_Union[_gdi_core_pb2.Location, _Mapping]] = ...) -> None: ...

class TrackingLocationMetadata(_message.Message):
    __slots__ = ("state", "type", "status")
    STATE_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    state: TrackingState
    type: TrackingPointType
    status: TrackingPointStatus
    def __init__(self, state: _Optional[_Union[TrackingState, str]] = ..., type: _Optional[_Union[TrackingPointType, str]] = ..., status: _Optional[_Union[TrackingPointStatus, str]] = ...) -> None: ...
