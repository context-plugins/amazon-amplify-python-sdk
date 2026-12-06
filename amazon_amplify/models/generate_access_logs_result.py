from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GenerateAccessLogsResult(SdkBaseModel):
    log_url: Optional[str] = Field(default=UNSET, alias="logUrl")
    """The pre-signed URL for the requested access logs."""


class GenerateAccessLogsResultDict(TypedDict):
    log_url: NotRequired[str]
