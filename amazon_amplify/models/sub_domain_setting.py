from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubDomainSetting(SdkBaseModel):
    prefix: str
    """The prefix setting for the subdomain."""

    branch_name: str = Field(alias="branchName")
    """The branch name setting for the subdomain."""


class SubDomainSettingDict(TypedDict):
    prefix: str
    branch_name: str
