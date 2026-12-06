from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .backend import Backend, BackendDict
from .enums.stage_branch import StageBranchOrStr


class Branch(SdkBaseModel):
    branch_arn: str = Field(alias="branchArn")
    """The Amazon Resource Name (ARN) for a branch that is part of an Amplify app."""

    branch_name: str = Field(alias="branchName")
    """The name for the branch that is part of an Amplify app."""

    description: str
    """The description for the branch that is part of an Amplify app."""

    tags: Optional[dict[str, str]] = UNSET
    """The tag for the branch of an Amplify app."""

    stage: StageBranchOrStr
    """The current stage for the branch that is part of an Amplify app."""

    display_name: str = Field(alias="displayName")
    """The display name for the branch. This is used as the default domain prefix."""

    enable_notification: bool = Field(alias="enableNotification")
    """Enables notifications for a branch that is part of an Amplify app."""

    create_time: RFC3339DateTime = Field(alias="createTime")
    """A timestamp of when Amplify created the branch."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """A timestamp for the last updated time for a branch."""

    environment_variables: dict[str, str] = Field(alias="environmentVariables")
    """The environment variables specific to a branch of an Amplify app."""

    enable_auto_build: bool = Field(alias="enableAutoBuild")
    """Enables auto-building on push for a branch of an Amplify app."""

    enable_skew_protection: Optional[bool] = Field(default=UNSET, alias="enableSkewProtection")
    """Specifies whether the skew protection feature is enabled for the branch. Deployment skew protection is available
    to Amplify applications to eliminate version skew issues between client and servers in web applications. When you
    apply skew protection to a branch, you can ensure that your clients always interact with the correct version of
    server-side assets, regardless of when a deployment occurs. For more information about skew protection, see Skew
    protection for Amplify deployments in the Amplify User Guide."""

    custom_domains: list[str] = Field(alias="customDomains")
    """The custom domains for a branch of an Amplify app."""

    framework: str
    """The framework for a branch of an Amplify app."""

    active_job_id: str = Field(alias="activeJobId")
    """The ID of the active job for a branch of an Amplify app."""

    total_number_of_jobs: str = Field(alias="totalNumberOfJobs")
    """The total number of jobs that are part of an Amplify app."""

    enable_basic_auth: bool = Field(alias="enableBasicAuth")
    """Enables basic authorization for a branch of an Amplify app."""

    enable_performance_mode: Optional[bool] = Field(default=UNSET, alias="enablePerformanceMode")
    """Enables performance mode for the branch. Performance mode optimizes for faster hosting performance by keeping
    content cached at the edge for a longer interval. When performance mode is enabled, hosting configuration or code
    changes can take up to 10 minutes to roll out."""

    thumbnail_url: Optional[str] = Field(default=UNSET, alias="thumbnailUrl")
    """The thumbnail URL for the branch of an Amplify app."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The basic authorization credentials for a branch of an Amplify app. You must base64-encode the authorization
    credentials and provide them in the format user:password."""

    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """The build specification (build spec) content for the branch of an Amplify app."""

    ttl: str
    """The content Time to Live (TTL) for the website in seconds."""

    associated_resources: Optional[list[str]] = Field(default=UNSET, alias="associatedResources")
    """A list of custom resources that are linked to this branch."""

    enable_pull_request_preview: bool = Field(alias="enablePullRequestPreview")
    """Enables pull request previews for the branch."""

    pull_request_environment_name: Optional[str] = Field(default=UNSET, alias="pullRequestEnvironmentName")
    """The Amplify environment name for the pull request."""

    destination_branch: Optional[str] = Field(default=UNSET, alias="destinationBranch")
    """The destination branch if the branch is a pull request branch."""

    source_branch: Optional[str] = Field(default=UNSET, alias="sourceBranch")
    """The source branch if the branch is a pull request branch."""

    backend_environment_arn: Optional[str] = Field(default=UNSET, alias="backendEnvironmentArn")
    """The Amazon Resource Name (ARN) for a backend environment that is part of an Amplify app. This property is
    available to Amplify Gen 1 apps only. When you deploy an application with Amplify Gen 2, you provision the app's
    backend infrastructure using Typescript code."""

    backend: Optional[Backend] = UNSET
    compute_role_arn: Optional[str] = Field(default=UNSET, alias="computeRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role for a branch of an SSR app. The Compute role allows the Amplify
    Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions.
    For more information about the SSR Compute role, see Adding an SSR Compute role in the Amplify User Guide."""


class BranchDict(TypedDict):
    branch_arn: str
    branch_name: str
    description: str
    tags: NotRequired[dict[str, str]]
    stage: StageBranchOrStr
    display_name: str
    enable_notification: bool
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    environment_variables: dict[str, str]
    enable_auto_build: bool
    enable_skew_protection: NotRequired[bool]
    custom_domains: list[str]
    framework: str
    active_job_id: str
    total_number_of_jobs: str
    enable_basic_auth: bool
    enable_performance_mode: NotRequired[bool]
    thumbnail_url: NotRequired[str]
    basic_auth_credentials: NotRequired[str]
    build_spec: NotRequired[str]
    ttl: str
    associated_resources: NotRequired[list[str]]
    enable_pull_request_preview: bool
    pull_request_environment_name: NotRequired[str]
    destination_branch: NotRequired[str]
    source_branch: NotRequired[str]
    backend_environment_arn: NotRequired[str]
    backend: NotRequired[BackendDict]
    compute_role_arn: NotRequired[str]
