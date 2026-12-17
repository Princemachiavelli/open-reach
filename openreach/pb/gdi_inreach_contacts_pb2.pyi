import gdi_data_types_pb2 as _gdi_data_types_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ContactSyncType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYNC_FULL: _ClassVar[ContactSyncType]
    SYNC_INCREMENTAL: _ClassVar[ContactSyncType]

class ContactSyncDataType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DATA_CONTACT: _ClassVar[ContactSyncDataType]
    DATA_PRESET_MESSAGE: _ClassVar[ContactSyncDataType]
    DATA_QUICK_TEXT: _ClassVar[ContactSyncDataType]
    DATA_MESSENGER_ACCOUNT: _ClassVar[ContactSyncDataType]
    DATA_TRUSTED_CONTACT: _ClassVar[ContactSyncDataType]
    DATA_TRUSTING_CONTACT: _ClassVar[ContactSyncDataType]
    DATA_CONTACT_LOCATION: _ClassVar[ContactSyncDataType]

class ContactSyncStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SYNC_STATUS_OK: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_UP_TO_DATE: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_GENERIC_ERROR: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_BUSY: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_UNSUPPORTED_PROTOCOL_VERSION: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_UNSUPPORTED_DATA_TYPE: _ClassVar[ContactSyncStatus]
    SYNC_STATUS_MISSING_INFO: _ClassVar[ContactSyncStatus]
SYNC_FULL: ContactSyncType
SYNC_INCREMENTAL: ContactSyncType
DATA_CONTACT: ContactSyncDataType
DATA_PRESET_MESSAGE: ContactSyncDataType
DATA_QUICK_TEXT: ContactSyncDataType
DATA_MESSENGER_ACCOUNT: ContactSyncDataType
DATA_TRUSTED_CONTACT: ContactSyncDataType
DATA_TRUSTING_CONTACT: ContactSyncDataType
DATA_CONTACT_LOCATION: ContactSyncDataType
SYNC_STATUS_OK: ContactSyncStatus
SYNC_STATUS_UP_TO_DATE: ContactSyncStatus
SYNC_STATUS_GENERIC_ERROR: ContactSyncStatus
SYNC_STATUS_BUSY: ContactSyncStatus
SYNC_STATUS_UNSUPPORTED_PROTOCOL_VERSION: ContactSyncStatus
SYNC_STATUS_UNSUPPORTED_DATA_TYPE: ContactSyncStatus
SYNC_STATUS_MISSING_INFO: ContactSyncStatus
CONTACT_SYNC_CONFIG_FIELD_NUMBER: _ClassVar[int]
contact_sync_config: _descriptor.FieldDescriptor
CONTACT_SYNC_REF_FIELD_NUMBER: _ClassVar[int]
contact_sync_ref: _descriptor.FieldDescriptor
CONTACT_SYNC_DATA_FIELD_NUMBER: _ClassVar[int]
contact_sync_data: _descriptor.FieldDescriptor

class SyncRequestInfo(_message.Message):
    __slots__ = ("protocol_version", "app_uuid", "sync_type", "data_type")
    PROTOCOL_VERSION_FIELD_NUMBER: _ClassVar[int]
    APP_UUID_FIELD_NUMBER: _ClassVar[int]
    SYNC_TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    protocol_version: int
    app_uuid: _gdi_data_types_pb2.UUID
    sync_type: ContactSyncType
    data_type: ContactSyncDataType
    def __init__(self, protocol_version: _Optional[int] = ..., app_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., sync_type: _Optional[_Union[ContactSyncType, str]] = ..., data_type: _Optional[_Union[ContactSyncDataType, str]] = ...) -> None: ...

class SyncRequest(_message.Message):
    __slots__ = ("request_info", "ending_transaction_id", "timestamp")
    REQUEST_INFO_FIELD_NUMBER: _ClassVar[int]
    ENDING_TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    request_info: SyncRequestInfo
    ending_transaction_id: int
    timestamp: int
    def __init__(self, request_info: _Optional[_Union[SyncRequestInfo, _Mapping]] = ..., ending_transaction_id: _Optional[int] = ..., timestamp: _Optional[int] = ...) -> None: ...

class SyncResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class SubscribeRequest(_message.Message):
    __slots__ = ("want_contact_updated", "want_presets_updated", "want_quicktexts_updated", "want_messenger_accounts_updated", "want_trusted_contacts_updated", "want_trusting_contacts_updated", "want_contact_locations_updated")
    WANT_CONTACT_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_PRESETS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_QUICKTEXTS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_MESSENGER_ACCOUNTS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_TRUSTED_CONTACTS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_TRUSTING_CONTACTS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    WANT_CONTACT_LOCATIONS_UPDATED_FIELD_NUMBER: _ClassVar[int]
    want_contact_updated: bool
    want_presets_updated: bool
    want_quicktexts_updated: bool
    want_messenger_accounts_updated: bool
    want_trusted_contacts_updated: bool
    want_trusting_contacts_updated: bool
    want_contact_locations_updated: bool
    def __init__(self, want_contact_updated: _Optional[bool] = ..., want_presets_updated: _Optional[bool] = ..., want_quicktexts_updated: _Optional[bool] = ..., want_messenger_accounts_updated: _Optional[bool] = ..., want_trusted_contacts_updated: _Optional[bool] = ..., want_trusting_contacts_updated: _Optional[bool] = ..., want_contact_locations_updated: _Optional[bool] = ...) -> None: ...

class SubscribeResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class ContactUpdatedNotification(_message.Message):
    __slots__ = ("uuid", "deleted")
    UUID_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    deleted: bool
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., deleted: _Optional[bool] = ...) -> None: ...

class TimestampUpdatedNotification(_message.Message):
    __slots__ = ("timestamp",)
    TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    timestamp: int
    def __init__(self, timestamp: _Optional[int] = ...) -> None: ...

class InReachContactSyncService(_message.Message):
    __slots__ = ("sync_request", "sync_response", "subscribe_request", "subscribe_response", "contact_updated_notification", "presets_updated_notification", "quicktexts_updated_notification")
    SYNC_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SYNC_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CONTACT_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    PRESETS_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    QUICKTEXTS_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    sync_request: SyncRequest
    sync_response: SyncResponse
    subscribe_request: SubscribeRequest
    subscribe_response: SubscribeResponse
    contact_updated_notification: ContactUpdatedNotification
    presets_updated_notification: TimestampUpdatedNotification
    quicktexts_updated_notification: TimestampUpdatedNotification
    def __init__(self, sync_request: _Optional[_Union[SyncRequest, _Mapping]] = ..., sync_response: _Optional[_Union[SyncResponse, _Mapping]] = ..., subscribe_request: _Optional[_Union[SubscribeRequest, _Mapping]] = ..., subscribe_response: _Optional[_Union[SubscribeResponse, _Mapping]] = ..., contact_updated_notification: _Optional[_Union[ContactUpdatedNotification, _Mapping]] = ..., presets_updated_notification: _Optional[_Union[TimestampUpdatedNotification, _Mapping]] = ..., quicktexts_updated_notification: _Optional[_Union[TimestampUpdatedNotification, _Mapping]] = ...) -> None: ...

class ContactSyncDataTypeConfig(_message.Message):
    __slots__ = ("request_info", "min_transaction_id", "max_transaction_id", "low_watermark_timestamp", "high_watermark_timestamp")
    REQUEST_INFO_FIELD_NUMBER: _ClassVar[int]
    MIN_TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    MAX_TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    LOW_WATERMARK_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    HIGH_WATERMARK_TIMESTAMP_FIELD_NUMBER: _ClassVar[int]
    request_info: SyncRequestInfo
    min_transaction_id: int
    max_transaction_id: int
    low_watermark_timestamp: int
    high_watermark_timestamp: int
    def __init__(self, request_info: _Optional[_Union[SyncRequestInfo, _Mapping]] = ..., min_transaction_id: _Optional[int] = ..., max_transaction_id: _Optional[int] = ..., low_watermark_timestamp: _Optional[int] = ..., high_watermark_timestamp: _Optional[int] = ...) -> None: ...

