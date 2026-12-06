from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict
from .step import Step, StepDict


class Job(SdkBaseModel):
    summary: JobSummary
    steps: list[Step]
    """The execution steps for an execution job, for an Amplify app."""


class JobDict(TypedDict):
    summary: JobSummaryDict
    steps: list[StepDict]
