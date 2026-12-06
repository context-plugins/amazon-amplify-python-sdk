from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class BackendEnvironment(SdkBaseModel):
    backend_environment_arn: str = Field(alias="backendEnvironmentArn")
    """The Amazon Resource Name (ARN) for a backend environment that is part of an Amplify app."""

    environment_name: str = Field(alias="environmentName")
    """The name for a backend environment that is part of an Amplify app."""

    stack_name: Optional[str] = Field(default=UNSET, alias="stackName")
    """The AWS CloudFormation stack name of a backend environment."""

    deployment_artifacts: Optional[str] = Field(default=UNSET, alias="deploymentArtifacts")
    """The name of deployment artifacts."""

    create_time: RFC3339DateTime = Field(alias="createTime")
    """The creation date and time for a backend environment that is part of an Amplify app."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """The last updated date and time for a backend environment that is part of an Amplify app."""


class BackendEnvironmentDict(TypedDict):
    backend_environment_arn: str
    environment_name: str
    stack_name: NotRequired[str]
    deployment_artifacts: NotRequired[str]
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
