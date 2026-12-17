from google.protobuf.internal import containers as _containers
from google.protobuf.internal import python_message as _python_message
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LocalizedText(_message.Message):
    __slots__ = ("handle", "text", "format_args", "format_args_handles")
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FORMAT_ARGS_FIELD_NUMBER: _ClassVar[int]
    FORMAT_ARGS_HANDLES_FIELD_NUMBER: _ClassVar[int]
    handle: int
    text: str
    format_args: _containers.RepeatedScalarFieldContainer[str]
    format_args_handles: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, handle: _Optional[int] = ..., text: _Optional[str] = ..., format_args: _Optional[_Iterable[str]] = ..., format_args_handles: _Optional[_Iterable[int]] = ...) -> None: ...

class CompositionRequest(_message.Message):
    __slots__ = ("composition_id", "depth", "app_locale", "app_localized_text_initialization_complete", "app_id")
    COMPOSITION_ID_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    APP_LOCALE_FIELD_NUMBER: _ClassVar[int]
    APP_LOCALIZED_TEXT_INITIALIZATION_COMPLETE_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    composition_id: int
    depth: int
    app_locale: str
    app_localized_text_initialization_complete: bool
    app_id: int
    def __init__(self, composition_id: _Optional[int] = ..., depth: _Optional[int] = ..., app_locale: _Optional[str] = ..., app_localized_text_initialization_complete: _Optional[bool] = ..., app_id: _Optional[int] = ...) -> None: ...

class Composition(_message.Message):
    __slots__ = ("composition_id", "version", "global_version", "title")
    COMPOSITION_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    GLOBAL_VERSION_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    composition_id: int
    version: int
    global_version: int
    title: LocalizedText
    def __init__(self, composition_id: _Optional[int] = ..., version: _Optional[int] = ..., global_version: _Optional[int] = ..., title: _Optional[_Union[LocalizedText, _Mapping]] = ...) -> None: ...

class CompositionResponse(_message.Message):
    __slots__ = ("status", "compositions")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    COMPOSITIONS_FIELD_NUMBER: _ClassVar[int]
    status: int
    compositions: _containers.RepeatedCompositeFieldContainer[Composition]
    def __init__(self, status: _Optional[int] = ..., compositions: _Optional[_Iterable[_Union[Composition, _Mapping]]] = ...) -> None: ...

class SettingsRequest(_message.Message):
    __slots__ = ("composition_id", "app_locale", "data_bundle")
    COMPOSITION_ID_FIELD_NUMBER: _ClassVar[int]
    APP_LOCALE_FIELD_NUMBER: _ClassVar[int]
    DATA_BUNDLE_FIELD_NUMBER: _ClassVar[int]
    composition_id: int
    app_locale: str
    data_bundle: int
    def __init__(self, composition_id: _Optional[int] = ..., app_locale: _Optional[str] = ..., data_bundle: _Optional[int] = ...) -> None: ...

class SettingsUpdatedNotification(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartUpDataRequest(_message.Message):
    __slots__ = ("app_locale", "app_consent_country")
    APP_LOCALE_FIELD_NUMBER: _ClassVar[int]
    APP_CONSENT_COUNTRY_FIELD_NUMBER: _ClassVar[int]
    app_locale: str
    app_consent_country: str
    def __init__(self, app_locale: _Optional[str] = ..., app_consent_country: _Optional[str] = ...) -> None: ...

class StartUpDataResponse(_message.Message):
    __slots__ = ("app_locale_language_part_number", "device_locale_language_part_number", "icon_sets", "communicate_type")
    APP_LOCALE_LANGUAGE_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    DEVICE_LOCALE_LANGUAGE_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ICON_SETS_FIELD_NUMBER: _ClassVar[int]
    COMMUNICATE_TYPE_FIELD_NUMBER: _ClassVar[int]
    app_locale_language_part_number: str
    device_locale_language_part_number: str
    icon_sets: _containers.RepeatedScalarFieldContainer[int]
    communicate_type: int
    def __init__(self, app_locale_language_part_number: _Optional[str] = ..., device_locale_language_part_number: _Optional[str] = ..., icon_sets: _Optional[_Iterable[int]] = ..., communicate_type: _Optional[int] = ...) -> None: ...

class RealtimeSettingsService(_message.Message):
    __slots__ = ("composition_request", "composition_response", "settings_request", "settings_updated_notification", "start_up_data_request", "start_up_data_response")
    Extensions: _python_message._ExtensionDict
    COMPOSITION_REQUEST_FIELD_NUMBER: _ClassVar[int]
    COMPOSITION_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_UPDATED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    START_UP_DATA_REQUEST_FIELD_NUMBER: _ClassVar[int]
    START_UP_DATA_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    composition_request: CompositionRequest
    composition_response: CompositionResponse
    settings_request: SettingsRequest
    settings_updated_notification: SettingsUpdatedNotification
    start_up_data_request: StartUpDataRequest
    start_up_data_response: StartUpDataResponse
    def __init__(self, composition_request: _Optional[_Union[CompositionRequest, _Mapping]] = ..., composition_response: _Optional[_Union[CompositionResponse, _Mapping]] = ..., settings_request: _Optional[_Union[SettingsRequest, _Mapping]] = ..., settings_updated_notification: _Optional[_Union[SettingsUpdatedNotification, _Mapping]] = ..., start_up_data_request: _Optional[_Union[StartUpDataRequest, _Mapping]] = ..., start_up_data_response: _Optional[_Union[StartUpDataResponse, _Mapping]] = ...) -> None: ...
