from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetArtifactUrlResult(SdkBaseModel):
    artifact_id: str = Field(alias="artifactId")
    """The unique ID for an artifact."""

    artifact_url: str = Field(alias="artifactUrl")
    """The presigned URL for the artifact."""


class GetArtifactUrlResultDict(TypedDict):
    artifact_id: str
    artifact_url: str
