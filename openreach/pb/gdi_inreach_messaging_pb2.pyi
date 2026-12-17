import gdi_data_types_pb2 as _gdi_data_types_pb2
import gdi_generic_item_transfer_pb2 as _gdi_generic_item_transfer_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TextMessageType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CASUAL: _ClassVar[TextMessageType]
    EMERGENCY: _ClassVar[TextMessageType]
    CASUAL_MAPSHARE_SUFFIX: _ClassVar[TextMessageType]
    CASUAL_REFERENCE_POINT: _ClassVar[TextMessageType]
    INFO: _ClassVar[TextMessageType]

class GroupType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    POST: _ClassVar[GroupType]
    GROUP: _ClassVar[GroupType]

class InfoType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_INFO_TYPE: _ClassVar[InfoType]
    EMERGENCY_CONFIRMED: _ClassVar[InfoType]
    EMERGENCY_CANCELED: _ClassVar[InfoType]
    SAR_CONTACT_ADDED_SOS_ONLY: _ClassVar[InfoType]
    SAR_CONTACT_REMOVED: _ClassVar[InfoType]
    SAR_CONTACT_REMOVED_SOS_ONLY: _ClassVar[InfoType]

class EmergencySessionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EMERGENCY_NOT_AVAILABLE: _ClassVar[EmergencySessionStatus]
    EMERGENCY_OFF: _ClassVar[EmergencySessionStatus]
    EMERGENCY_DECLARED: _ClassVar[EmergencySessionStatus]
    EMERGENCY_CONFIRMED_STATUS: _ClassVar[EmergencySessionStatus]
    EMERGENCY_ATTEMPTING_TO_CANCEL: _ClassVar[EmergencySessionStatus]
    EMERGENCY_CANCELED_STATUS: _ClassVar[EmergencySessionStatus]

class ActivationStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTIVATION_UNKNOWN: _ClassVar[ActivationStatus]
    ACTIVATION_INACTIVE: _ClassVar[ActivationStatus]
    ACTIVATION_ACTIVE: _ClassVar[ActivationStatus]
    ACTIVATION_ACTIVE_BYPASSED: _ClassVar[ActivationStatus]
    ACTIVATION_SUSPENDED: _ClassVar[ActivationStatus]
    ACTIVATION_ACTIVE_SOS_ONLY: _ClassVar[ActivationStatus]

class TransportType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_TRANSPORT_TYPE: _ClassVar[TransportType]
    TRANSPORT_SBD: _ClassVar[TransportType]
    TRANSPORT_IMT: _ClassVar[TransportType]
    TRANSPORT_NTN: _ClassVar[TransportType]
    TRANSPORT_LTE: _ClassVar[TransportType]
    TRANSPORT_PHONE: _ClassVar[TransportType]
    TRANSPORT_WIFI: _ClassVar[TransportType]

class MailboxCheckStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MAILBOX_CHECKING: _ClassVar[MailboxCheckStatus]
    MAILBOX_NOT_CHECKING: _ClassVar[MailboxCheckStatus]

class MessageQueryType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ALL_MESSAGES: _ClassVar[MessageQueryType]
    READ_STATUS_UPDATED: _ClassVar[MessageQueryType]

class AttachmentType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_ATTACHMENT: _ClassVar[AttachmentType]
    PICTURE: _ClassVar[AttachmentType]
    VOICE: _ClassVar[AttachmentType]

class AttachmentFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_FORMAT: _ClassVar[AttachmentFormat]
    AVIF: _ClassVar[AttachmentFormat]
    OPUS: _ClassVar[AttachmentFormat]

