from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class HttpMethod(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HTTP_METHOD_UNKNOWN: _ClassVar[HttpMethod]
    GET: _ClassVar[HttpMethod]
    PUT: _ClassVar[HttpMethod]
    POST: _ClassVar[HttpMethod]
    DELETE: _ClassVar[HttpMethod]
    PATCH: _ClassVar[HttpMethod]
    HEAD: _ClassVar[HttpMethod]

class RawResourceStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RAW_STATUS_UNKNOWN: _ClassVar[RawResourceStatus]
    RAW_STATUS_OK: _ClassVar[RawResourceStatus]
    RAW_STATUS_TIMEOUT: _ClassVar[RawResourceStatus]
    RAW_STATUS_FILE_TOO_LARGE: _ClassVar[RawResourceStatus]
    RAW_STATUS_DATA_TRANSFER_FAILURE: _ClassVar[RawResourceStatus]
    RAW_STATUS_DECRYPTION_FAILURE: _ClassVar[RawResourceStatus]
HTTP_METHOD_UNKNOWN: HttpMethod
GET: HttpMethod
PUT: HttpMethod
POST: HttpMethod
DELETE: HttpMethod
PATCH: HttpMethod
HEAD: HttpMethod
RAW_STATUS_UNKNOWN: RawResourceStatus
RAW_STATUS_OK: RawResourceStatus
RAW_STATUS_TIMEOUT: RawResourceStatus
RAW_STATUS_FILE_TOO_LARGE: RawResourceStatus
RAW_STATUS_DATA_TRANSFER_FAILURE: RawResourceStatus
RAW_STATUS_DECRYPTION_FAILURE: RawResourceStatus

class KeyValue(_message.Message):
    __slots__ = ("key", "value")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    key: str
    value: str
    def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class DataXferRef(_message.Message):
    __slots__ = ("id", "size")
    ID_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    id: int
    size: int
    def __init__(self, id: _Optional[int] = ..., size: _Optional[int] = ...) -> None: ...

class FormPart(_message.Message):
    __slots__ = ("name", "filename", "content_type", "resource_data", "xfer_data")
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_DATA_FIELD_NUMBER: _ClassVar[int]
    XFER_DATA_FIELD_NUMBER: _ClassVar[int]
    name: str
    filename: str
    content_type: str
    resource_data: bytes
    xfer_data: DataXferRef
    def __init__(self, name: _Optional[str] = ..., filename: _Optional[str] = ..., content_type: _Optional[str] = ..., resource_data: _Optional[bytes] = ..., xfer_data: _Optional[_Union[DataXferRef, _Mapping]] = ...) -> None: ...

class EncryptedRequest(_message.Message):
    __slots__ = ("cipher_text", "iv", "tag")
    CIPHER_TEXT_FIELD_NUMBER: _ClassVar[int]
    IV_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    cipher_text: bytes
    iv: bytes
    tag: bytes
    def __init__(self, cipher_text: _Optional[bytes] = ..., iv: _Optional[bytes] = ..., tag: _Optional[bytes] = ...) -> None: ...

class RawResourceRequest(_message.Message):
    __slots__ = ("url", "max_size", "method", "body", "headers", "use_data_xfer", "raw_body", "forms", "connection_timeout_seconds", "read_timeout_seconds", "encrypted_request")
    URL_FIELD_NUMBER: _ClassVar[int]
    MAX_SIZE_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    HEADERS_FIELD_NUMBER: _ClassVar[int]
    USE_DATA_XFER_FIELD_NUMBER: _ClassVar[int]
    RAW_BODY_FIELD_NUMBER: _ClassVar[int]
    FORMS_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_TIMEOUT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    READ_TIMEOUT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_REQUEST_FIELD_NUMBER: _ClassVar[int]
    url: str
    max_size: int
    method: HttpMethod
    body: str
    headers: _containers.RepeatedCompositeFieldContainer[KeyValue]
    use_data_xfer: bool
    raw_body: bytes
    forms: _containers.RepeatedCompositeFieldContainer[FormPart]
    connection_timeout_seconds: int
    read_timeout_seconds: int
    encrypted_request: EncryptedRequest
    def __init__(self, url: _Optional[str] = ..., max_size: _Optional[int] = ..., method: _Optional[_Union[HttpMethod, str]] = ..., body: _Optional[str] = ..., headers: _Optional[_Iterable[_Union[KeyValue, _Mapping]]] = ..., use_data_xfer: _Optional[bool] = ..., raw_body: _Optional[bytes] = ..., forms: _Optional[_Iterable[_Union[FormPart, _Mapping]]] = ..., connection_timeout_seconds: _Optional[int] = ..., read_timeout_seconds: _Optional[int] = ..., encrypted_request: _Optional[_Union[EncryptedRequest, _Mapping]] = ...) -> None: ...

class RawResourceResponse(_message.Message):
    __slots__ = ("status", "http_status_code", "resource_data", "xfer_data", "headers")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    HTTP_STATUS_CODE_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_DATA_FIELD_NUMBER: _ClassVar[int]
    XFER_DATA_FIELD_NUMBER: _ClassVar[int]
    HEADERS_FIELD_NUMBER: _ClassVar[int]
    status: RawResourceStatus
    http_status_code: int
    resource_data: bytes
    xfer_data: DataXferRef
    headers: _containers.RepeatedCompositeFieldContainer[KeyValue]
    def __init__(self, status: _Optional[_Union[RawResourceStatus, str]] = ..., http_status_code: _Optional[int] = ..., resource_data: _Optional[bytes] = ..., xfer_data: _Optional[_Union[DataXferRef, _Mapping]] = ..., headers: _Optional[_Iterable[_Union[KeyValue, _Mapping]]] = ...) -> None: ...

class ConnectIQHTTPService(_message.Message):
    __slots__ = ("raw_resource_request", "raw_resource_response")
    Extensions: _python_message._ExtensionDict
    RAW_RESOURCE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    RAW_RESOURCE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    raw_resource_request: RawResourceRequest
    raw_resource_response: RawResourceResponse
    def __init__(self, raw_resource_request: _Optional[_Union[RawResourceRequest, _Mapping]] = ..., raw_resource_response: _Optional[_Union[RawResourceResponse, _Mapping]] = ...) -> None: ...
