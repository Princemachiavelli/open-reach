import gdi_data_types_pb2 as _gdi_data_types_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FileDataTypeFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GDXML_DATA_TYPE: _ClassVar[FileDataTypeFormat]
    SOFTWARE_UPDATE: _ClassVar[FileDataTypeFormat]
    SPECIAL_CASE: _ClassVar[FileDataTypeFormat]
    GDXML_FULL_FILE: _ClassVar[FileDataTypeFormat]
    DATA_XFER: _ClassVar[FileDataTypeFormat]
    GDXML_UPDATE_FILE: _ClassVar[FileDataTypeFormat]
GDXML_DATA_TYPE: FileDataTypeFormat
SOFTWARE_UPDATE: FileDataTypeFormat
SPECIAL_CASE: FileDataTypeFormat
GDXML_FULL_FILE: FileDataTypeFormat
DATA_XFER: FileDataTypeFormat
GDXML_UPDATE_FILE: FileDataTypeFormat

class FileDataType(_message.Message):
    __slots__ = ("format", "gdxml_string", "gdxml_string_key", "gdxml_file_identifier", "software_update_path", "special_case", "update_part_number")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    GDXML_STRING_FIELD_NUMBER: _ClassVar[int]
    GDXML_STRING_KEY_FIELD_NUMBER: _ClassVar[int]
    GDXML_FILE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    SOFTWARE_UPDATE_PATH_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_CASE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    format: FileDataTypeFormat
    gdxml_string: str
    gdxml_string_key: int
    gdxml_file_identifier: str
    software_update_path: str
    special_case: int
    update_part_number: str
    def __init__(self, format: _Optional[_Union[FileDataTypeFormat, str]] = ..., gdxml_string: _Optional[str] = ..., gdxml_string_key: _Optional[int] = ..., gdxml_file_identifier: _Optional[str] = ..., software_update_path: _Optional[str] = ..., special_case: _Optional[int] = ..., update_part_number: _Optional[str] = ...) -> None: ...

class FileAccessItem(_message.Message):
    __slots__ = ("uid", "data_type", "data_size", "requested_flags", "transaction_id", "urgency", "modified_time", "source_path")
    UID_FIELD_NUMBER: _ClassVar[int]
    DATA_TYPE_FIELD_NUMBER: _ClassVar[int]
    DATA_SIZE_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_FLAGS_FIELD_NUMBER: _ClassVar[int]
    TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    URGENCY_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_PATH_FIELD_NUMBER: _ClassVar[int]
    uid: _gdi_data_types_pb2.UUID
    data_type: FileDataType
    data_size: int
    requested_flags: int
    transaction_id: int
    urgency: int
    modified_time: int
    source_path: str
    def __init__(self, uid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., data_type: _Optional[_Union[FileDataType, _Mapping]] = ..., data_size: _Optional[int] = ..., requested_flags: _Optional[int] = ..., transaction_id: _Optional[int] = ..., urgency: _Optional[int] = ..., modified_time: _Optional[int] = ..., source_path: _Optional[str] = ...) -> None: ...

class PullItemRequest(_message.Message):
    __slots__ = ("item", "priority", "supported_transports", "offset", "requested_compression_window")
    ITEM_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    SUPPORTED_TRANSPORTS_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_COMPRESSION_WINDOW_FIELD_NUMBER: _ClassVar[int]
    item: FileAccessItem
    priority: int
    supported_transports: _containers.RepeatedScalarFieldContainer[int]
    offset: int
    requested_compression_window: int
    def __init__(self, item: _Optional[_Union[FileAccessItem, _Mapping]] = ..., priority: _Optional[int] = ..., supported_transports: _Optional[_Iterable[int]] = ..., offset: _Optional[int] = ..., requested_compression_window: _Optional[int] = ...) -> None: ...

class PullItemResponse(_message.Message):
    __slots__ = ("result", "transport", "transfer_handle", "file_path", "error_code", "error_source", "compression_window")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    TRANSPORT_FIELD_NUMBER: _ClassVar[int]
    TRANSFER_HANDLE_FIELD_NUMBER: _ClassVar[int]
    FILE_PATH_FIELD_NUMBER: _ClassVar[int]
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    ERROR_SOURCE_FIELD_NUMBER: _ClassVar[int]
    COMPRESSION_WINDOW_FIELD_NUMBER: _ClassVar[int]
    result: int
    transport: int
    transfer_handle: int
    file_path: str
    error_code: int
    error_source: int
    compression_window: int
    def __init__(self, result: _Optional[int] = ..., transport: _Optional[int] = ..., transfer_handle: _Optional[int] = ..., file_path: _Optional[str] = ..., error_code: _Optional[int] = ..., error_source: _Optional[int] = ..., compression_window: _Optional[int] = ...) -> None: ...

