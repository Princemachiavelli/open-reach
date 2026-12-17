import gdi_data_types_pb2 as _gdi_data_types_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ForecastType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORECAST_TYPE_INVALID: _ClassVar[ForecastType]
    INREACH_BASIC: _ClassVar[ForecastType]
    INREACH_PREMIUM: _ClassVar[ForecastType]
    INREACH_MARINE: _ClassVar[ForecastType]
    WBL_LAND: _ClassVar[ForecastType]

class ForecastProvider(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORECAST_PROVIDER_UNKNOWN: _ClassVar[ForecastProvider]
    DARK_SKY: _ClassVar[ForecastProvider]
    OCENS: _ClassVar[ForecastProvider]
    METEOBLUE: _ClassVar[ForecastProvider]

class ForecastStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORECAST_STATUS_UNKNOWN: _ClassVar[ForecastStatus]
    REQUEST_ERROR: _ClassVar[ForecastStatus]
    WAITING_FOR_GPS: _ClassVar[ForecastStatus]
    QUEUED: _ClassVar[ForecastStatus]
    WAITING_FOR_REPLY: _ClassVar[ForecastStatus]
    RECEIVED: _ClassVar[ForecastStatus]
FORECAST_TYPE_INVALID: ForecastType
INREACH_BASIC: ForecastType
INREACH_PREMIUM: ForecastType
INREACH_MARINE: ForecastType
WBL_LAND: ForecastType
FORECAST_PROVIDER_UNKNOWN: ForecastProvider
DARK_SKY: ForecastProvider
OCENS: ForecastProvider
METEOBLUE: ForecastProvider
FORECAST_STATUS_UNKNOWN: ForecastStatus
REQUEST_ERROR: ForecastStatus
WAITING_FOR_GPS: ForecastStatus
QUEUED: ForecastStatus
WAITING_FOR_REPLY: ForecastStatus
RECEIVED: ForecastStatus
WEATHER_CONFIG_FIELD_NUMBER: _ClassVar[int]
weather_config: _descriptor.FieldDescriptor
WEATHER_DATA_FIELD_NUMBER: _ClassVar[int]
weather_data: _descriptor.FieldDescriptor

class WeatherCapabilities(_message.Message):
    __slots__ = ("max_protocol_version", "forecast_types", "forecast_providers", "max_location_count", "sync_forecast_types")
    MAX_PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    FORECAST_TYPES_FIELD_NUMBER: _ClassVar[int]
    FORECAST_PROVIDERS_FIELD_NUMBER: _ClassVar[int]
    MAX_LOCATION_COUNT_FIELD_NUMBER: _ClassVar[int]
    SYNC_FORECAST_TYPES_FIELD_NUMBER: _ClassVar[int]
    max_protocol_version: int
    forecast_types: _containers.RepeatedScalarFieldContainer[ForecastType]
    forecast_providers: _containers.RepeatedScalarFieldContainer[ForecastProvider]
    max_location_count: int
    sync_forecast_types: _containers.RepeatedScalarFieldContainer[ForecastType]
    def __init__(self, max_protocol_version: _Optional[int] = ..., forecast_types: _Optional[_Iterable[_Union[ForecastType, str]]] = ..., forecast_providers: _Optional[_Iterable[_Union[ForecastProvider, str]]] = ..., max_location_count: _Optional[int] = ..., sync_forecast_types: _Optional[_Iterable[_Union[ForecastType, str]]] = ...) -> None: ...

class WeatherLocation(_message.Message):
    __slots__ = ("uuid", "deleted", "modified_time", "point", "name")
    UUID_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    POINT_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    deleted: bool
    modified_time: int
    point: _gdi_data_types_pb2.ScPoint
    name: str
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., deleted: _Optional[bool] = ..., modified_time: _Optional[int] = ..., point: _Optional[_Union[_gdi_data_types_pb2.ScPoint, _Mapping]] = ..., name: _Optional[str] = ...) -> None: ...

