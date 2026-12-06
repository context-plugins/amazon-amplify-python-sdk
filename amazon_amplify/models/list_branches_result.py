from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branch import Branch, BranchDict


class ListBranchesResult(SdkBaseModel):
    branches: list[Branch]
    """A list of branches for an Amplify app."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to
    retrieve more entries."""


class ListBranchesResultDict(TypedDict):
    branches: list[BranchDict]
    next_token: NotRequired[str]
