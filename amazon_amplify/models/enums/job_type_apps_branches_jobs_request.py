from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobTypeAppsBranchesJobsRequest(str, Enum):
    """Describes the type for the job. The job type RELEASE starts a new job with the latest change from the specified
    branch. This value is available only for apps that are connected to a repository. The job type RETRY retries an
    existing job. If the job type value is RETRY, the jobId is also required."""

    RELEASE = "RELEASE"
    RETRY = "RETRY"
    MANUAL = "MANUAL"
    WEB_HOOK = "WEB_HOOK"

    __str__ = str.__str__


JobTypeAppsBranchesJobsRequestOrStr: TypeAlias = Annotated[
    JobTypeAppsBranchesJobsRequest | str, open_enum_validator(JobTypeAppsBranchesJobsRequest)
]
