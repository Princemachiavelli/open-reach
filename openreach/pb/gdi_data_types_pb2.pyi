from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Optional as _Optional

DESCRIPTOR: _descriptor.FileDescriptor

class GpsFix(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FORCE_NO_SOLUTION: _ClassVar[GpsFix]
    NO_SOLUTION: _ClassVar[GpsFix]
    DEAD_RECKONING: _ClassVar[GpsFix]
    TWO_D: _ClassVar[GpsFix]
    THREE_D: _ClassVar[GpsFix]
    TWO_D_DIFFERENTIAL: _ClassVar[GpsFix]
    THREE_D_DIFFERENTIAL: _ClassVar[GpsFix]
FORCE_NO_SOLUTION: GpsFix
NO_SOLUTION: GpsFix
DEAD_RECKONING: GpsFix
TWO_D: GpsFix
THREE_D: GpsFix
TWO_D_DIFFERENTIAL: GpsFix
THREE_D_DIFFERENTIAL: GpsFix

class UUID(_message.Message):
    __slots__ = ("most_significant", "least_significant")
    MOST_SIGNIFICANT_FIELD_NUMBER: _ClassVar[int]
    LEAST_SIGNIFICANT_FIELD_NUMBER: _ClassVar[int]
    most_significant: int
    least_significant: int
    def __init__(self, most_significant: _Optional[int] = ..., least_significant: _Optional[int] = ...) -> None: ...

class ScPoint(_message.Message):
    __slots__ = ("lat", "lon")
    LAT_FIELD_NUMBER: _ClassVar[int]
    LON_FIELD_NUMBER: _ClassVar[int]
    lat: int
    lon: int
    def __init__(self, lat: _Optional[int] = ..., lon: _Optional[int] = ...) -> None: ...

class Locale(_message.Message):
    __slots__ = ("language_code", "country_code")
    LANGUAGE_CODE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_CODE_FIELD_NUMBER: _ClassVar[int]
    language_code: str
    country_code: str
    def __init__(self, language_code: _Optional[str] = ..., country_code: _Optional[str] = ...) -> None: ...