class AttachmentQuality(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    UNKNOWN_QUALITY: _ClassVar[AttachmentQuality]
    SATELLITE_PREVIEW: _ClassVar[AttachmentQuality]
    SATELLITE_STANDARD: _ClassVar[AttachmentQuality]
    INTERNET_STANDARD: _ClassVar[AttachmentQuality]
    WEARABLE_STANDARD: _ClassVar[AttachmentQuality]
CASUAL: TextMessageType
EMERGENCY: TextMessageType
CASUAL_MAPSHARE_SUFFIX: TextMessageType
CASUAL_REFERENCE_POINT: TextMessageType
INFO: TextMessageType
POST: GroupType
GROUP: GroupType
UNKNOWN_INFO_TYPE: InfoType
EMERGENCY_CONFIRMED: InfoType
EMERGENCY_CANCELED: InfoType
SAR_CONTACT_ADDED_SOS_ONLY: InfoType
SAR_CONTACT_REMOVED: InfoType
SAR_CONTACT_REMOVED_SOS_ONLY: InfoType
EMERGENCY_NOT_AVAILABLE: EmergencySessionStatus
EMERGENCY_OFF: EmergencySessionStatus
EMERGENCY_DECLARED: EmergencySessionStatus
EMERGENCY_CONFIRMED_STATUS: EmergencySessionStatus
EMERGENCY_ATTEMPTING_TO_CANCEL: EmergencySessionStatus
EMERGENCY_CANCELED_STATUS: EmergencySessionStatus
ACTIVATION_UNKNOWN: ActivationStatus
ACTIVATION_INACTIVE: ActivationStatus
ACTIVATION_ACTIVE: ActivationStatus
ACTIVATION_ACTIVE_BYPASSED: ActivationStatus
ACTIVATION_SUSPENDED: ActivationStatus
ACTIVATION_ACTIVE_SOS_ONLY: ActivationStatus
UNKNOWN_TRANSPORT_TYPE: TransportType
TRANSPORT_SBD: TransportType
TRANSPORT_IMT: TransportType
TRANSPORT_NTN: TransportType
TRANSPORT_LTE: TransportType
TRANSPORT_PHONE: TransportType
TRANSPORT_WIFI: TransportType
MAILBOX_CHECKING: MailboxCheckStatus
MAILBOX_NOT_CHECKING: MailboxCheckStatus
ALL_MESSAGES: MessageQueryType
READ_STATUS_UPDATED: MessageQueryType
UNKNOWN_ATTACHMENT: AttachmentType
PICTURE: AttachmentType
VOICE: AttachmentType
UNKNOWN_FORMAT: AttachmentFormat
AVIF: AttachmentFormat
OPUS: AttachmentFormat
UNKNOWN_QUALITY: AttachmentQuality
SATELLITE_PREVIEW: AttachmentQuality
SATELLITE_STANDARD: AttachmentQuality
INTERNET_STANDARD: AttachmentQuality
WEARABLE_STANDARD: AttachmentQuality
MESSAGING_CONFIG_FIELD_NUMBER: _ClassVar[int]
messaging_config: _descriptor.FieldDescriptor
MESSAGING_STATUS_FIELD_NUMBER: _ClassVar[int]
messaging_status: _descriptor.FieldDescriptor
MESSAGING_REF_FIELD_NUMBER: _ClassVar[int]
messaging_ref: _descriptor.FieldDescriptor
MESSAGING_DATA_FIELD_NUMBER: _ClassVar[int]
messaging_data: _descriptor.FieldDescriptor

class AttachmentFile(_message.Message):
    __slots__ = ("format", "quality", "uuid", "size")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    UUID_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    format: AttachmentFormat
    quality: AttachmentQuality
    uuid: _gdi_data_types_pb2.UUID
    size: int
    def __init__(self, format: _Optional[_Union[AttachmentFormat, str]] = ..., quality: _Optional[_Union[AttachmentQuality, str]] = ..., uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., size: _Optional[int] = ...) -> None: ...

class Attachment(_message.Message):
    __slots__ = ("type", "uuid", "files")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    UUID_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    type: AttachmentType
    uuid: _gdi_data_types_pb2.UUID
    files: _containers.RepeatedCompositeFieldContainer[AttachmentFile]
    def __init__(self, type: _Optional[_Union[AttachmentType, str]] = ..., uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., files: _Optional[_Iterable[_Union[AttachmentFile, _Mapping]]] = ...) -> None: ...

class ExtraText(_message.Message):
    __slots__ = ("type", "text")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    type: int
    text: str
    def __init__(self, type: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class TextMessage(_message.Message):
    __slots__ = ("type", "emergency_session_uuid", "addresses", "special_addresses", "text", "create_time", "gps_fix", "location", "altitude", "course", "speed", "modified_time", "supply_location", "unresolved_addresses", "received_time", "group_type", "sender_address", "unresolved_sender_address", "exclusive_address", "attachment", "extra_text", "group_index", "fragment_index", "info_type", "sent_time")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    GPS_FIX_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    COURSE_FIELD_NUMBER: _ClassVar[int]
    SPEED_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    SUPPLY_LOCATION_FIELD_NUMBER: _ClassVar[int]
    UNRESOLVED_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_TIME_FIELD_NUMBER: _ClassVar[int]
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    SENDER_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    UNRESOLVED_SENDER_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    EXCLUSIVE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    EXTRA_TEXT_FIELD_NUMBER: _ClassVar[int]
    GROUP_INDEX_FIELD_NUMBER: _ClassVar[int]
    FRAGMENT_INDEX_FIELD_NUMBER: _ClassVar[int]
    INFO_TYPE_FIELD_NUMBER: _ClassVar[int]
    SENT_TIME_FIELD_NUMBER: _ClassVar[int]
    type: TextMessageType
    emergency_session_uuid: _gdi_data_types_pb2.UUID
    addresses: _containers.RepeatedScalarFieldContainer[str]
    special_addresses: int
    text: str
    create_time: int
    gps_fix: _gdi_data_types_pb2.GpsFix
    location: _gdi_data_types_pb2.ScPoint
    altitude: float
    course: float
    speed: float
    modified_time: int
    supply_location: bool
    unresolved_addresses: _containers.RepeatedScalarFieldContainer[int]
    received_time: int
    group_type: GroupType
    sender_address: str
    unresolved_sender_address: int
    exclusive_address: int
    attachment: Attachment
    extra_text: _containers.RepeatedCompositeFieldContainer[ExtraText]
    group_index: int
    fragment_index: int
    info_type: InfoType
    sent_time: int
    def __init__(self, type: _Optional[_Union[TextMessageType, str]] = ..., emergency_session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., addresses: _Optional[_Iterable[str]] = ..., special_addresses: _Optional[int] = ..., text: _Optional[str] = ..., create_time: _Optional[int] = ..., gps_fix: _Optional[_Union[_gdi_data_types_pb2.GpsFix, str]] = ..., location: _Optional[_Union[_gdi_data_types_pb2.ScPoint, _Mapping]] = ..., altitude: _Optional[float] = ..., course: _Optional[float] = ..., speed: _Optional[float] = ..., modified_time: _Optional[int] = ..., supply_location: _Optional[bool] = ..., unresolved_addresses: _Optional[_Iterable[int]] = ..., received_time: _Optional[int] = ..., group_type: _Optional[_Union[GroupType, str]] = ..., sender_address: _Optional[str] = ..., unresolved_sender_address: _Optional[int] = ..., exclusive_address: _Optional[int] = ..., attachment: _Optional[_Union[Attachment, _Mapping]] = ..., extra_text: _Optional[_Iterable[_Union[ExtraText, _Mapping]]] = ..., group_index: _Optional[int] = ..., fragment_index: _Optional[int] = ..., info_type: _Optional[_Union[InfoType, str]] = ..., sent_time: _Optional[int] = ...) -> None: ...

class BinaryMessage(_message.Message):
    __slots__ = ("type", "binary_data", "create_time", "modified_time", "received_time", "sent_time")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    BINARY_DATA_FIELD_NUMBER: _ClassVar[int]
    CREATE_TIME_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_TIME_FIELD_NUMBER: _ClassVar[int]
    SENT_TIME_FIELD_NUMBER: _ClassVar[int]
    type: int
    binary_data: bytes
    create_time: int
    modified_time: int
    received_time: int
    sent_time: int
    def __init__(self, type: _Optional[int] = ..., binary_data: _Optional[bytes] = ..., create_time: _Optional[int] = ..., modified_time: _Optional[int] = ..., received_time: _Optional[int] = ..., sent_time: _Optional[int] = ...) -> None: ...

class Message(_message.Message):
    __slots__ = ("uuid", "received", "status", "text_mesg", "binary_mesg", "preset_mesg_id", "mtmsn", "mediums", "encrypted", "is_ota_uuid", "unit_id")
    UUID_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TEXT_MESG_FIELD_NUMBER: _ClassVar[int]
    BINARY_MESG_FIELD_NUMBER: _ClassVar[int]
    PRESET_MESG_ID_FIELD_NUMBER: _ClassVar[int]
    MTMSN_FIELD_NUMBER: _ClassVar[int]
    MEDIUMS_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_FIELD_NUMBER: _ClassVar[int]
    IS_OTA_UUID_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    received: bool
    status: int
    text_mesg: TextMessage
    binary_mesg: BinaryMessage
    preset_mesg_id: int
    mtmsn: int
    mediums: int
    encrypted: bool
    is_ota_uuid: bool
    unit_id: int
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., received: _Optional[bool] = ..., status: _Optional[int] = ..., text_mesg: _Optional[_Union[TextMessage, _Mapping]] = ..., binary_mesg: _Optional[_Union[BinaryMessage, _Mapping]] = ..., preset_mesg_id: _Optional[int] = ..., mtmsn: _Optional[int] = ..., mediums: _Optional[int] = ..., encrypted: _Optional[bool] = ..., is_ota_uuid: _Optional[bool] = ..., unit_id: _Optional[int] = ...) -> None: ...

class MessageMetadata(_message.Message):
    __slots__ = ("uuid", "received", "status", "has_location", "modified_time", "text_type", "binary_type", "mtmsn", "mediums", "encrypted", "attachment", "is_ota_uuid", "unit_id", "sent_time")
    UUID_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    HAS_LOCATION_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    TEXT_TYPE_FIELD_NUMBER: _ClassVar[int]
    BINARY_TYPE_FIELD_NUMBER: _ClassVar[int]
    MTMSN_FIELD_NUMBER: _ClassVar[int]
    MEDIUMS_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    IS_OTA_UUID_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    SENT_TIME_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    received: bool
    status: int
    has_location: bool
    modified_time: int
    text_type: TextMessageType
    binary_type: int
    mtmsn: int
    mediums: int
    encrypted: bool
    attachment: Attachment
    is_ota_uuid: bool
    unit_id: int
    sent_time: int
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., received: _Optional[bool] = ..., status: _Optional[int] = ..., has_location: _Optional[bool] = ..., modified_time: _Optional[int] = ..., text_type: _Optional[_Union[TextMessageType, str]] = ..., binary_type: _Optional[int] = ..., mtmsn: _Optional[int] = ..., mediums: _Optional[int] = ..., encrypted: _Optional[bool] = ..., attachment: _Optional[_Union[Attachment, _Mapping]] = ..., is_ota_uuid: _Optional[bool] = ..., unit_id: _Optional[int] = ..., sent_time: _Optional[int] = ...) -> None: ...

