from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_branch_creation_config import AutoBranchCreationConfig, AutoBranchCreationConfigDict
from .cache_config import CacheConfig, CacheConfigDict
from .custom_rule import CustomRule, CustomRuleDict
from .enums.platform_apps_request import PlatformAppsRequestOrStr
from .job_config import JobConfig, JobConfigDict


class AppsRequest(SdkBaseModel):
    name: str
    """The name of the Amplify app."""

    description: Optional[str] = UNSET
    """The description of the Amplify app."""

    repository: Optional[str] = UNSET
    """The Git repository for the Amplify app."""

    platform: Optional[PlatformAppsRequestOrStr] = UNSET
    """The platform for the Amplify app. For a static app, set the platform type to WEB. For a dynamic server-side
    rendered (SSR) app, set the platform type to WEB_COMPUTE. For an app requiring Amplify Hosting's original SSR
    support only, set the platform type to WEB_DYNAMIC. If you are deploying an SSG only app with Next.js version 14 or
    later, you must set the platform type to WEB_COMPUTE and set the artifacts baseDirectory to .next in the
    application's build settings. For an example of the build specification settings, see Amplify build settings for a
    Next.js 14 SSG application in the Amplify Host"""

    compute_role_arn: Optional[str] = Field(default=UNSET, alias="computeRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role to assign to an SSR app. The SSR Compute role allows the Amplify
    Hosting compute service to securely access specific Amazon Web Services resources based on the role's permissions.
    For more information about the SSR Compute role, see Adding an SSR Compute role in the Amplify User Guide."""

    iam_service_role_arn: Optional[str] = Field(default=UNSET, alias="iamServiceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM service role for the Amplify app."""

    oauth_token: Optional[str] = Field(default=UNSET, alias="oauthToken")
    """The OAuth token for a third-party source control system for an Amplify app. The OAuth token is used to create a
    webhook and a read-only deploy key using SSH cloning. The OAuth token is not stored. Use oauthToken for repository
    providers other than GitHub, such as Bitbucket or CodeCommit. To authorize access to GitHub as your repository
    provider, use accessToken. You must specify either oauthToken or accessToken when you create a new app. Existing
    Amplify apps deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly
    recommend that you migrate these apps to"""

    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """The personal access token for a GitHub repository for an Amplify app. The personal access token is used to
    authorize access to a GitHub repository using the Amplify GitHub App. The token is not stored. Use accessToken for
    GitHub repositories only. To authorize access to a repository provider such as Bitbucket or CodeCommit, use
    oauthToken. You must specify either accessToken or oauthToken when you create a new app. Existing Amplify apps
    deployed from a GitHub repository using OAuth continue to work with CI/CD. However, we strongly recommend that you
    migrate these apps to use the GitHub App. Fo"""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """The environment variables map for an Amplify app. For a list of the environment variables that are accessible to
    Amplify by default, see Amplify Environment variables in the Amplify Hosting User Guide."""

    enable_branch_auto_build: Optional[bool] = Field(default=UNSET, alias="enableBranchAutoBuild")
    """Enables the auto building of branches for an Amplify app."""

    enable_branch_auto_deletion: Optional[bool] = Field(default=UNSET, alias="enableBranchAutoDeletion")
    """Automatically disconnects a branch in the Amplify console when you delete a branch from your Git repository."""

    enable_basic_auth: Optional[bool] = Field(default=UNSET, alias="enableBasicAuth")
    """Enables basic authorization for an Amplify app. This will apply to all branches that are part of this app."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The credentials for basic authorization for an Amplify app. You must base64-encode the authorization credentials
    and provide them in the format user:password."""

    custom_rules: Optional[list[CustomRule]] = Field(default=UNSET, alias="customRules")
    """The custom rewrite and redirect rules for an Amplify app."""

    tags: Optional[dict[str, str]] = UNSET
    """The tag for an Amplify app."""

    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """The build specification (build spec) for an Amplify app."""

    custom_headers: Optional[str] = Field(default=UNSET, alias="customHeaders")
    """The custom HTTP headers for an Amplify app."""

    enable_auto_branch_creation: Optional[bool] = Field(default=UNSET, alias="enableAutoBranchCreation")
    """Enables automated branch creation for an Amplify app."""

    auto_branch_creation_patterns: Optional[list[str]] = Field(default=UNSET, alias="autoBranchCreationPatterns")
    """The automated branch creation glob patterns for an Amplify app."""

    auto_branch_creation_config: Optional[AutoBranchCreationConfig] = Field(
        default=UNSET, alias="autoBranchCreationConfig"
    )
    job_config: Optional[JobConfig] = Field(default=UNSET, alias="jobConfig")
    cache_config: Optional[CacheConfig] = Field(default=UNSET, alias="cacheConfig")


class AppsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    repository: NotRequired[str]
    platform: NotRequired[PlatformAppsRequestOrStr]
    compute_role_arn: NotRequired[str]
    iam_service_role_arn: NotRequired[str]
    oauth_token: NotRequired[str]
    access_token: NotRequired[str]
    environment_variables: NotRequired[dict[str, str]]
    enable_branch_auto_build: NotRequired[bool]
    enable_branch_auto_deletion: NotRequired[bool]
    enable_basic_auth: NotRequired[bool]
    basic_auth_credentials: NotRequired[str]
    custom_rules: NotRequired[list[CustomRuleDict]]
    tags: NotRequired[dict[str, str]]
    build_spec: NotRequired[str]
    custom_headers: NotRequired[str]
    enable_auto_branch_creation: NotRequired[bool]
    auto_branch_creation_patterns: NotRequired[list[str]]
    auto_branch_creation_config: NotRequired[AutoBranchCreationConfigDict]
    job_config: NotRequired[JobConfigDict]
    cache_config: NotRequired[CacheConfigDict]
