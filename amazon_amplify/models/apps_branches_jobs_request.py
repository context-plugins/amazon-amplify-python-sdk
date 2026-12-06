from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_type_apps_branches_jobs_request import JobTypeAppsBranchesJobsRequestOrStr


class AppsBranchesJobsRequest(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique ID for an existing job. This is required if the value of jobType is RETRY."""

    job_type: JobTypeAppsBranchesJobsRequestOrStr = Field(alias="jobType")
    """Describes the type for the job. The job type RELEASE starts a new job with the latest change from the specified
    branch. This value is available only for apps that are connected to a repository. The job type RETRY retries an
    existing job. If the job type value is RETRY, the jobId is also required."""

    job_reason: Optional[str] = Field(default=UNSET, alias="jobReason")
    """A descriptive reason for starting the job."""

    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The commit ID from a third-party repository provider for the job."""

    commit_message: Optional[str] = Field(default=UNSET, alias="commitMessage")
    """The commit message from a third-party repository provider for the job."""

    commit_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="commitTime")
    """The commit date and time for the job."""


class AppsBranchesJobsRequestDict(TypedDict):
    job_id: NotRequired[str]
    job_type: JobTypeAppsBranchesJobsRequestOrStr
    job_reason: NotRequired[str]
    commit_id: NotRequired[str]
    commit_message: NotRequired[str]
    commit_time: NotRequired[RFC3339DateTime]
