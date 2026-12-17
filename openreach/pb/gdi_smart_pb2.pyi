import gdi_connectiq_http_pb2 as _gdi_connectiq_http_pb2
import gdi_data_transfer_pb2 as _gdi_data_transfer_pb2
import gdi_device_status_pb2 as _gdi_device_status_pb2
import gdi_core_pb2 as _gdi_core_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
import gdi_inreach_messaging_pb2 as _gdi_inreach_messaging_pb2
import gdi_inreach_tracking_pb2 as _gdi_inreach_tracking_pb2
import gdi_inreach_contacts_pb2 as _gdi_inreach_contacts_pb2
import gdi_inreach_weather_pb2 as _gdi_inreach_weather_pb2
import gdi_realtime_settings_pb2 as _gdi_realtime_settings_pb2
import gdi_file_access_pb2 as _gdi_file_access_pb2
import gdi_inreach_aux_pb2 as _gdi_inreach_aux_pb2
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Smart(_message.Message):
    __slots__ = ("connectiq_http_service", "data_transfer_service", "device_status_service", "core_service", "inreach_tracking_service", "inreach_messaging_service", "generic_item_transfer_service", "inreach_contact_sync_service", "inreach_weather_service", "realtime_settings_service", "file_access_service", "inreach_configuration_service", "messenger_on_device_service", "inreach_calls_service", "connected_devices_reporting_service", "inreach_chat_event_sync_service")
    Extensions: _python_message._ExtensionDict
    CONNECTIQ_HTTP_SERVICE_FIELD_NUMBER: _ClassVar[int]
    DATA_TRANSFER_SERVICE_FIELD_NUMBER: _ClassVar[int]
    DEVICE_STATUS_SERVICE_FIELD_NUMBER: _ClassVar[int]
    CORE_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_TRACKING_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_MESSAGING_SERVICE_FIELD_NUMBER: _ClassVar[int]
    GENERIC_ITEM_TRANSFER_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_CONTACT_SYNC_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_WEATHER_SERVICE_FIELD_NUMBER: _ClassVar[int]
    REALTIME_SETTINGS_SERVICE_FIELD_NUMBER: _ClassVar[int]
    FILE_ACCESS_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_CONFIGURATION_SERVICE_FIELD_NUMBER: _ClassVar[int]
    MESSENGER_ON_DEVICE_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_CALLS_SERVICE_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_DEVICES_REPORTING_SERVICE_FIELD_NUMBER: _ClassVar[int]
    INREACH_CHAT_EVENT_SYNC_SERVICE_FIELD_NUMBER: _ClassVar[int]
    connectiq_http_service: _gdi_connectiq_http_pb2.ConnectIQHTTPService
    data_transfer_service: _gdi_data_transfer_pb2.DataTransferService
    device_status_service: _gdi_device_status_pb2.DeviceStatusService
    core_service: _gdi_core_pb2.CoreService
    inreach_tracking_service: _gdi_inreach_tracking_pb2.InReachTrackingService
    inreach_messaging_service: _gdi_inreach_messaging_pb2.InReachMessagingService
    generic_item_transfer_service: _gdi_generic_item_transfer_pb2.GenericItemTransferService
    inreach_contact_sync_service: _gdi_inreach_contacts_pb2.InReachContactSyncService
    inreach_weather_service: _gdi_inreach_weather_pb2.InReachWeatherService
    realtime_settings_service: _gdi_realtime_settings_pb2.RealtimeSettingsService
    file_access_service: _gdi_file_access_pb2.FileAccessService
    inreach_configuration_service: _gdi_inreach_aux_pb2.InReachConfigurationService
    messenger_on_device_service: _gdi_inreach_aux_pb2.MessengerOnDeviceService
    inreach_calls_service: _gdi_inreach_aux_pb2.InReachCallsService
    connected_devices_reporting_service: _gdi_inreach_aux_pb2.ConnectedDevicesReportingService
    inreach_chat_event_sync_service: _gdi_inreach_aux_pb2.InReachChatEventSyncService
    def __init__(self, connectiq_http_service: _Optional[_Union[_gdi_connectiq_http_pb2.ConnectIQHTTPService, _Mapping]] = ..., data_transfer_service: _Optional[_Union[_gdi_data_transfer_pb2.DataTransferService, _Mapping]] = ..., device_status_service: _Optional[_Union[_gdi_device_status_pb2.DeviceStatusService, _Mapping]] = ..., core_service: _Optional[_Union[_gdi_core_pb2.CoreService, _Mapping]] = ..., inreach_tracking_service: _Optional[_Union[_gdi_inreach_tracking_pb2.InReachTrackingService, _Mapping]] = ..., inreach_messaging_service: _Optional[_Union[_gdi_inreach_messaging_pb2.InReachMessagingService, _Mapping]] = ..., generic_item_transfer_service: _Optional[_Union[_gdi_generic_item_transfer_pb2.GenericItemTransferService, _Mapping]] = ..., inreach_contact_sync_service: _Optional[_Union[_gdi_inreach_contacts_pb2.InReachContactSyncService, _Mapping]] = ..., inreach_weather_service: _Optional[_Union[_gdi_inreach_weather_pb2.InReachWeatherService, _Mapping]] = ..., realtime_settings_service: _Optional[_Union[_gdi_realtime_settings_pb2.RealtimeSettingsService, _Mapping]] = ..., file_access_service: _Optional[_Union[_gdi_file_access_pb2.FileAccessService, _Mapping]] = ..., inreach_configuration_service: _Optional[_Union[_gdi_inreach_aux_pb2.InReachConfigurationService, _Mapping]] = ..., messenger_on_device_service: _Optional[_Union[_gdi_inreach_aux_pb2.MessengerOnDeviceService, _Mapping]] = ..., inreach_calls_service: _Optional[_Union[_gdi_inreach_aux_pb2.InReachCallsService, _Mapping]] = ..., connected_devices_reporting_service: _Optional[_Union[_gdi_inreach_aux_pb2.ConnectedDevicesReportingService, _Mapping]] = ..., inreach_chat_event_sync_service: _Optional[_Union[_gdi_inreach_aux_pb2.InReachChatEventSyncService, _Mapping]] = ...) -> None: ...
