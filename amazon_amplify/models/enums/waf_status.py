from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WafStatus(str, Enum):
    """The status of the process to associate or disassociate a web ACL to an Amplify app."""

    ASSOCIATING = "ASSOCIATING"
    ASSOCIATION_FAILED = "ASSOCIATION_FAILED"
    ASSOCIATION_SUCCESS = "ASSOCIATION_SUCCESS"
    DISASSOCIATING = "DISASSOCIATING"
    DISASSOCIATION_FAILED = "DISASSOCIATION_FAILED"

    __str__ = str.__str__


WafStatusOrStr: TypeAlias = Annotated[WafStatus | str, open_enum_validator(WafStatus)]
