from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppsWebhooksRequest(SdkBaseModel):
    branch_name: str = Field(alias="branchName")
    """The name for a branch that is part of an Amplify app."""

    description: Optional[str] = UNSET
    """The description for a webhook."""


class AppsWebhooksRequestDict(TypedDict):
    branch_name: str
    description: NotRequired[str]
