from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_settings import CertificateSettings, CertificateSettingsDict
from .sub_domain_setting import SubDomainSetting, SubDomainSettingDict


class AppsDomainsRequest(SdkBaseModel):
    domain_name: str = Field(alias="domainName")
    """The domain name for the domain association."""

    enable_auto_sub_domain: Optional[bool] = Field(default=UNSET, alias="enableAutoSubDomain")
    """Enables the automated creation of subdomains for branches."""

    sub_domain_settings: list[SubDomainSetting] = Field(alias="subDomainSettings")
    """The setting for the subdomain."""

    auto_sub_domain_creation_patterns: Optional[list[str]] = Field(default=UNSET, alias="autoSubDomainCreationPatterns")
    """Sets the branch patterns for automatic subdomain creation."""

    auto_sub_domain_iam_role: Optional[str] = Field(default=UNSET, alias="autoSubDomainIAMRole")
    """The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for
    automatically creating subdomains."""

    certificate_settings: Optional[CertificateSettings] = Field(default=UNSET, alias="certificateSettings")


class AppsDomainsRequestDict(TypedDict):
    domain_name: str
    enable_auto_sub_domain: NotRequired[bool]
    sub_domain_settings: list[SubDomainSettingDict]
    auto_sub_domain_creation_patterns: NotRequired[list[str]]
    auto_sub_domain_iam_role: NotRequired[str]
    certificate_settings: NotRequired[CertificateSettingsDict]
