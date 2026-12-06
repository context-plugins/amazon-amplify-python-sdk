from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class StartDeploymentResult(SdkBaseModel):
    job_summary: JobSummary = Field(alias="jobSummary")


class StartDeploymentResultDict(TypedDict):
    job_summary: JobSummaryDict