class SarContact(_message.Message):
    __slots__ = ("address",)
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    address: str
    def __init__(self, address: _Optional[str] = ...) -> None: ...

class EmergencySession(_message.Message):
    __slots__ = ("status", "session_uuid", "sar_contacts")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    SAR_CONTACTS_FIELD_NUMBER: _ClassVar[int]
    status: EmergencySessionStatus
    session_uuid: _gdi_data_types_pb2.UUID
    sar_contacts: _containers.RepeatedCompositeFieldContainer[SarContact]
    def __init__(self, status: _Optional[_Union[EmergencySessionStatus, str]] = ..., session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., sar_contacts: _Optional[_Iterable[_Union[SarContact, _Mapping]]] = ...) -> None: ...

class Capabilities(_message.Message):
    __slots__ = ("inreach_capabilities", "messaging_capabilities", "address_capabilities", "special_address_capabilities", "max_casual_mesg_size", "max_emergency_mesg_size", "max_binary_mesg_size", "min_iris_support_version", "max_iris_support_version", "addresses_size_allowance", "exclusive_address_capabilities", "max_casual_addresses_size", "iris_service_capabilities", "endpoint_type")
    INREACH_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    MESSAGING_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_ADDRESS_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    MAX_CASUAL_MESG_SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_EMERGENCY_MESG_SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_BINARY_MESG_SIZE_FIELD_NUMBER: _ClassVar[int]
    MIN_IRIS_SUPPORT_VERSION_FIELD_NUMBER: _ClassVar[int]
    MAX_IRIS_SUPPORT_VERSION_FIELD_NUMBER: _ClassVar[int]
    ADDRESSES_SIZE_ALLOWANCE_FIELD_NUMBER: _ClassVar[int]
    EXCLUSIVE_ADDRESS_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    MAX_CASUAL_ADDRESSES_SIZE_FIELD_NUMBER: _ClassVar[int]
    IRIS_SERVICE_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    ENDPOINT_TYPE_FIELD_NUMBER: _ClassVar[int]
    inreach_capabilities: int
    messaging_capabilities: int
    address_capabilities: int
    special_address_capabilities: int
    max_casual_mesg_size: int
    max_emergency_mesg_size: int
    max_binary_mesg_size: int
    min_iris_support_version: int
    max_iris_support_version: int
    addresses_size_allowance: int
    exclusive_address_capabilities: int
    max_casual_addresses_size: int
    iris_service_capabilities: int
    endpoint_type: int
    def __init__(self, inreach_capabilities: _Optional[int] = ..., messaging_capabilities: _Optional[int] = ..., address_capabilities: _Optional[int] = ..., special_address_capabilities: _Optional[int] = ..., max_casual_mesg_size: _Optional[int] = ..., max_emergency_mesg_size: _Optional[int] = ..., max_binary_mesg_size: _Optional[int] = ..., min_iris_support_version: _Optional[int] = ..., max_iris_support_version: _Optional[int] = ..., addresses_size_allowance: _Optional[int] = ..., exclusive_address_capabilities: _Optional[int] = ..., max_casual_addresses_size: _Optional[int] = ..., iris_service_capabilities: _Optional[int] = ..., endpoint_type: _Optional[int] = ...) -> None: ...

