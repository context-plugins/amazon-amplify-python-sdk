from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_branch_creation_config import AutoBranchCreationConfig, AutoBranchCreationConfigDict
from .cache_config import CacheConfig, CacheConfigDict
from .custom_rule import CustomRule, CustomRuleDict
from .enums.platform_apps_request_update_app import PlatformAppsRequestUpdateAppOrStr
from .job_config import JobConfig, JobConfigDict


class AppsRequestUpdateApp(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name for an Amplify app."""

    description: Optional[str] = UNSET
    """The description for an Amplify app."""

    platform: Optional[PlatformAppsRequestUpdateAppOrStr] = UNSET
    """The platform for the Amplify app. For a static app, set the platform type to WEB. For a dynamic server-side
    rendered (SSR) app, set the platform type to WEB_COMPUTE. For an app requiring Amplify Hosting's original SSR
    support only, set the platform type to WEB_DYNAMIC. If you are deploying an SSG only app with Next.js version 14 or
    later, you must set the platform type to WEB_COMPUTE."""

    compute_role_arn: Optional[str] = Field(default=UNSET, alias="computeRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role to assign to an SSR app. The SSR Compute role allows the Amplify
    Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions.
    For more information about the SSR Compute role, see Adding an SSR Compute role in the Amplify User Guide."""

    iam_service_role_arn: Optional[str] = Field(default=UNSET, alias="iamServiceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM service role for the Amplify app."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """The environment variables for an Amplify app."""

    enable_branch_auto_build: Optional[bool] = Field(default=UNSET, alias="enableBranchAutoBuild")
    """Enables branch auto-building for an Amplify app."""

    enable_branch_auto_deletion: Optional[bool] = Field(default=UNSET, alias="enableBranchAutoDeletion")
    """Automatically disconnects a branch in the Amplify console when you delete a branch from your Git repository."""

    enable_basic_auth: Optional[bool] = Field(default=UNSET, alias="enableBasicAuth")
    """Enables basic authorization for an Amplify app."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The basic authorization credentials for an Amplify app. You must base64-encode the authorization credentials and
    provide them in the format user:password."""

    custom_rules: Optional[list[CustomRule]] = Field(default=UNSET, alias="customRules")
    """The custom redirect and rewrite rules for an Amplify app."""

    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """The build specification (build spec) for an Amplify app."""

    custom_headers: Optional[str] = Field(default=UNSET, alias="customHeaders")
    """The custom HTTP headers for an Amplify app."""

    enable_auto_branch_creation: Optional[bool] = Field(default=UNSET, alias="enableAutoBranchCreation")
    """Enables automated branch creation for an Amplify app."""

    auto_branch_creation_patterns: Optional[list[str]] = Field(default=UNSET, alias="autoBranchCreationPatterns")
    """Describes the automated branch creation glob patterns for an Amplify app."""

    auto_branch_creation_config: Optional[AutoBranchCreationConfig] = Field(
        default=UNSET, alias="autoBranchCreationConfig"
    )
    repository: Optional[str] = UNSET
    """The name of the Git repository for an Amplify app."""

    oauth_token: Optional[str] = Field(default=UNSET, alias="oauthToken")
    """The OAuth token for a third-party source control system for an Amplify app. The OAuth token is used to create a
    webhook and a read-only deploy key using SSH cloning. The OAuth token is not stored. Use oauthToken for repository
    providers other than GitHub, such as Bitbucket or CodeCommit. To authorize access to GitHub as your repository
    provider, use accessToken. You must specify either oauthToken or accessToken when you update an app. Existing
    Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly
    recommend that you migrate these apps to us"""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The personal access token for a GitHub repository for an Amplify app. The personal access token is used to
    authorize access to a GitHub repository using the Amplify GitHub App. The token is not stored. Use accessToken for
    GitHub repositories only. To authorize access to a repository provider such as Bitbucket or CodeCommit, use
    oauthToken. You must specify either accessToken or oauthToken when you update an app. Existing Amplify apps deployed
    from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you migrate
    these apps to use the GitHub App. For m"""

    job_config: Optional[JobConfig] = Field(default=UNSET, alias="jobConfig")
    cache_config: Optional[CacheConfig] = Field(default=UNSET, alias="cacheConfig")


class AppsRequestUpdateAppDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    platform: NotRequired[PlatformAppsRequestUpdateAppOrStr]
    compute_role_arn: NotRequired[str]
    iam_service_role_arn: NotRequired[str]
    environment_variables: NotRequired[dict[str, str]]
    enable_branch_auto_build: NotRequired[bool]
    enable_branch_auto_deletion: NotRequired[bool]
    enable_basic_auth: NotRequired[bool]
    basic_auth_credentials: NotRequired[str]
    custom_rules: NotRequired[list[CustomRuleDict]]
    build_spec: NotRequired[str]
    custom_headers: NotRequired[str]
    enable_auto_branch_creation: NotRequired[bool]
    auto_branch_creation_patterns: NotRequired[list[str]]
    auto_branch_creation_config: NotRequired[AutoBranchCreationConfigDict]
    repository: NotRequired[str]
    oauth_token: NotRequired[str]
    access_token: NotRequired[str]
    job_config: NotRequired[JobConfigDict]
    cache_config: NotRequired[CacheConfigDict]