class Forecast(_message.Message):
    __slots__ = ("uuid", "location_uuid", "point", "type", "provider", "status", "request_error", "read", "modified_time", "issued_time", "end_time", "zone_offset1_minutes", "zone_offset2_start_time", "zone_offset2_minutes", "created_time")
    UUID_FIELD_NUMBER: _ClassVar[int]
    LOCATION_UUID_FIELD_NUMBER: _ClassVar[int]
    POINT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ERROR_FIELD_NUMBER: _ClassVar[int]
    READ_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    ISSUED_TIME_FIELD_NUMBER: _ClassVar[int]
    END_TIME_FIELD_NUMBER: _ClassVar[int]
    ZONE_OFFSET1_MINUTES_FIELD_NUMBER: _ClassVar[int]
    ZONE_OFFSET2_START_TIME_FIELD_NUMBER: _ClassVar[int]
    ZONE_OFFSET2_MINUTES_FIELD_NUMBER: _ClassVar[int]
    CREATED_TIME_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    location_uuid: _gdi_data_types_pb2.UUID
    point: _gdi_data_types_pb2.ScPoint
    type: ForecastType
    provider: ForecastProvider
    status: ForecastStatus
    request_error: int
    read: bool
    modified_time: int
    issued_time: int
    end_time: int
    zone_offset1_minutes: int
    zone_offset2_start_time: int
    zone_offset2_minutes: int
    created_time: int
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., location_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., point: _Optional[_Union[_gdi_data_types_pb2.ScPoint, _Mapping]] = ..., type: _Optional[_Union[ForecastType, str]] = ..., provider: _Optional[_Union[ForecastProvider, str]] = ..., status: _Optional[_Union[ForecastStatus, str]] = ..., request_error: _Optional[int] = ..., read: _Optional[bool] = ..., modified_time: _Optional[int] = ..., issued_time: _Optional[int] = ..., end_time: _Optional[int] = ..., zone_offset1_minutes: _Optional[int] = ..., zone_offset2_start_time: _Optional[int] = ..., zone_offset2_minutes: _Optional[int] = ..., created_time: _Optional[int] = ...) -> None: ...

class CapabilitiesRequest(_message.Message):
    __slots__ = ("capabilities",)
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    capabilities: WeatherCapabilities
    def __init__(self, capabilities: _Optional[_Union[WeatherCapabilities, _Mapping]] = ...) -> None: ...

class CapabilitiesResponse(_message.Message):
    __slots__ = ("capabilities",)
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    capabilities: WeatherCapabilities
    def __init__(self, capabilities: _Optional[_Union[WeatherCapabilities, _Mapping]] = ...) -> None: ...

class RequestForecastRequest(_message.Message):
    __slots__ = ("location", "forecast_types")
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    FORECAST_TYPES_FIELD_NUMBER: _ClassVar[int]
    location: WeatherLocation
    forecast_types: _containers.RepeatedScalarFieldContainer[ForecastType]
    def __init__(self, location: _Optional[_Union[WeatherLocation, _Mapping]] = ..., forecast_types: _Optional[_Iterable[_Union[ForecastType, str]]] = ...) -> None: ...

class RequestForecastResponse(_message.Message):
    __slots__ = ("status", "forecasts")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FORECASTS_FIELD_NUMBER: _ClassVar[int]
    status: int
    forecasts: _containers.RepeatedCompositeFieldContainer[Forecast]
    def __init__(self, status: _Optional[int] = ..., forecasts: _Optional[_Iterable[_Union[Forecast, _Mapping]]] = ...) -> None: ...

class SubscribeRequest(_message.Message):
    __slots__ = ("want_location_modified", "want_forecast_status")
    WANT_LOCATION_MODIFIED_FIELD_NUMBER: _ClassVar[int]
    WANT_FORECAST_STATUS_FIELD_NUMBER: _ClassVar[int]
    want_location_modified: bool
    want_forecast_status: bool
    def __init__(self, want_location_modified: _Optional[bool] = ..., want_forecast_status: _Optional[bool] = ...) -> None: ...

class SubscribeResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class InReachWeatherService(_message.Message):
    __slots__ = ("capabilities_request", "capabilities_response", "request_forecast_request", "request_forecast_response", "subscribe_request", "subscribe_response")
    CAPABILITIES_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    REQUEST_FORECAST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REQUEST_FORECAST_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    capabilities_request: CapabilitiesRequest
    capabilities_response: CapabilitiesResponse
    request_forecast_request: RequestForecastRequest
    request_forecast_response: RequestForecastResponse
    subscribe_request: SubscribeRequest
    subscribe_response: SubscribeResponse
    def __init__(self, capabilities_request: _Optional[_Union[CapabilitiesRequest, _Mapping]] = ..., capabilities_response: _Optional[_Union[CapabilitiesResponse, _Mapping]] = ..., request_forecast_request: _Optional[_Union[RequestForecastRequest, _Mapping]] = ..., request_forecast_response: _Optional[_Union[RequestForecastResponse, _Mapping]] = ..., subscribe_request: _Optional[_Union[SubscribeRequest, _Mapping]] = ..., subscribe_response: _Optional[_Union[SubscribeResponse, _Mapping]] = ...) -> None: ...

class WeatherSyncRequestInfo(_message.Message):
    __slots__ = ("protocol_version", "app_uuid", "sync_type")
    PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    APP_UUID_FIELD_NUMBER: _ClassVar[int]
    SYNC_TYPE_FIELD_NUMBER: _ClassVar[int]
    protocol_version: int
    app_uuid: _gdi_data_types_pb2.UUID
    sync_type: int
    def __init__(self, protocol_version: _Optional[int] = ..., app_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., sync_type: _Optional[int] = ...) -> None: ...

class LocsAndForecastsQuery(_message.Message):
    __slots__ = ("modified_after",)
    MODIFIED_AFTER_FIELD_NUMBER: _ClassVar[int]
    modified_after: int
    def __init__(self, modified_after: _Optional[int] = ...) -> None: ...

class ForecastDetailQuery(_message.Message):
    __slots__ = ("forecast_uuid", "detail_time_begin", "detail_time_end")
    FORECAST_UUID_FIELD_NUMBER: _ClassVar[int]
    DETAIL_TIME_BEGIN_FIELD_NUMBER: _ClassVar[int]
    DETAIL_TIME_END_FIELD_NUMBER: _ClassVar[int]
    forecast_uuid: _gdi_data_types_pb2.UUID
    detail_time_begin: int
    detail_time_end: int
    def __init__(self, forecast_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., detail_time_begin: _Optional[int] = ..., detail_time_end: _Optional[int] = ...) -> None: ...

class WeatherDataTypeConfig(_message.Message):
    __slots__ = ("request_info", "locs_and_forecasts_query", "forecast_detail_query")
    REQUEST_INFO_FIELD_NUMBER: _ClassVar[int]
    LOCS_AND_FORECASTS_QUERY_FIELD_NUMBER: _ClassVar[int]
    FORECAST_DETAIL_QUERY_FIELD_NUMBER: _ClassVar[int]
    request_info: WeatherSyncRequestInfo
    locs_and_forecasts_query: LocsAndForecastsQuery
    forecast_detail_query: ForecastDetailQuery
    def __init__(self, request_info: _Optional[_Union[WeatherSyncRequestInfo, _Mapping]] = ..., locs_and_forecasts_query: _Optional[_Union[LocsAndForecastsQuery, _Mapping]] = ..., forecast_detail_query: _Optional[_Union[ForecastDetailQuery, _Mapping]] = ...) -> None: ...

class WeatherItemData(_message.Message):
    __slots__ = ("location", "forecast")
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    FORECAST_FIELD_NUMBER: _ClassVar[int]
    location: WeatherLocation
    forecast: Forecast
    def __init__(self, location: _Optional[_Union[WeatherLocation, _Mapping]] = ..., forecast: _Optional[_Union[Forecast, _Mapping]] = ...) -> None: ...
