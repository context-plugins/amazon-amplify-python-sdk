from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AppsAccesslogsRequest(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time at which the logs should start. The time range specified is inclusive of the start time."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time at which the logs should end. The time range specified is inclusive of the end time."""

    domain_name: str = Field(alias="domainName")
    """The name of the domain."""


class AppsAccesslogsRequestDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    domain_name: str