class CapabilitiesRequest(_message.Message):
    __slots__ = ("capabilities",)
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    capabilities: Capabilities
    def __init__(self, capabilities: _Optional[_Union[Capabilities, _Mapping]] = ...) -> None: ...

class CapabilitiesResponse(_message.Message):
    __slots__ = ("capabilities",)
    CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    capabilities: Capabilities
    def __init__(self, capabilities: _Optional[_Union[Capabilities, _Mapping]] = ...) -> None: ...

class MessagingStatusRequest(_message.Message):
    __slots__ = ("friendly_name", "hermes_instance_id", "iris_instance_id", "inreach_imei", "unit_id", "phone_number", "locale")
    FRIENDLY_NAME_FIELD_NUMBER: _ClassVar[int]
    HERMES_INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    IRIS_INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    INREACH_IMEI_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    LOCALE_FIELD_NUMBER: _ClassVar[int]
    friendly_name: str
    hermes_instance_id: _gdi_data_types_pb2.UUID
    iris_instance_id: _gdi_data_types_pb2.UUID
    inreach_imei: str
    unit_id: int
    phone_number: str
    locale: _gdi_data_types_pb2.Locale
    def __init__(self, friendly_name: _Optional[str] = ..., hermes_instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., iris_instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., inreach_imei: _Optional[str] = ..., unit_id: _Optional[int] = ..., phone_number: _Optional[str] = ..., locale: _Optional[_Union[_gdi_data_types_pb2.Locale, _Mapping]] = ...) -> None: ...

class ProductVersion(_message.Message):
    __slots__ = ("major", "minor", "subminor")
    MAJOR_FIELD_NUMBER: _ClassVar[int]
    MINOR_FIELD_NUMBER: _ClassVar[int]
    SUBMINOR_FIELD_NUMBER: _ClassVar[int]
    major: int
    minor: int
    subminor: int
    def __init__(self, major: _Optional[int] = ..., minor: _Optional[int] = ..., subminor: _Optional[int] = ...) -> None: ...

class MessagingStatusResponse(_message.Message):
    __slots__ = ("messaging_status", "mailbox_check_status", "last_mailbox_check", "emergency_session", "inreach_imei", "activation_status", "customer_uuid", "inreach_address", "protocol", "protocol_encryption_enabled", "phone_number", "hermes_instance_id", "iris_instance_id", "iris_environment", "iris_status", "transports", "friendly_name", "unit_id", "disabled_transports", "inreach_library_version", "inreach_product_version")
    MESSAGING_STATUS_FIELD_NUMBER: _ClassVar[int]
    MAILBOX_CHECK_STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_MAILBOX_CHECK_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_SESSION_FIELD_NUMBER: _ClassVar[int]
    INREACH_IMEI_FIELD_NUMBER: _ClassVar[int]
    ACTIVATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_UUID_FIELD_NUMBER: _ClassVar[int]
    INREACH_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_ENCRYPTION_ENABLED_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    HERMES_INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    IRIS_INSTANCE_ID_FIELD_NUMBER: _ClassVar[int]
    IRIS_ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    IRIS_STATUS_FIELD_NUMBER: _ClassVar[int]
    TRANSPORTS_FIELD_NUMBER: _ClassVar[int]
    FRIENDLY_NAME_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    DISABLED_TRANSPORTS_FIELD_NUMBER: _ClassVar[int]
    INREACH_LIBRARY_VERSION_FIELD_NUMBER: _ClassVar[int]
    INREACH_PRODUCT_VERSION_FIELD_NUMBER: _ClassVar[int]
    messaging_status: int
    mailbox_check_status: MailboxCheckStatus
    last_mailbox_check: int
    emergency_session: EmergencySession
    inreach_imei: str
    activation_status: ActivationStatus
    customer_uuid: _gdi_data_types_pb2.UUID
    inreach_address: str
    protocol: int
    protocol_encryption_enabled: bool
    phone_number: str
    hermes_instance_id: _gdi_data_types_pb2.UUID
    iris_instance_id: _gdi_data_types_pb2.UUID
    iris_environment: int
    iris_status: int
    transports: _containers.RepeatedScalarFieldContainer[TransportType]
    friendly_name: str
    unit_id: int
    disabled_transports: _containers.RepeatedScalarFieldContainer[TransportType]
    inreach_library_version: int
    inreach_product_version: ProductVersion
    def __init__(self, messaging_status: _Optional[int] = ..., mailbox_check_status: _Optional[_Union[MailboxCheckStatus, str]] = ..., last_mailbox_check: _Optional[int] = ..., emergency_session: _Optional[_Union[EmergencySession, _Mapping]] = ..., inreach_imei: _Optional[str] = ..., activation_status: _Optional[_Union[ActivationStatus, str]] = ..., customer_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., inreach_address: _Optional[str] = ..., protocol: _Optional[int] = ..., protocol_encryption_enabled: _Optional[bool] = ..., phone_number: _Optional[str] = ..., hermes_instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., iris_instance_id: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., iris_environment: _Optional[int] = ..., iris_status: _Optional[int] = ..., transports: _Optional[_Iterable[_Union[TransportType, str]]] = ..., friendly_name: _Optional[str] = ..., unit_id: _Optional[int] = ..., disabled_transports: _Optional[_Iterable[_Union[TransportType, str]]] = ..., inreach_library_version: _Optional[int] = ..., inreach_product_version: _Optional[_Union[ProductVersion, _Mapping]] = ...) -> None: ...

class MailboxCheckRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MailboxCheckResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class MessageSizeRequest(_message.Message):
    __slots__ = ("type", "addresses", "special_addresses", "text", "unresolved_addresses", "group_type", "exclusive_address", "attachment")
    TYPE_FIELD_NUMBER: _ClassVar[int]
    ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    SPECIAL_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    UNRESOLVED_ADDRESSES_FIELD_NUMBER: _ClassVar[int]
    GROUP_TYPE_FIELD_NUMBER: _ClassVar[int]
    EXCLUSIVE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    type: TextMessageType
    addresses: _containers.RepeatedScalarFieldContainer[str]
    special_addresses: int
    text: str
    unresolved_addresses: _containers.RepeatedScalarFieldContainer[int]
    group_type: GroupType
    exclusive_address: int
    attachment: Attachment
    def __init__(self, type: _Optional[_Union[TextMessageType, str]] = ..., addresses: _Optional[_Iterable[str]] = ..., special_addresses: _Optional[int] = ..., text: _Optional[str] = ..., unresolved_addresses: _Optional[_Iterable[int]] = ..., group_type: _Optional[_Union[GroupType, str]] = ..., exclusive_address: _Optional[int] = ..., attachment: _Optional[_Union[Attachment, _Mapping]] = ...) -> None: ...

class MessageSizeResponse(_message.Message):
    __slots__ = ("status", "max_size", "size", "max_attachment_size", "max_addresses_size", "addresses_size")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    MAX_SIZE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_ATTACHMENT_SIZE_FIELD_NUMBER: _ClassVar[int]
    MAX_ADDRESSES_SIZE_FIELD_NUMBER: _ClassVar[int]
    ADDRESSES_SIZE_FIELD_NUMBER: _ClassVar[int]
    status: int
    max_size: int
    size: int
    max_attachment_size: int
    max_addresses_size: int
    addresses_size: int
    def __init__(self, status: _Optional[int] = ..., max_size: _Optional[int] = ..., size: _Optional[int] = ..., max_attachment_size: _Optional[int] = ..., max_addresses_size: _Optional[int] = ..., addresses_size: _Optional[int] = ...) -> None: ...

class SendMessageRequest(_message.Message):
    __slots__ = ("message",)
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    message: Message
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class SendMessageResponse(_message.Message):
    __slots__ = ("status", "uuid")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    UUID_FIELD_NUMBER: _ClassVar[int]
    status: int
    uuid: _gdi_data_types_pb2.UUID
    def __init__(self, status: _Optional[int] = ..., uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class DeleteMessageRequest(_message.Message):
    __slots__ = ("uuid",)
    UUID_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class DeleteMessageResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class SendEmergencyMessageRequest(_message.Message):
    __slots__ = ("uuid", "text_mesg", "app_info", "declare")
    UUID_FIELD_NUMBER: _ClassVar[int]
    TEXT_MESG_FIELD_NUMBER: _ClassVar[int]
    APP_INFO_FIELD_NUMBER: _ClassVar[int]
    DECLARE_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    text_mesg: TextMessage
    app_info: str
    declare: bool
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., text_mesg: _Optional[_Union[TextMessage, _Mapping]] = ..., app_info: _Optional[str] = ..., declare: _Optional[bool] = ...) -> None: ...

