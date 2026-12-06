from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProductionBranch(SdkBaseModel):
    last_deploy_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastDeployTime")
    """The last deploy time of the production branch."""

    status: Optional[str] = UNSET
    """The status of the production branch."""

    thumbnail_url: Optional[str] = Field(default=UNSET, alias="thumbnailUrl")
    """The thumbnail URL for the production branch."""

    branch_name: Optional[str] = Field(default=UNSET, alias="branchName")
    """The branch name for the production branch."""


class ProductionBranchDict(TypedDict):
    last_deploy_time: NotRequired[RFC3339DateTime]
    status: NotRequired[str]
    thumbnail_url: NotRequired[str]
    branch_name: NotRequired[str]
