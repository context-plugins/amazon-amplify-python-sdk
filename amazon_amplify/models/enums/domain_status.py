from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainStatus(str, Enum):
    """The current status of the domain association."""

    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    IN_PROGRESS = "IN_PROGRESS"
    AVAILABLE = "AVAILABLE"
    IMPORTING_CUSTOM_CERTIFICATE = "IMPORTING_CUSTOM_CERTIFICATE"
    PENDING_DEPLOYMENT = "PENDING_DEPLOYMENT"
    AWAITING_APP_CNAME = "AWAITING_APP_CNAME"
    FAILED = "FAILED"
    CREATING = "CREATING"
    REQUESTING_CERTIFICATE = "REQUESTING_CERTIFICATE"
    UPDATING = "UPDATING"

    __str__ = str.__str__


DomainStatusOrStr: TypeAlias = Annotated[DomainStatus | str, open_enum_validator(DomainStatus)]