class SendEmergencyMessageResponse(_message.Message):
    __slots__ = ("status", "uuid")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    UUID_FIELD_NUMBER: _ClassVar[int]
    status: int
    uuid: _gdi_data_types_pb2.UUID
    def __init__(self, status: _Optional[int] = ..., uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class CancelEmergencyMessagingRequest(_message.Message):
    __slots__ = ("session_uuid",)
    SESSION_UUID_FIELD_NUMBER: _ClassVar[int]
    session_uuid: _gdi_data_types_pb2.UUID
    def __init__(self, session_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ...) -> None: ...

class CancelEmergencyMessagingResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class MessagingSubscribeRequest(_message.Message):
    __slots__ = ("want_mailbox_check_status", "want_message_status", "want_message_received", "want_emergency_message_status", "want_activation_status", "want_attachment_transfer", "want_activation_step", "want_plan_info", "want_delete_all", "want_messaging_status", "want_plan_change", "want_plan_price_info")
    WANT_MAILBOX_CHECK_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_MESSAGE_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_MESSAGE_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    WANT_EMERGENCY_MESSAGE_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_ACTIVATION_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_ATTACHMENT_TRANSFER_FIELD_NUMBER: _ClassVar[int]
    WANT_ACTIVATION_STEP_FIELD_NUMBER: _ClassVar[int]
    WANT_PLAN_INFO_FIELD_NUMBER: _ClassVar[int]
    WANT_DELETE_ALL_FIELD_NUMBER: _ClassVar[int]
    WANT_MESSAGING_STATUS_FIELD_NUMBER: _ClassVar[int]
    WANT_PLAN_CHANGE_FIELD_NUMBER: _ClassVar[int]
    WANT_PLAN_PRICE_INFO_FIELD_NUMBER: _ClassVar[int]
    want_mailbox_check_status: bool
    want_message_status: bool
    want_message_received: bool
    want_emergency_message_status: bool
    want_activation_status: bool
    want_attachment_transfer: bool
    want_activation_step: bool
    want_plan_info: bool
    want_delete_all: bool
    want_messaging_status: bool
    want_plan_change: bool
    want_plan_price_info: bool
    def __init__(self, want_mailbox_check_status: _Optional[bool] = ..., want_message_status: _Optional[bool] = ..., want_message_received: _Optional[bool] = ..., want_emergency_message_status: _Optional[bool] = ..., want_activation_status: _Optional[bool] = ..., want_attachment_transfer: _Optional[bool] = ..., want_activation_step: _Optional[bool] = ..., want_plan_info: _Optional[bool] = ..., want_delete_all: _Optional[bool] = ..., want_messaging_status: _Optional[bool] = ..., want_plan_change: _Optional[bool] = ..., want_plan_price_info: _Optional[bool] = ...) -> None: ...

class MessagingSubscribeResponse(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: int
    def __init__(self, status: _Optional[int] = ...) -> None: ...

class MailboxCheckStatusNotification(_message.Message):
    __slots__ = ("status", "last_mailbox_check")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_MAILBOX_CHECK_FIELD_NUMBER: _ClassVar[int]
    status: MailboxCheckStatus
    last_mailbox_check: int
    def __init__(self, status: _Optional[_Union[MailboxCheckStatus, str]] = ..., last_mailbox_check: _Optional[int] = ...) -> None: ...

class MessageStatusNotification(_message.Message):
    __slots__ = ("uuid", "status", "gps_fix", "location", "altitude", "course", "speed", "mediums", "modified_time", "encrypted", "attachment", "unit_id", "sent_time")
    UUID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    GPS_FIX_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_FIELD_NUMBER: _ClassVar[int]
    COURSE_FIELD_NUMBER: _ClassVar[int]
    SPEED_FIELD_NUMBER: _ClassVar[int]
    MEDIUMS_FIELD_NUMBER: _ClassVar[int]
    MODIFIED_TIME_FIELD_NUMBER: _ClassVar[int]
    ENCRYPTED_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    SENT_TIME_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    status: int
    gps_fix: _gdi_data_types_pb2.GpsFix
    location: _gdi_data_types_pb2.ScPoint
    altitude: float
    course: float
    speed: float
    mediums: int
    modified_time: int
    encrypted: bool
    attachment: Attachment
    unit_id: int
    sent_time: int
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., status: _Optional[int] = ..., gps_fix: _Optional[_Union[_gdi_data_types_pb2.GpsFix, str]] = ..., location: _Optional[_Union[_gdi_data_types_pb2.ScPoint, _Mapping]] = ..., altitude: _Optional[float] = ..., course: _Optional[float] = ..., speed: _Optional[float] = ..., mediums: _Optional[int] = ..., modified_time: _Optional[int] = ..., encrypted: _Optional[bool] = ..., attachment: _Optional[_Union[Attachment, _Mapping]] = ..., unit_id: _Optional[int] = ..., sent_time: _Optional[int] = ...) -> None: ...

class MessageReceivedNotification(_message.Message):
    __slots__ = ("mesg",)
    MESG_FIELD_NUMBER: _ClassVar[int]
    mesg: Message
    def __init__(self, mesg: _Optional[_Union[Message, _Mapping]] = ...) -> None: ...

class EmergencyMessagingStatusNotification(_message.Message):
    __slots__ = ("session",)
    SESSION_FIELD_NUMBER: _ClassVar[int]
    session: EmergencySession
    def __init__(self, session: _Optional[_Union[EmergencySession, _Mapping]] = ...) -> None: ...

class PlanInfo(_message.Message):
    __slots__ = ("time", "plan_change_time", "plan_id", "plan_name", "customer_uuid", "billing_day_of_month", "byte_based", "tracking_interval_sec_free", "text_message_limit", "preset_limit", "track_point_limit", "media_limit", "unreliable_emergency_service")
    TIME_FIELD_NUMBER: _ClassVar[int]
    PLAN_CHANGE_TIME_FIELD_NUMBER: _ClassVar[int]
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_UUID_FIELD_NUMBER: _ClassVar[int]
    BILLING_DAY_OF_MONTH_FIELD_NUMBER: _ClassVar[int]
    BYTE_BASED_FIELD_NUMBER: _ClassVar[int]
    TRACKING_INTERVAL_SEC_FREE_FIELD_NUMBER: _ClassVar[int]
    TEXT_MESSAGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    PRESET_LIMIT_FIELD_NUMBER: _ClassVar[int]
    TRACK_POINT_LIMIT_FIELD_NUMBER: _ClassVar[int]
    MEDIA_LIMIT_FIELD_NUMBER: _ClassVar[int]
    UNRELIABLE_EMERGENCY_SERVICE_FIELD_NUMBER: _ClassVar[int]
    time: int
    plan_change_time: int
    plan_id: int
    plan_name: str
    customer_uuid: _gdi_data_types_pb2.UUID
    billing_day_of_month: int
    byte_based: bool
    tracking_interval_sec_free: int
    text_message_limit: int
    preset_limit: int
    track_point_limit: int
    media_limit: int
    unreliable_emergency_service: bool
    def __init__(self, time: _Optional[int] = ..., plan_change_time: _Optional[int] = ..., plan_id: _Optional[int] = ..., plan_name: _Optional[str] = ..., customer_uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., billing_day_of_month: _Optional[int] = ..., byte_based: _Optional[bool] = ..., tracking_interval_sec_free: _Optional[int] = ..., text_message_limit: _Optional[int] = ..., preset_limit: _Optional[int] = ..., track_point_limit: _Optional[int] = ..., media_limit: _Optional[int] = ..., unreliable_emergency_service: _Optional[bool] = ...) -> None: ...

class DataUsage(_message.Message):
    __slots__ = ("time", "bytes_used", "text_messages_used", "presets_used", "track_points_used", "media_messages_used")
    TIME_FIELD_NUMBER: _ClassVar[int]
    BYTES_USED_FIELD_NUMBER: _ClassVar[int]
    TEXT_MESSAGES_USED_FIELD_NUMBER: _ClassVar[int]
    PRESETS_USED_FIELD_NUMBER: _ClassVar[int]
    TRACK_POINTS_USED_FIELD_NUMBER: _ClassVar[int]
    MEDIA_MESSAGES_USED_FIELD_NUMBER: _ClassVar[int]
    time: int
    bytes_used: int
    text_messages_used: int
    presets_used: int
    track_points_used: int
    media_messages_used: int
    def __init__(self, time: _Optional[int] = ..., bytes_used: _Optional[int] = ..., text_messages_used: _Optional[int] = ..., presets_used: _Optional[int] = ..., track_points_used: _Optional[int] = ..., media_messages_used: _Optional[int] = ...) -> None: ...

class PlanInfoRequest(_message.Message):
    __slots__ = ("include_data_usage",)
    INCLUDE_DATA_USAGE_FIELD_NUMBER: _ClassVar[int]
    include_data_usage: bool
    def __init__(self, include_data_usage: _Optional[bool] = ...) -> None: ...

class PlanInfoResponse(_message.Message):
    __slots__ = ("status", "plan_info", "plan_change_info", "data_usage", "prior_plan_info", "monthly_plan_change_time")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PLAN_INFO_FIELD_NUMBER: _ClassVar[int]
    PLAN_CHANGE_INFO_FIELD_NUMBER: _ClassVar[int]
    DATA_USAGE_FIELD_NUMBER: _ClassVar[int]
    PRIOR_PLAN_INFO_FIELD_NUMBER: _ClassVar[int]
    MONTHLY_PLAN_CHANGE_TIME_FIELD_NUMBER: _ClassVar[int]
    status: int
    plan_info: PlanInfo
    plan_change_info: PlanInfo
    data_usage: DataUsage
    prior_plan_info: PlanInfo
    monthly_plan_change_time: int
    def __init__(self, status: _Optional[int] = ..., plan_info: _Optional[_Union[PlanInfo, _Mapping]] = ..., plan_change_info: _Optional[_Union[PlanInfo, _Mapping]] = ..., data_usage: _Optional[_Union[DataUsage, _Mapping]] = ..., prior_plan_info: _Optional[_Union[PlanInfo, _Mapping]] = ..., monthly_plan_change_time: _Optional[int] = ...) -> None: ...

class ResendEmergencyMessageRequest(_message.Message):
    __slots__ = ("uuid", "app_info", "declare")
    UUID_FIELD_NUMBER: _ClassVar[int]
    APP_INFO_FIELD_NUMBER: _ClassVar[int]
    DECLARE_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    app_info: str
    declare: bool
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., app_info: _Optional[str] = ..., declare: _Optional[bool] = ...) -> None: ...

