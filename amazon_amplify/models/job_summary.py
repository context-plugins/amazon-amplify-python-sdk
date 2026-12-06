from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_type import JobTypeOrStr
from .enums.source_url_type import SourceUrlTypeOrStr
from .enums.status import StatusOrStr


class JobSummary(SdkBaseModel):
    job_arn: str = Field(alias="jobArn")
    """The Amazon Resource Name (ARN) for the job."""

    job_id: str = Field(alias="jobId")
    """The unique ID for the job."""

    commit_id: str = Field(alias="commitId")
    """The commit ID from a third-party repository provider for the job."""

    commit_message: str = Field(alias="commitMessage")
    """The commit message from a third-party repository provider for the job."""

    commit_time: RFC3339DateTime = Field(alias="commitTime")
    """The commit date and time for the job."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start date and time for the job."""

    status: StatusOrStr
    """The current status for the job."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The end date and time for the job."""

    job_type: JobTypeOrStr = Field(alias="jobType")
    """The type for the job. If the value is RELEASE, the job was manually released from its source by using the
    StartJob API. This value is available only for apps that are connected to a repository. If the value is RETRY, the
    job was manually retried using the StartJob API. If the value is WEB_HOOK, the job was automatically triggered by
    webhooks. If the value is MANUAL, the job is for a manually deployed app. Manually deployed apps are not connected
    to a Git repository."""

    source_url: Optional[str] = Field(default=UNSET, alias="sourceUrl")
    """The source URL for the files to deploy. The source URL can be either an HTTP GET URL that is publicly accessible
    and downloads a single .zip file, or an Amazon S3 bucket and prefix."""

    source_url_type: Optional[SourceUrlTypeOrStr] = Field(default=UNSET, alias="sourceUrlType")
    """The type of source specified by the sourceURL. If the value is ZIP, the source is a .zip file. If the value is
    BUCKET_PREFIX, the source is an Amazon S3 bucket and prefix. If no value is specified, the default is ZIP."""


class JobSummaryDict(TypedDict):
    job_arn: str
    job_id: str
    commit_id: str
    commit_message: str
    commit_time: RFC3339DateTime
    start_time: RFC3339DateTime
    status: StatusOrStr
    end_time: NotRequired[RFC3339DateTime]
    job_type: JobTypeOrStr
    source_url: NotRequired[str]
    source_url_type: NotRequired[SourceUrlTypeOrStr]
