from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class ListJobsResult(SdkBaseModel):
    job_summaries: list[JobSummary] = Field(alias="jobSummaries")
    """The result structure for the list job result request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If non-null the pagination token is returned in a result. Pass its value in another request
    to retrieve more entries."""


class ListJobsResultDict(TypedDict):
    job_summaries: list[JobSummaryDict]
    next_token: NotRequired[str]
