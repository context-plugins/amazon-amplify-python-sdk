from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Artifact(SdkBaseModel):
    artifact_file_name: str = Field(alias="artifactFileName")
    """The file name for the artifact."""

    artifact_id: str = Field(alias="artifactId")
    """The unique ID for the artifact."""


class ArtifactDict(TypedDict):
    artifact_file_name: str
    artifact_id: str
