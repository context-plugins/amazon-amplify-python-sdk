from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDeploymentResult(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The job ID for this deployment. will supply to start deployment api."""

    file_upload_urls: dict[str, str] = Field(alias="fileUploadUrls")
    """When the fileMap argument is provided in the request, fileUploadUrls will contain a map of file names to upload
    URLs."""

    zip_upload_url: str = Field(alias="zipUploadUrl")
    """When the fileMap argument is not provided in the request, this zipUploadUrl is returned."""


class CreateDeploymentResultDict(TypedDict):
    job_id: NotRequired[str]
    file_upload_urls: dict[str, str]
    zip_upload_url: str
