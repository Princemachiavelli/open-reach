from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BatteryStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BATTERY_UNKNOWN: _ClassVar[BatteryStatus]
    BATTERY_NORMAL: _ClassVar[BatteryStatus]
    BATTERY_LOW: _ClassVar[BatteryStatus]
    BATTERY_CRITICAL: _ClassVar[BatteryStatus]
    BATTERY_CHARGING: _ClassVar[BatteryStatus]
    BATTERY_FULLY_CHARGED: _ClassVar[BatteryStatus]
    BATTERY_ERROR: _ClassVar[BatteryStatus]
    BATTERY_LOW_PULSE_OX: _ClassVar[BatteryStatus]

class ActivityStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTIVITY_OFF: _ClassVar[ActivityStatus]
    ACTIVITY_STOPPED: _ClassVar[ActivityStatus]
    ACTIVITY_PAUSED: _ClassVar[ActivityStatus]
    ACTIVITY_ON: _ClassVar[ActivityStatus]

class InitialSetupStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IN_INITIAL_SETUP: _ClassVar[InitialSetupStatus]
    SETUP_COMPLETE: _ClassVar[InitialSetupStatus]
    IN_SETUP_APPLYING_BACKUP: _ClassVar[InitialSetupStatus]
BATTERY_UNKNOWN: BatteryStatus
BATTERY_NORMAL: BatteryStatus
BATTERY_LOW: BatteryStatus
BATTERY_CRITICAL: BatteryStatus
BATTERY_CHARGING: BatteryStatus
BATTERY_FULLY_CHARGED: BatteryStatus
BATTERY_ERROR: BatteryStatus
BATTERY_LOW_PULSE_OX: BatteryStatus
ACTIVITY_OFF: ActivityStatus
ACTIVITY_STOPPED: ActivityStatus
ACTIVITY_PAUSED: ActivityStatus
ACTIVITY_ON: ActivityStatus
IN_INITIAL_SETUP: InitialSetupStatus
SETUP_COMPLETE: InitialSetupStatus
IN_SETUP_APPLYING_BACKUP: InitialSetupStatus

class RemoteDeviceBatteryStatusChangedNotification(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: BatteryStatus
    def __init__(self, status: _Optional[_Union[BatteryStatus, str]] = ...) -> None: ...

class RemoteDeviceBatteryStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RemoteDeviceBatteryStatusResponse(_message.Message):
    __slots__ = ("status", "current_battery_level", "battery_status", "estimated_hours_remaining")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CURRENT_BATTERY_LEVEL_FIELD_NUMBER: _ClassVar[int]
    BATTERY_STATUS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_HOURS_REMAINING_FIELD_NUMBER: _ClassVar[int]
    status: int
    current_battery_level: int
    battery_status: BatteryStatus
    estimated_hours_remaining: int
    def __init__(self, status: _Optional[int] = ..., current_battery_level: _Optional[int] = ..., battery_status: _Optional[_Union[BatteryStatus, str]] = ..., estimated_hours_remaining: _Optional[int] = ...) -> None: ...

class ActivityStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ActivityStatusResponse(_message.Message):
    __slots__ = ("activity_status",)
    ACTIVITY_STATUS_FIELD_NUMBER: _ClassVar[int]
    activity_status: ActivityStatus
    def __init__(self, activity_status: _Optional[_Union[ActivityStatus, str]] = ...) -> None: ...

class InitialSetupStatusRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InitialSetupStatusResponse(_message.Message):
    __slots__ = ("initial_setup_status",)
    INITIAL_SETUP_STATUS_FIELD_NUMBER: _ClassVar[int]
    initial_setup_status: InitialSetupStatus
    def __init__(self, initial_setup_status: _Optional[_Union[InitialSetupStatus, str]] = ...) -> None: ...

class DeviceStatusService(_message.Message):
    __slots__ = ("remote_device_battery_status_changed_notification", "remote_device_battery_status_request", "remote_device_battery_status_response", "activity_status_request", "activity_status_response", "initial_setup_status_request", "initial_setup_status_response")
    Extensions: _python_message._ExtensionDict
    REMOTE_DEVICE_BATTERY_STATUS_CHANGED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    REMOTE_DEVICE_BATTERY_STATUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REMOTE_DEVICE_BATTERY_STATUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    ACTIVITY_STATUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTIVITY_STATUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    INITIAL_SETUP_STATUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    INITIAL_SETUP_STATUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    remote_device_battery_status_changed_notification: RemoteDeviceBatteryStatusChangedNotification
    remote_device_battery_status_request: RemoteDeviceBatteryStatusRequest
    remote_device_battery_status_response: RemoteDeviceBatteryStatusResponse
    activity_status_request: ActivityStatusRequest
    activity_status_response: ActivityStatusResponse
    initial_setup_status_request: InitialSetupStatusRequest
    initial_setup_status_response: InitialSetupStatusResponse
    def __init__(self, remote_device_battery_status_changed_notification: _Optional[_Union[RemoteDeviceBatteryStatusChangedNotification, _Mapping]] = ..., remote_device_battery_status_request: _Optional[_Union[RemoteDeviceBatteryStatusRequest, _Mapping]] = ..., remote_device_battery_status_response: _Optional[_Union[RemoteDeviceBatteryStatusResponse, _Mapping]] = ..., activity_status_request: _Optional[_Union[ActivityStatusRequest, _Mapping]] = ..., activity_status_response: _Optional[_Union[ActivityStatusResponse, _Mapping]] = ..., initial_setup_status_request: _Optional[_Union[InitialSetupStatusRequest, _Mapping]] = ..., initial_setup_status_response: _Optional[_Union[InitialSetupStatusResponse, _Mapping]] = ...) -> None: ...
