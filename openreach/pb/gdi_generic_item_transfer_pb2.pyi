import gdi_data_types_pb2 as _gdi_data_types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ItemListStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITEM_LIST_SUCCESS: _ClassVar[ItemListStatus]
    ITEM_LIST_NO_ITEMS: _ClassVar[ItemListStatus]
    ITEM_LIST_ABORT: _ClassVar[ItemListStatus]
    ITEM_LIST_ERROR: _ClassVar[ItemListStatus]
    ITEM_LIST_INVALID_SESSION_ID: _ClassVar[ItemListStatus]
    ITEM_LIST_INVALID_LIST_OFFSET: _ClassVar[ItemListStatus]
    ITEM_LIST_WRONG_SESSION_TYPE: _ClassVar[ItemListStatus]
    ITEM_LIST_UNSUPPORTED_DATA_TYPE: _ClassVar[ItemListStatus]
    ITEM_LIST_UNSUPPORTED_REQUEST_TYPE: _ClassVar[ItemListStatus]
    ITEM_LIST_DATA_TYPE_IS_BUSY: _ClassVar[ItemListStatus]
    ITEM_LIST_SYSTEM_IS_BUSY: _ClassVar[ItemListStatus]
    ITEM_LIST_TRANSFER_LIMIT: _ClassVar[ItemListStatus]

class ItemDataStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ITEM_DATA_SUCCESS: _ClassVar[ItemDataStatus]
    ITEM_DATA_INVALID_ITEM: _ClassVar[ItemDataStatus]
    ITEM_DATA_ABORT: _ClassVar[ItemDataStatus]
    ITEM_DATA_ERROR: _ClassVar[ItemDataStatus]
    ITEM_DATA_INVALID_SESSION_ID: _ClassVar[ItemDataStatus]
    ITEM_DATA_UNSUPPORTED_REQUEST_TYPE: _ClassVar[ItemDataStatus]
    ITEM_DATA_REQUEST_TOO_LARGE: _ClassVar[ItemDataStatus]

class SessionEndReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REASON_COMPLETE: _ClassVar[SessionEndReason]
    REASON_ERROR: _ClassVar[SessionEndReason]
    REASON_TIMEOUT: _ClassVar[SessionEndReason]
    REASON_USER_CANCEL: _ClassVar[SessionEndReason]
    REASON_SHUTDOWN: _ClassVar[SessionEndReason]
    REASON_RESTART: _ClassVar[SessionEndReason]
    REASON_APP_RESTRICTION: _ClassVar[SessionEndReason]
    REASON_APP_CLOSE: _ClassVar[SessionEndReason]
ITEM_LIST_SUCCESS: ItemListStatus
ITEM_LIST_NO_ITEMS: ItemListStatus
ITEM_LIST_ABORT: ItemListStatus
ITEM_LIST_ERROR: ItemListStatus
ITEM_LIST_INVALID_SESSION_ID: ItemListStatus
ITEM_LIST_INVALID_LIST_OFFSET: ItemListStatus
ITEM_LIST_WRONG_SESSION_TYPE: ItemListStatus
ITEM_LIST_UNSUPPORTED_DATA_TYPE: ItemListStatus
ITEM_LIST_UNSUPPORTED_REQUEST_TYPE: ItemListStatus
ITEM_LIST_DATA_TYPE_IS_BUSY: ItemListStatus
ITEM_LIST_SYSTEM_IS_BUSY: ItemListStatus
ITEM_LIST_TRANSFER_LIMIT: ItemListStatus
ITEM_DATA_SUCCESS: ItemDataStatus
ITEM_DATA_INVALID_ITEM: ItemDataStatus
ITEM_DATA_ABORT: ItemDataStatus
ITEM_DATA_ERROR: ItemDataStatus
ITEM_DATA_INVALID_SESSION_ID: ItemDataStatus
ITEM_DATA_UNSUPPORTED_REQUEST_TYPE: ItemDataStatus
ITEM_DATA_REQUEST_TOO_LARGE: ItemDataStatus
REASON_COMPLETE: SessionEndReason
REASON_ERROR: SessionEndReason
REASON_TIMEOUT: SessionEndReason
REASON_USER_CANCEL: SessionEndReason
REASON_SHUTDOWN: SessionEndReason
REASON_RESTART: SessionEndReason
REASON_APP_RESTRICTION: SessionEndReason
REASON_APP_CLOSE: SessionEndReason

class DataTypeConfig(_message.Message):
    __slots__ = ()
    Extensions: _python_message._ExtensionDict
    def __init__(self) -> None: ...

class DataTypeStatus(_message.Message):
    __slots__ = ()
    Extensions: _python_message._ExtensionDict
    def __init__(self) -> None: ...

class GenericItemReference(_message.Message):
    __slots__ = ("uuid",)
    Extensions: _python_message._ExtensionDict
    UUID_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class GenericItemData(_message.Message):
    __slots__ = ("data_transfer_id", "data_transfer_size")
    Extensions: _python_message._ExtensionDict
    DATA_TRANSFER_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_TRANSFER_SIZE_FIELD_NUMBER: _ClassVar[int]
    data_transfer_id: int
    data_transfer_size: int
    def __init__(self, data_transfer_id: _Optional[int] = ..., data_transfer_size: _Optional[int] = ...) -> None: ...

