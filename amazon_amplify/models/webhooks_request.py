from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WebhooksRequest(SdkBaseModel):
    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The name for a branch that is part of an Amplify app."""

    description: Optional[str] = UNSET
    """The description for a webhook."""


class WebhooksRequestDict(TypedDict):
    branch_name: NotRequired[str]
    description: NotRequired[str]
