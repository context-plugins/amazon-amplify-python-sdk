from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StageBranch(str, Enum):
    """The current stage for the branch that is part of an Amplify app."""

    PRODUCTION = "PRODUCTION"
    BETA = "BETA"
    DEVELOPMENT = "DEVELOPMENT"
    EXPERIMENTAL = "EXPERIMENTAL"
    PULL_REQUEST = "PULL_REQUEST"

    __str__ = str.__str__


StageBranchOrStr: TypeAlias = Annotated[StageBranch | str, open_enum_validator(StageBranch)]
