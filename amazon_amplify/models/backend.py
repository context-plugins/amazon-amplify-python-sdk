from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Backend(SdkBaseModel):
    stack_arn: Optional[str] = Field(default=UNSET, alias="stackArn")
    """The Amazon Resource Name (ARN) for the CloudFormation stack."""


class BackendDict(TypedDict):
    stack_arn: NotRequired[str]
