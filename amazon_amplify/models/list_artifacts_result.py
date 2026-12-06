from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact import Artifact, ArtifactDict


class ListArtifactsResult(SdkBaseModel):
    artifacts: list[Artifact]
    """A list of artifacts."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to
    retrieve more entries."""


class ListArtifactsResultDict(TypedDict):
    artifacts: list[ArtifactDict]
    next_token: NotRequired[str]
