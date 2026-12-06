from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppsBackendenvironmentsRequest(SdkBaseModel):
    environment_name: str = Field(alias="environmentName")
    """The name for the backend environment."""

    stack_name: Optional[str] = Field(default=UNSET, alias="stackName")
    """The AWS CloudFormation stack name of a backend environment."""

    deployment_artifacts: Optional[str] = Field(default=UNSET, alias="deploymentArtifacts")
    """The name of deployment artifacts."""


class AppsBackendenvironmentsRequestDict(TypedDict):
    environment_name: str
    stack_name: NotRequired[str]
    deployment_artifacts: NotRequired[str]
