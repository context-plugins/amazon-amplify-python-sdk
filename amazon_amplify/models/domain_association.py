from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate import Certificate, CertificateDict
from .enums.domain_status import DomainStatusOrStr
from .enums.update_status import UpdateStatusOrStr
from .sub_domain import SubDomain, SubDomainDict


class DomainAssociation(SdkBaseModel):
    domain_association_arn: str = Field(alias="domainAssociationArn")
    """The Amazon Resource Name (ARN) for the domain association."""

    domain_name: str = Field(alias="domainName")
    """The name of the domain."""

    enable_auto_sub_domain: bool = Field(alias="enableAutoSubDomain")
    """Enables the automated creation of subdomains for branches."""

    auto_sub_domain_creation_patterns: Optional[list[str]] = Field(default=UNSET, alias="autoSubDomainCreationPatterns")
    """Sets branch patterns for automatic subdomain creation."""

    auto_sub_domain_iam_role: Optional[str] = Field(default=UNSET, alias="autoSubDomainIAMRole")
    """The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for
    automatically creating subdomains."""

    domain_status: DomainStatusOrStr = Field(alias="domainStatus")
    """The current status of the domain association."""

    update_status: Optional[UpdateStatusOrStr] = Field(default=UNSET, alias="updateStatus")
    """The status of the domain update operation that is currently in progress. The following list describes the valid
    update states. REQUESTING_CERTIFICATE The certificate is in the process of being updated. PENDING_VERIFICATION
    Indicates that an Amplify managed certificate is in the process of being verified. This occurs during the creation
    of a custom domain or when a custom domain is updated to use a managed certificate. IMPORTING_CUSTOM_CERTIFICATE
    Indicates that an Amplify custom certificate is in the process of being imported. This occurs during the creation of
    a custom domain or when a custom"""

    status_reason: str = Field(alias="statusReason")
    """Additional information that describes why the domain association is in the current state."""

    certificate_verification_dns_record: Optional[str] = Field(default=UNSET, alias="certificateVerificationDNSRecord")
    """The DNS record for certificate verification."""

    sub_domains: list[SubDomain] = Field(alias="subDomains")
    """The subdomains for the domain association."""

    certificate: Optional[Certificate] = UNSET


class DomainAssociationDict(TypedDict):
    domain_association_arn: str
    domain_name: str
    enable_auto_sub_domain: bool
    auto_sub_domain_creation_patterns: NotRequired[list[str]]
    auto_sub_domain_iam_role: NotRequired[str]
    domain_status: DomainStatusOrStr
    update_status: NotRequired[UpdateStatusOrStr]
    status_reason: str
    certificate_verification_dns_record: NotRequired[str]
    sub_domains: list[SubDomainDict]
    certificate: NotRequired[CertificateDict]