class InReachMessagingService(_message.Message):
    __slots__ = ("capabilities_request", "capabilities_response", "messaging_status_request", "messaging_status_response", "mailbox_check_request", "mailbox_check_response", "message_size_request", "message_size_response", "send_message_request", "send_message_response", "delete_message_request", "delete_message_response", "send_emergency_message_request", "send_emergency_message_response", "cancel_emergency_messaging_request", "cancel_emergency_messaging_response", "messaging_subscribe_request", "messaging_subscribe_response", "mailbox_check_status_notification", "message_status_notification", "message_received_notification", "emergency_messaging_status_notification", "resend_emergency_message_request", "plan_info_request", "plan_info_response")
    CAPABILITIES_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CAPABILITIES_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    MESSAGING_STATUS_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MESSAGING_STATUS_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    MAILBOX_CHECK_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MAILBOX_CHECK_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_SIZE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_SIZE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SEND_MESSAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SEND_MESSAGE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    DELETE_MESSAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    DELETE_MESSAGE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    SEND_EMERGENCY_MESSAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SEND_EMERGENCY_MESSAGE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    CANCEL_EMERGENCY_MESSAGING_REQUEST_FIELD_NUMBER: _ClassVar[int]
    CANCEL_EMERGENCY_MESSAGING_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    MESSAGING_SUBSCRIBE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    MESSAGING_SUBSCRIBE_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    MAILBOX_CHECK_STATUS_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_STATUS_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_RECEIVED_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    EMERGENCY_MESSAGING_STATUS_NOTIFICATION_FIELD_NUMBER: _ClassVar[int]
    RESEND_EMERGENCY_MESSAGE_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PLAN_INFO_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PLAN_INFO_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    capabilities_request: CapabilitiesRequest
    capabilities_response: CapabilitiesResponse
    messaging_status_request: MessagingStatusRequest
    messaging_status_response: MessagingStatusResponse
    mailbox_check_request: MailboxCheckRequest
    mailbox_check_response: MailboxCheckResponse
    message_size_request: MessageSizeRequest
    message_size_response: MessageSizeResponse
    send_message_request: SendMessageRequest
    send_message_response: SendMessageResponse
    delete_message_request: DeleteMessageRequest
    delete_message_response: DeleteMessageResponse
    send_emergency_message_request: SendEmergencyMessageRequest
    send_emergency_message_response: SendEmergencyMessageResponse
    cancel_emergency_messaging_request: CancelEmergencyMessagingRequest
    cancel_emergency_messaging_response: CancelEmergencyMessagingResponse
    messaging_subscribe_request: MessagingSubscribeRequest
    messaging_subscribe_response: MessagingSubscribeResponse
    mailbox_check_status_notification: MailboxCheckStatusNotification
    message_status_notification: MessageStatusNotification
    message_received_notification: MessageReceivedNotification
    emergency_messaging_status_notification: EmergencyMessagingStatusNotification
    resend_emergency_message_request: ResendEmergencyMessageRequest
    plan_info_request: PlanInfoRequest
    plan_info_response: PlanInfoResponse
    def __init__(self, capabilities_request: _Optional[_Union[CapabilitiesRequest, _Mapping]] = ..., capabilities_response: _Optional[_Union[CapabilitiesResponse, _Mapping]] = ..., messaging_status_request: _Optional[_Union[MessagingStatusRequest, _Mapping]] = ..., messaging_status_response: _Optional[_Union[MessagingStatusResponse, _Mapping]] = ..., mailbox_check_request: _Optional[_Union[MailboxCheckRequest, _Mapping]] = ..., mailbox_check_response: _Optional[_Union[MailboxCheckResponse, _Mapping]] = ..., message_size_request: _Optional[_Union[MessageSizeRequest, _Mapping]] = ..., message_size_response: _Optional[_Union[MessageSizeResponse, _Mapping]] = ..., send_message_request: _Optional[_Union[SendMessageRequest, _Mapping]] = ..., send_message_response: _Optional[_Union[SendMessageResponse, _Mapping]] = ..., delete_message_request: _Optional[_Union[DeleteMessageRequest, _Mapping]] = ..., delete_message_response: _Optional[_Union[DeleteMessageResponse, _Mapping]] = ..., send_emergency_message_request: _Optional[_Union[SendEmergencyMessageRequest, _Mapping]] = ..., send_emergency_message_response: _Optional[_Union[SendEmergencyMessageResponse, _Mapping]] = ..., cancel_emergency_messaging_request: _Optional[_Union[CancelEmergencyMessagingRequest, _Mapping]] = ..., cancel_emergency_messaging_response: _Optional[_Union[CancelEmergencyMessagingResponse, _Mapping]] = ..., messaging_subscribe_request: _Optional[_Union[MessagingSubscribeRequest, _Mapping]] = ..., messaging_subscribe_response: _Optional[_Union[MessagingSubscribeResponse, _Mapping]] = ..., mailbox_check_status_notification: _Optional[_Union[MailboxCheckStatusNotification, _Mapping]] = ..., message_status_notification: _Optional[_Union[MessageStatusNotification, _Mapping]] = ..., message_received_notification: _Optional[_Union[MessageReceivedNotification, _Mapping]] = ..., emergency_messaging_status_notification: _Optional[_Union[EmergencyMessagingStatusNotification, _Mapping]] = ..., resend_emergency_message_request: _Optional[_Union[ResendEmergencyMessageRequest, _Mapping]] = ..., plan_info_request: _Optional[_Union[PlanInfoRequest, _Mapping]] = ..., plan_info_response: _Optional[_Union[PlanInfoResponse, _Mapping]] = ...) -> None: ...

