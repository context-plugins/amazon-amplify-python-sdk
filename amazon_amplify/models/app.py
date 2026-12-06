from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_branch_creation_config import AutoBranchCreationConfig, AutoBranchCreationConfigDict
from .cache_config import CacheConfig, CacheConfigDict
from .custom_rule import CustomRule, CustomRuleDict
from .enums.platform import PlatformOrStr
from .enums.repository_clone_method import RepositoryCloneMethodOrStr
from .job_config import JobConfig, JobConfigDict
from .production_branch import ProductionBranch, ProductionBranchDict
from .waf_configuration import WafConfiguration, WafConfigurationDict


class App(SdkBaseModel):
    app_id: str = Field(alias="appId")
    """The unique ID of the Amplify app."""

    app_arn: str = Field(alias="appArn")
    """The Amazon Resource Name (ARN) of the Amplify app."""

    name: str
    """The name for the Amplify app."""

    tags: Optional[dict[str, str]] = UNSET
    """The tag for the Amplify app."""

    description: str
    """The description for the Amplify app."""

    repository: str
    """The Git repository for the Amplify app."""

    platform: PlatformOrStr
    """The platform for the Amplify app. For a static app, set the platform type to WEB. For a dynamic server-side
    rendered (SSR) app, set the platform type to WEB_COMPUTE. For an app requiring Amplify Hosting's original SSR
    support only, set the platform type to WEB_DYNAMIC. If you are deploying an SSG only app with Next.js 14 or later,
    you must use the platform type WEB_COMPUTE."""

    create_time: RFC3339DateTime = Field(alias="createTime")
    """A timestamp of when Amplify created the application."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """A timestamp of when Amplify updated the application."""

    compute_role_arn: Optional[str] = Field(default=UNSET, alias="computeRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role for an SSR app. The Compute role allows the Amplify Hosting
    compute service to securely access specific Amazon Web Services resources based on the role's permissions. For more
    information about the SSR Compute role, see Adding an SSR Compute role in the Amplify User Guide."""

    iam_service_role_arn: Optional[str] = Field(default=UNSET, alias="iamServiceRoleArn")
    """The Amazon Resource Name (ARN) of the IAM service role for the Amplify app."""

    environment_variables: dict[str, str] = Field(alias="environmentVariables")
    """The environment variables for the Amplify app. For a list of the environment variables that are accessible to
    Amplify by default, see Amplify Environment variables in the Amplify Hosting User Guide."""

    default_domain: str = Field(alias="defaultDomain")
    """The default domain for the Amplify app."""

    enable_branch_auto_build: bool = Field(alias="enableBranchAutoBuild")
    """Enables the auto-building of branches for the Amplify app."""

    enable_branch_auto_deletion: Optional[bool] = Field(default=UNSET, alias="enableBranchAutoDeletion")
    """Automatically disconnect a branch in the Amplify console when you delete a branch from your Git repository."""

    enable_basic_auth: bool = Field(alias="enableBasicAuth")
    """Enables basic authorization for the Amplify app's branches."""

    basic_auth_credentials: Optional[str] = Field(default=UNSET, alias="basicAuthCredentials")
    """The basic authorization credentials for branches for the Amplify app. You must base64-encode the authorization
    credentials and provide them in the format user:password."""

    custom_rules: Optional[list[CustomRule]] = Field(default=UNSET, alias="customRules")
    """Describes the custom redirect and rewrite rules for the Amplify app."""

    production_branch: Optional[ProductionBranch] = Field(default=UNSET, alias="productionBranch")
    build_spec: Optional[str] = Field(default=UNSET, alias="buildSpec")
    """Describes the content of the build specification (build spec) for the Amplify app."""

    custom_headers: Optional[str] = Field(default=UNSET, alias="customHeaders")
    """Describes the custom HTTP headers for the Amplify app."""

    enable_auto_branch_creation: Optional[bool] = Field(default=UNSET, alias="enableAutoBranchCreation")
    """Enables automated branch creation for the Amplify app."""

    auto_branch_creation_patterns: Optional[list[str]] = Field(default=UNSET, alias="autoBranchCreationPatterns")
    """Describes the automated branch creation glob patterns for the Amplify app."""

    auto_branch_creation_config: Optional[AutoBranchCreationConfig] = Field(
        default=UNSET, alias="autoBranchCreationConfig"
    )
    repository_clone_method: Optional[RepositoryCloneMethodOrStr] = Field(default=UNSET, alias="repositoryCloneMethod")
    """This is for internal use. The Amplify service uses this parameter to specify the authentication protocol to use
    to access the Git repository for an Amplify app. Amplify specifies TOKEN for a GitHub repository, SIGV4 for an
    Amazon Web Services CodeCommit repository, and SSH for GitLab and Bitbucket repositories."""

    cache_config: Optional[CacheConfig] = Field(default=UNSET, alias="cacheConfig")
    webhook_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="webhookCreateTime")
    """A timestamp of when Amplify created the webhook in your Git repository."""

    waf_configuration: Optional[WafConfiguration] = Field(default=UNSET, alias="wafConfiguration")
    job_config: Optional[JobConfig] = Field(default=UNSET, alias="jobConfig")


class AppDict(TypedDict):
    app_id: str
    app_arn: str
    name: str
    tags: NotRequired[dict[str, str]]
    description: str
    repository: str
    platform: PlatformOrStr
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
    compute_role_arn: NotRequired[str]
    iam_service_role_arn: NotRequired[str]
    environment_variables: dict[str, str]
    default_domain: str
    enable_branch_auto_build: bool
    enable_branch_auto_deletion: NotRequired[bool]
    enable_basic_auth: bool
    basic_auth_credentials: NotRequired[str]
    custom_rules: NotRequired[list[CustomRuleDict]]
    production_branch: NotRequired[ProductionBranchDict]
    build_spec: NotRequired[str]
    custom_headers: NotRequired[str]
    enable_auto_branch_creation: NotRequired[bool]
    auto_branch_creation_patterns: NotRequired[list[str]]
    auto_branch_creation_config: NotRequired[AutoBranchCreationConfigDict]
    repository_clone_method: NotRequired[RepositoryCloneMethodOrStr]
    cache_config: NotRequired[CacheConfigDict]
    webhook_create_time: NotRequired[RFC3339DateTime]
    waf_configuration: NotRequired[WafConfigurationDict]
    job_config: NotRequired[JobConfigDict]