class Contact(_message.Message):
    __slots__ = ("uuid", "read_only", "name_edit_time", "first_name", "last_name", "organization", "email_edit_time", "email", "mobile_edit_time", "mobile", "inreach_edit_time", "inreach", "imei_edit_time", "imei")
    UUID_FIELD_NUMBER: _ClassVar[int]
    READ_ONLY_FIELD_NUMBER: _ClassVar[int]
    NAME_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    FIRST_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_NAME_FIELD_NUMBER: _ClassVar[int]
    ORGANIZATION_FIELD_NUMBER: _ClassVar[int]
    EMAIL_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    MOBILE_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    MOBILE_FIELD_NUMBER: _ClassVar[int]
    INREACH_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    INREACH_FIELD_NUMBER: _ClassVar[int]
    IMEI_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    IMEI_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    read_only: bool
    name_edit_time: int
    first_name: str
    last_name: str
    organization: str
    email_edit_time: int
    email: str
    mobile_edit_time: int
    mobile: str
    inreach_edit_time: int
    inreach: str
    imei_edit_time: int
    imei: str
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., read_only: _Optional[bool] = ..., name_edit_time: _Optional[int] = ..., first_name: _Optional[str] = ..., last_name: _Optional[str] = ..., organization: _Optional[str] = ..., email_edit_time: _Optional[int] = ..., email: _Optional[str] = ..., mobile_edit_time: _Optional[int] = ..., mobile: _Optional[str] = ..., inreach_edit_time: _Optional[int] = ..., inreach: _Optional[str] = ..., imei_edit_time: _Optional[int] = ..., imei: _Optional[str] = ...) -> None: ...

class PresetMessage(_message.Message):
    __slots__ = ("code", "addresses", "special_addresses", "text")
    CODE_FIELD_NUMBER: _ClassVar[int]
    ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    code: int
    addresses: _containers.RepeatedScalarFieldContainer[str]
    special_addresses: _containers.RepeatedScalarFieldContainer[int]
    text: str
    def __init__(self, code: _Optional[int] = ..., addresses: _Optional[_Iterable[str]] = ..., special_addresses: _Optional[_Iterable[int]] = ..., text: _Optional[str] = ...) -> None: ...

class ContactRef(_message.Message):
    __slots__ = ("uuid", "deleted", "read_only", "name_edit_time", "email_edit_time", "mobile_edit_time", "inreach_edit_time", "imei_edit_time")
    UUID_FIELD_NUMBER: _ClassVar[int]
    DELETED_FIELD_NUMBER: _ClassVar[int]
    READ_ONLY_FIELD_NUMBER: _ClassVar[int]
    NAME_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    MOBILE_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    INREACH_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    IMEI_EDIT_TIME_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    deleted: bool
    read_only: bool
    name_edit_time: int
    email_edit_time: int
    mobile_edit_time: int
    inreach_edit_time: int
    imei_edit_time: int
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., deleted: _Optional[bool] = ..., read_only: _Optional[bool] = ..., name_edit_time: _Optional[int] = ..., email_edit_time: _Optional[int] = ..., mobile_edit_time: _Optional[int] = ..., inreach_edit_time: _Optional[int] = ..., imei_edit_time: _Optional[int] = ...) -> None: ...

class QuickText(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class ContactSyncItemRef(_message.Message):
    __slots__ = ("contact_ref", "preset_code", "quick_text")
    CONTACT_REF_FIELD_NUMBER: _ClassVar[int]
    PRESET_CODE_FIELD_NUMBER: _ClassVar[int]
    QUICK_TEXT_FIELD_NUMBER: _ClassVar[int]
    contact_ref: ContactRef
    preset_code: int
    quick_text: QuickText
    def __init__(self, contact_ref: _Optional[_Union[ContactRef, _Mapping]] = ..., preset_code: _Optional[int] = ..., quick_text: _Optional[_Union[QuickText, _Mapping]] = ...) -> None: ...

class ContactSyncItemData(_message.Message):
    __slots__ = ("contact", "preset_message")
    CONTACT_FIELD_NUMBER: _ClassVar[int]
    PRESET_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    contact: Contact
    preset_message: PresetMessage
    def __init__(self, contact: _Optional[_Union[Contact, _Mapping]] = ..., preset_message: _Optional[_Union[PresetMessage, _Mapping]] = ...) -> None: ...