class MessageDateRange(_message.Message):
    __slots__ = ("messaging_capabilities", "date_begin", "date_end", "mesg_limit", "query_type")
    MESSAGING_CAPABILITIES_FIELD_NUMBER: _ClassVar[int]
    DATE_BEGIN_FIELD_NUMBER: _ClassVar[int]
    DATE_END_FIELD_NUMBER: _ClassVar[int]
    MESG_LIMIT_FIELD_NUMBER: _ClassVar[int]
    QUERY_TYPE_FIELD_NUMBER: _ClassVar[int]
    messaging_capabilities: int
    date_begin: int
    date_end: int
    mesg_limit: int
    query_type: MessageQueryType
    def __init__(self, messaging_capabilities: _Optional[int] = ..., date_begin: _Optional[int] = ..., date_end: _Optional[int] = ..., mesg_limit: _Optional[int] = ..., query_type: _Optional[_Union[MessageQueryType, str]] = ...) -> None: ...

class MessagingDataTypeConfig(_message.Message):
    __slots__ = ("mesg_date_range",)
    MESG_DATE_RANGE_FIELD_NUMBER: _ClassVar[int]
    mesg_date_range: MessageDateRange
    def __init__(self, mesg_date_range: _Optional[_Union[MessageDateRange, _Mapping]] = ...) -> None: ...

class MessagingDataTypeStatus(_message.Message):
    __slots__ = ("mesg_max_request_count", "mesg_metadata_max_request_count")
    MESG_MAX_REQUEST_COUNT_FIELD_NUMBER: _ClassVar[int]
    MESG_METADATA_MAX_REQUEST_COUNT_FIELD_NUMBER: _ClassVar[int]
    mesg_max_request_count: int
    mesg_metadata_max_request_count: int
    def __init__(self, mesg_max_request_count: _Optional[int] = ..., mesg_metadata_max_request_count: _Optional[int] = ...) -> None: ...

class MessageRequestDetail(_message.Message):
    __slots__ = ("uuid", "metadata_only")
    UUID_FIELD_NUMBER: _ClassVar[int]
    METADATA_ONLY_FIELD_NUMBER: _ClassVar[int]
    uuid: _gdi_data_types_pb2.UUID
    metadata_only: bool
    def __init__(self, uuid: _Optional[_Union[_gdi_data_types_pb2.UUID, _Mapping]] = ..., metadata_only: _Optional[bool] = ...) -> None: ...

class MessagingItemReference(_message.Message):
    __slots__ = ("request_detail", "mesg_metadata")
    REQUEST_DETAIL_FIELD_NUMBER: _ClassVar[int]
    MESG_METADATA_FIELD_NUMBER: _ClassVar[int]
    request_detail: MessageRequestDetail
    mesg_metadata: MessageMetadata
    def __init__(self, request_detail: _Optional[_Union[MessageRequestDetail, _Mapping]] = ..., mesg_metadata: _Optional[_Union[MessageMetadata, _Mapping]] = ...) -> None: ...

class MessagingItemData(_message.Message):
    __slots__ = ("mesg", "mesg_metadata")
    MESG_FIELD_NUMBER: _ClassVar[int]
    MESG_METADATA_FIELD_NUMBER: _ClassVar[int]
    mesg: Message
    mesg_metadata: MessageMetadata
    def __init__(self, mesg: _Optional[_Union[Message, _Mapping]] = ..., mesg_metadata: _Optional[_Union[MessageMetadata, _Mapping]] = ...) -> None: ...