class ItemListRequest(_message.Message):
    __slots__ = ("session_id", "config", "list_offset", "max_item_ref_count")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    CONFIG_FIELD_NUMBER: _ClassVar[int]
    LIST_OFFSET_FIELD_NUMBER: _ClassVar[int]
    MAX_ITEM_REF_COUNT_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    config: DataTypeConfig
    list_offset: int
    max_item_ref_count: int
    def __init__(self, session_id: _Optional[int] = ..., config: _Optional[_Union[DataTypeConfig, _Mapping]] = ..., list_offset: _Optional[int] = ..., max_item_ref_count: _Optional[int] = ...) -> None: ...

class ItemListResponse(_message.Message):
    __slots__ = ("status", "data_type_status", "session_id", "items", "max_request_count", "next_list_offset")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    MAX_REQUEST_COUNT_FIELD_NUMBER: _ClassVar[int]
    NEXT_LIST_OFFSET_FIELD_NUMBER: _ClassVar[int]
    status: ItemListStatus
    data_type_status: DataTypeStatus
    session_id: int
    items: _containers.RepeatedCompositeFieldContainer[GenericItemReference]
    max_request_count: int
    next_list_offset: int
    def __init__(self, status: _Optional[_Union[ItemListStatus, str]] = ..., data_type_status: _Optional[_Union[DataTypeStatus, _Mapping]] = ..., session_id: _Optional[int] = ..., items: _Optional[_Iterable[_Union[GenericItemReference, _Mapping]]] = ..., max_request_count: _Optional[int] = ..., next_list_offset: _Optional[int] = ...) -> None: ...

class ItemDataRequest(_message.Message):
    __slots__ = ("session_id", "items")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    items: _containers.RepeatedCompositeFieldContainer[GenericItemReference]
    def __init__(self, session_id: _Optional[int] = ..., items: _Optional[_Iterable[_Union[GenericItemReference, _Mapping]]] = ...) -> None: ...

class ItemDataResponse(_message.Message):
    __slots__ = ("status", "data_type_status", "session_id", "items", "invalid_items", "max_request_count")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    INVALID_ITEMS_FIELD_NUMBER: _ClassVar[int]
    MAX_REQUEST_COUNT_FIELD_NUMBER: _ClassVar[int]
    status: ItemDataStatus
    data_type_status: DataTypeStatus
    session_id: int
    items: _containers.RepeatedCompositeFieldContainer[GenericItemData]
    invalid_items: _containers.RepeatedCompositeFieldContainer[GenericItemReference]
    max_request_count: int
    def __init__(self, status: _Optional[_Union[ItemDataStatus, str]] = ..., data_type_status: _Optional[_Union[DataTypeStatus, _Mapping]] = ..., session_id: _Optional[int] = ..., items: _Optional[_Iterable[_Union[GenericItemData, _Mapping]]] = ..., invalid_items: _Optional[_Iterable[_Union[GenericItemReference, _Mapping]]] = ..., max_request_count: _Optional[int] = ...) -> None: ...

class CancelSessionRequest(_message.Message):
    __slots__ = ("session_id", "reason", "data_type_status")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    reason: SessionEndReason
    data_type_status: DataTypeStatus
    def __init__(self, session_id: _Optional[int] = ..., reason: _Optional[_Union[SessionEndReason, str]] = ..., data_type_status: _Optional[_Union[DataTypeStatus, _Mapping]] = ...) -> None: ...

class CancelSessionResponse(_message.Message):
    __slots__ = ("status",)
    class Status(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        SUCCESS: _ClassVar[CancelSessionResponse.Status]
        ERROR: _ClassVar[CancelSessionResponse.Status]
        INVALID_SESSION_ID: _ClassVar[CancelSessionResponse.Status]
    SUCCESS: CancelSessionResponse.Status
    ERROR: CancelSessionResponse.Status
    INVALID_SESSION_ID: CancelSessionResponse.Status
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: CancelSessionResponse.Status
    def __init__(self, status: _Optional[_Union[CancelSessionResponse.Status, str]] = ...) -> None: ...

class SessionCompletedNotification(_message.Message):
    __slots__ = ("session_id", "reason", "data_type_status")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_STATUS_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    reason: SessionEndReason
    data_type_status: DataTypeStatus
    def __init__(self, session_id: _Optional[int] = ..., reason: _Optional[_Union[SessionEndReason, str]] = ..., data_type_status: _Optional[_Union[DataTypeStatus, _Mapping]] = ...) -> None: ...

class GenericItemTransferService(_message.Message):
    __slots__ = ("item_list_request", "item_list_response", "item_data_request", "item_data_response", "cancel_session_request", "cancel_session_response", "session_completed_notification")
    ITEM_LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ITEM_LIST_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    ITEM_DATA_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ITEM_DATA_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CANCEL_SESSION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CANCEL_SESSION_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SESSION_COMPLETED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    item_list_request: ItemListRequest
    item_list_response: ItemListResponse
    item_data_request: ItemDataRequest
    item_data_response: ItemDataResponse
    cancel_session_request: CancelSessionRequest
    cancel_session_response: CancelSessionResponse
    session_completed_notification: SessionCompletedNotification
    def __init__(self, item_list_request: _Optional[_Union[ItemListRequest, _Mapping]] = ..., item_list_response: _Optional[_Union[ItemListResponse, _Mapping]] = ..., item_data_request: _Optional[_Union[ItemDataRequest, _Mapping]] = ..., item_data_response: _Optional[_Union[ItemDataResponse, _Mapping]] = ..., cancel_session_request: _Optional[_Union[CancelSessionRequest, _Mapping]] = ..., cancel_session_response: _Optional[_Union[CancelSessionResponse, _Mapping]] = ..., session_completed_notification: _Optional[_Union[SessionCompletedNotification, _Mapping]] = ...) -> None: ...
