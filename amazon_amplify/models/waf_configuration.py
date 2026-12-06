from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.waf_status import WafStatusOrStr


class WafConfiguration(SdkBaseModel):
    web_acl_arn: Optional[str] = Field(default=UNSET, alias="webAclArn")
    """The Amazon Resource Name (ARN) for the web ACL associated with an Amplify app."""

    waf_status: Optional[WafStatusOrStr] = Field(default=UNSET, alias="wafStatus")
    """The status of the process to associate or disassociate a web ACL to an Amplify app."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status of the Firewall configuration."""


class WafConfigurationDict(TypedDict):
    web_acl_arn: NotRequired[str]
    waf_status: NotRequired[WafStatusOrStr]
    status_reason: NotRequired[str]
