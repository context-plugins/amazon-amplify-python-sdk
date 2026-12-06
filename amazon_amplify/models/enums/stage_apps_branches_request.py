from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StageAppsBranchesRequest(str, Enum):
    """Describes the current stage for the branch."""

    PRODUCTION = "PRODUCTION"
    BETA = "BETA"
    DEVELOPMENT = "DEVELOPMENT"
    EXPERIMENTAL = "EXPERIMENTAL"
    PULL_REQUEST = "PULL_REQUEST"

    __str__ = str.__str__


StageAppsBranchesRequestOrStr: TypeAlias = Annotated[
    StageAppsBranchesRequest | str, open_enum_validator(StageAppsBranchesRequest)
]
