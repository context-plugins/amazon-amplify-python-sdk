from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stage import StageOrStr


class AutoBranchCreationConfig(SdkBaseModel):
    stage: Optional[StageOrStr] = UNSET
    """Describes the current stage for the autocreated branch."""

    framework: Optional[str] = UNSET
    """The framework for the autocreated branch."""

    enable_auto_build: Optional[bool] = Field(default=UNSET, alias="enableAutoBuild")
    """Enables auto building for the autocreated branch."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """The environment variables for the autocreated branch."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The basic authorization credentials for the autocreated branch. You must base64-encode the authorization
    credentials and provide them in the format user:password."""

    enable_basic_auth: Optional[bool] = Field(default=UNSET, alias="enableBasicAuth")
    """Enables basic authorization for the autocreated branch."""

    enable_performance_mode: Optional[bool] = Field(default=UNSET, alias="enablePerformanceMode")
    """Enables performance mode for the branch. Performance mode optimizes for faster hosting performance by keeping
    content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code
    changes can take up to 10 minutes to roll out."""

    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """The build specification (build spec) for the autocreated branch."""

    enable_pull_request_preview: Optional[bool] = Field(default=UNSET, alias="enablePullRequestPreview")
    """Enables pull request previews for the autocreated branch."""

    pull_request_environment_name: Optional[str] = Field(default=UNSET, alias="pullRequestEnvironmentName")
    """The Amplify environment name for the pull request."""


class AutoBranchCreationConfigDict(TypedDict):
    stage: NotRequired[StageOrStr]
    framework: NotRequired[str]
    enable_auto_build: NotRequired[bool]
    environment_variables: NotRequired[dict[str, str]]
    basic_auth_credentials: NotRequired[str]
    enable_basic_auth: NotRequired[bool]
    enable_performance_mode: NotRequired[bool]
    build_spec: NotRequired[str]
    enable_pull_request_preview: NotRequired[bool]
    pull_request_environment_name: NotRequired[str]
