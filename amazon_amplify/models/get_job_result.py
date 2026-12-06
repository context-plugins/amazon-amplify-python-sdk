from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .job import Job, JobDict


class GetJobResult(SdkBaseModel):
    job: Job


class GetJobResultDict(TypedDict):
    job: JobDict