class ItemListRequest(_message.Message):
    __slots__ = ("session_id", "transaction_id", "max_item_count", "exclude_all_flags", "get_flags", "included_data_types", "requested_metadata")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    MAX_ITEM_COUNT_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_ALL_FLAGS_FIELD_NUMBER: _ClassVar[int]
    GET_FLAGS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_DATA_TYPES_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_METADATA_FIELD_NUMBER: _ClassVar[int]
    session_id: int
    transaction_id: int
    max_item_count: int
    exclude_all_flags: _containers.RepeatedCompositeFieldContainer[_gdi_data_types_pb2.UUID]
    get_flags: _containers.RepeatedCompositeFieldContainer[_gdi_data_types_pb2.UUID]
    included_data_types: _containers.RepeatedCompositeFieldContainer[FileDataType]
    requested_metadata: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, session_id: _Optional[int] = ..., transaction_id: _Optional[int] = ..., max_item_count: _Optional[int] = ..., exclude_all_flags: _Optional[_Iterable[_Union[_gdi_data_types_pb2.UUID, _Mapping]]] = ..., get_flags: _Optional[_Iterable[_Union[_gdi_data_types_pb2.UUID, _Mapping]]] = ..., included_data_types: _Optional[_Iterable[_Union[FileDataType, _Mapping]]] = ..., requested_metadata: _Optional[_Iterable[int]] = ...) -> None: ...

class ItemListResponse(_message.Message):
    __slots__ = ("status", "session_id", "next_transaction_id", "items", "error_code", "abandoned_session_id")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    NEXT_TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    ERROR_CODE_FIELD_NUMBER: _ClassVar[int]
    ABANDONED_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    status: int
    session_id: int
    next_transaction_id: int
    items: _containers.RepeatedCompositeFieldContainer[FileAccessItem]
    error_code: int
    abandoned_session_id: int
    def __init__(self, status: _Optional[int] = ..., session_id: _Optional[int] = ..., next_transaction_id: _Optional[int] = ..., items: _Optional[_Iterable[_Union[FileAccessItem, _Mapping]]] = ..., error_code: _Optional[int] = ..., abandoned_session_id: _Optional[int] = ...) -> None: ...

class SoftwareUpdatePartNumberRequest(_message.Message):
    __slots__ = ("requestor",)
    REQUESTOR_FIELD_NUMBER: _ClassVar[int]
    requestor: int
    def __init__(self, requestor: _Optional[int] = ...) -> None: ...

class SoftwareUpdatePartNumberResponse(_message.Message):
    __slots__ = ("part_number",)
    PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    part_number: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, part_number: _Optional[_Iterable[str]] = ...) -> None: ...

class GetItemChecksumRequest(_message.Message):
    __slots__ = ("uid",)
    UID_FIELD_NUMBER: _ClassVar[int]
    uid: _gdi_data_types_pb2.UUID
    def __init__(self, uid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class GetItemChecksumResponse(_message.Message):
    __slots__ = ("uid", "result", "checksum_truncated_md5")
    UID_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    CHECKSUM_TRUNCATED_MD5_FIELD_NUMBER: _ClassVar[int]
    uid: _gdi_data_types_pb2.UUID
    result: int
    checksum_truncated_md5: int
    def __init__(self, uid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., result: _Optional[int] = ..., checksum_truncated_md5: _Optional[int] = ...) -> None: ...

class FileAccessService(_message.Message):
    __slots__ = ("pull_item_request", "pull_item_response", "item_list_request", "item_list_response", "software_update_part_number_request", "software_update_part_number_response", "get_item_checksum_request", "get_item_checksum_response")
    Extensions: _python_message._ExtensionDict
    PULL_ITEM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PULL_ITEM_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    ITEM_LIST_REQUEST_FIELD_NUMBER: _ClassVar[int]
    ITEM_LIST_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SOFTWARE_UPDATE_PART_NUMBER_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SOFTWARE_UPDATE_PART_NUMBER_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    GET_ITEM_CHECKSUM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    GET_ITEM_CHECKSUM_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    pull_item_request: PullItemRequest
    pull_item_response: PullItemResponse
    item_list_request: ItemListRequest
    item_list_response: ItemListResponse
    software_update_part_number_request: SoftwareUpdatePartNumberRequest
    software_update_part_number_response: SoftwareUpdatePartNumberResponse
    get_item_checksum_request: GetItemChecksumRequest
    get_item_checksum_response: GetItemChecksumResponse
    def __init__(self, pull_item_request: _Optional[_Union[PullItemRequest, _Mapping]] = ..., pull_item_response: _Optional[_Union[PullItemResponse, _Mapping]] = ..., item_list_request: _Optional[_Union[ItemListRequest, _Mapping]] = ..., item_list_response: _Optional[_Union[ItemListResponse, _Mapping]] = ..., software_update_part_number_request: _Optional[_Union[SoftwareUpdatePartNumberRequest, _Mapping]] = ..., software_update_part_number_response: _Optional[_Union[SoftwareUpdatePartNumberResponse, _Mapping]] = ..., get_item_checksum_request: _Optional[_Union[GetItemChecksumRequest, _Mapping]] = ..., get_item_checksum_response: _Optional[_Union[GetItemChecksumResponse, _Mapping]] = ...) -> None: ...
