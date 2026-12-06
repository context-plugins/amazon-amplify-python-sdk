from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backend import Backend, BackendDict
from .enums.stage_apps_branches_request import StageAppsBranchesRequestOrStr


class AppsBranchesRequest(SdkBaseModel):
    branch_name: str = Field(alias="branchName")
    """The name for the branch."""

    description: Optional[str] = UNSET
    """The description for the branch."""

    stage: Optional[StageAppsBranchesRequestOrStr] = UNSET
    """Describes the current stage for the branch."""

    framework: Optional[str] = UNSET
    """The framework for the branch."""

    enable_notification: Optional[bool] = Field(default=UNSET, alias="enableNotification")
    """Enables notifications for the branch."""

    enable_auto_build: Optional[bool] = Field(default=UNSET, alias="enableAutoBuild")
    """Enables auto building for the branch."""

    enable_skew_protection: Optional[bool] = Field(default=UNSET, alias="enableSkewProtection")
    """Specifies whether the skew protection feature is enabled for the branch. Deployment skew protection is available
    to Amplify applications to eliminate version skew issues between client and servers in web applications. When you
    apply skew protection to a branch, you can ensure that your clients always interact with the correct version of
    server-side assets, regardless of when a deployment occurs. For more information about skew protection, see Skew
    protection for Amplify deployments in the Amplify User Guide."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """The environment variables for the branch."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The basic authorization credentials for the branch. You must base64-encode the authorization credentials and
    provide them in the format user:password."""

    enable_basic_auth: Optional[bool] = Field(default=UNSET, alias="enableBasicAuth")
    """Enables basic authorization for the branch."""

    enable_performance_mode: Optional[bool] = Field(default=UNSET, alias="enablePerformanceMode")
    """Enables performance mode for the branch. Performance mode optimizes for faster hosting performance by keeping
    content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code
    changes can take up to 10 minutes to roll out."""

    tags: Optional[dict[str, str]] = UNSET
    """The tag for the branch."""

    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """The build specification (build spec) for the branch."""

    ttl: Optional[str] = UNSET
    """The content Time To Live (TTL) for the website in seconds."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name for a branch. This is used as the default domain prefix."""

    enable_pull_request_preview: Optional[bool] = Field(default=UNSET, alias="enablePullRequestPreview")
    """Enables pull request previews for this branch."""

    pull_request_environment_name: Optional[str] = Field(default=UNSET, alias="pullRequestEnvironmentName")
    """The Amplify environment name for the pull request."""

    backend_environment_arn: Optional[str] = Field(default=UNSET, alias="backendEnvironmentArn")
    """The Amazon Resource Name (ARN) for a backend environment that is part of a Gen 1 Amplify app. This field is
    available to Amplify Gen 1 apps only where the backend is created using Amplify Studio or the Amplify command line
    interface (CLI)."""

    backend: Optional[Backend] = UNSET
    compute_role_arn: Optional[str] = Field(default=UNSET, alias="computeRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role to assign to a branch of an SSR app. The SSR Compute role allows
    the Amplify Hosting compute service to securely access specific Amazon Web Services resources based on the role's
    permissions. For more information about the SSR Compute role, see Adding an SSR Compute role in the Amplify User
    Guide."""


class AppsBranchesRequestDict(TypedDict):
    branch_name: str
    description: NotRequired[str]
    stage: NotRequired[StageAppsBranchesRequestOrStr]
    framework: NotRequired[str]
    enable_notification: NotRequired[bool]
    enable_auto_build: NotRequired[bool]
    enable_skew_protection: NotRequired[bool]
    environment_variables: NotRequired[dict[str, str]]
    basic_auth_credentials: NotRequired[str]
    enable_basic_auth: NotRequired[bool]
    enable_performance_mode: NotRequired[bool]
    tags: NotRequired[dict[str, str]]
    build_spec: NotRequired[str]
    ttl: NotRequired[str]
    display_name: NotRequired[str]
    enable_pull_request_preview: NotRequired[bool]
    pull_request_environment_name: NotRequired[str]
    backend_environment_arn: NotRequired[str]
    backend: NotRequired[BackendDict]
    compute_role_arn: NotRequired[str]
