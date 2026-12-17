import gdi_data_types_pb2 as _gdi_data_types_pb2
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DownloadStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DOWNLOAD_UNKNOWN: _ClassVar[DownloadStatus]
    DOWNLOAD_SUCCESS: _ClassVar[DownloadStatus]
    DOWNLOAD_INVALID_ID: _ClassVar[DownloadStatus]
    DOWNLOAD_INVALID_OFFSET: _ClassVar[DownloadStatus]

class UploadStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UPLOAD_UNKNOWN: _ClassVar[UploadStatus]
    UPLOAD_SUCCESS: _ClassVar[UploadStatus]
    UPLOAD_INVALID_ID: _ClassVar[UploadStatus]
    UPLOAD_INVALID_OFFSET: _ClassVar[UploadStatus]
    UPLOAD_SIZE_MISMATCH: _ClassVar[UploadStatus]
    UPLOAD_ABORT: _ClassVar[UploadStatus]
DOWNLOAD_UNKNOWN: DownloadStatus
DOWNLOAD_SUCCESS: DownloadStatus
DOWNLOAD_INVALID_ID: DownloadStatus
DOWNLOAD_INVALID_OFFSET: DownloadStatus
UPLOAD_UNKNOWN: UploadStatus
UPLOAD_SUCCESS: UploadStatus
UPLOAD_INVALID_ID: UploadStatus
UPLOAD_INVALID_OFFSET: UploadStatus
UPLOAD_SIZE_MISMATCH: UploadStatus
UPLOAD_ABORT: UploadStatus

class DataDownloadRequest(_message.Message):
    __slots__ = ("id", "offset", "max_chunk_size")
    ID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    MAX_CHUNK_SIZE_FIELD_NUMBER: _ClassVar[int]
    id: int
    offset: int
    max_chunk_size: int
    def __init__(self, id: _Optional[int] = ..., offset: _Optional[int] = ..., max_chunk_size: _Optional[int] = ...) -> None: ...

class DataDownloadResponse(_message.Message):
    __slots__ = ("status", "id", "offset", "payload")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    status: DownloadStatus
    id: int
    offset: int
    payload: bytes
    def __init__(self, status: _Optional[_Union[DownloadStatus, str]] = ..., id: _Optional[int] = ..., offset: _Optional[int] = ..., payload: _Optional[bytes] = ...) -> None: ...

class InitiateDataUploadRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class InitiateDataUploadResponse(_message.Message):
    __slots__ = ("id", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: int
    status: int
    def __init__(self, id: _Optional[int] = ..., status: _Optional[int] = ...) -> None: ...

class DataUploadRequest(_message.Message):
    __slots__ = ("id", "offset", "payload")
    ID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    id: int
    offset: int
    payload: bytes
    def __init__(self, id: _Optional[int] = ..., offset: _Optional[int] = ..., payload: _Optional[bytes] = ...) -> None: ...

class DataUploadResponse(_message.Message):
    __slots__ = ("id", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: int
    status: UploadStatus
    def __init__(self, id: _Optional[int] = ..., status: _Optional[_Union[UploadStatus, str]] = ...) -> None: ...

class DataUploadCanceledNotification(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: int
    def __init__(self, id: _Optional[int] = ...) -> None: ...

class FileAccessItemRequest(_message.Message):
    __slots__ = ("data_xfer_id", "expected_latency")
    DATA_XFER_ID_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_LATENCY_FIELD_NUMBER: _ClassVar[int]
    data_xfer_id: int
    expected_latency: int
    def __init__(self, data_xfer_id: _Optional[int] = ..., expected_latency: _Optional[int] = ...) -> None: ...

class FileAccessItemResponse(_message.Message):
    __slots__ = ("status", "data_xfer_id", "file_access_item_uid")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DATA_XFER_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ACCESS_ITEM_UID_FIELD_NUMBER: _ClassVar[int]
    status: int
    data_xfer_id: int
    file_access_item_uid: _gdi_data_types_pb2.UUID
    def __init__(self, status: _Optional[int] = ..., data_xfer_id: _Optional[int] = ..., file_access_item_uid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class DataTransferService(_message.Message):
    __slots__ = ("data_download_request", "data_download_response", "initiate_data_upload_request", "initiate_data_upload_response", "data_upload_request", "data_upload_response", "data_upload_canceled_notification", "file_access_item_request", "file_access_item_response")
    DATA_DOWNLOAD_REQUEST_FIELD_NUMBER: _ClassVar[int]
    DATA_DOWNLOAD_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    INITIATE_DATA_UPLOAD_REQUEST_FIELD_NUMBER: _ClassVar[int]
    INITIATE_DATA_UPLOAD_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    DATA_UPLOAD_REQUEST_FIELD_NUMBER: _ClassVar[int]
    DATA_UPLOAD_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    DATA_UPLOAD_CANCELED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    FILE_ACCESS_ITEM_REQUEST_FIELD_NUMBER: _ClassVar[int]
    FILE_ACCESS_ITEM_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    data_download_request: DataDownloadRequest
    data_download_response: DataDownloadResponse
    initiate_data_upload_request: InitiateDataUploadRequest
    initiate_data_upload_response: InitiateDataUploadResponse
    data_upload_request: DataUploadRequest
    data_upload_response: DataUploadResponse
    data_upload_canceled_notification: DataUploadCanceledNotification
    file_access_item_request: FileAccessItemRequest
    file_access_item_response: FileAccessItemResponse
    def __init__(self, data_download_request: _Optional[_Union[DataDownloadRequest, _Mapping]] = ..., data_download_response: _Optional[_Union[DataDownloadResponse, _Mapping]] = ..., initiate_data_upload_request: _Optional[_Union[InitiateDataUploadRequest, _Mapping]] = ..., initiate_data_upload_response: _Optional[_Union[InitiateDataUploadResponse, _Mapping]] = ..., data_upload_request: _Optional[_Union[DataUploadRequest, _Mapping]] = ..., data_upload_response: _Optional[_Union[DataUploadResponse, _Mapping]] = ..., data_upload_canceled_notification: _Optional[_Union[DataUploadCanceledNotification, _Mapping]] = ..., file_access_item_request: _Optional[_Union[FileAccessItemRequest, _Mapping]] = ..., file_access_item_response: _Optional[_Union[FileAccessItemResponse, _Mapping]] = ...) -> None: ...
