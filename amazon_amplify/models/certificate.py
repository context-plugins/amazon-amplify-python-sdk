from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_certificate import TypeCertificateOrStr


class Certificate(SdkBaseModel):
    type_: TypeCertificateOrStr = Field(alias="type")
    """The type of SSL/TLS certificate that you want to use. Specify AMPLIFY_MANAGED to use the default certificate that
    Amplify provisions for you. Specify CUSTOM to use your own certificate that you have already added to Certificate
    Manager in your Amazon Web Services account. Make sure you request (or import) the certificate in the US East (N.
    Virginia) Region (us-east-1). For more information about using ACM, see Importing certificates into Certificate
    Manager in the ACM User guide."""

    custom_certificate_arn: Optional[str] = Field(default=UNSET, alias="customCertificateArn")
    """The Amazon resource name (ARN) for a custom certificate that you have already added to Certificate Manager in
    your Amazon Web Services account. This field is required only when the certificate type is CUSTOM."""

    certificate_verification_dns_record: Optional[str] = Field(default=UNSET, alias="certificateVerificationDNSRecord")
    """The DNS record for certificate verification."""


class CertificateDict(TypedDict):
    type_: TypeCertificateOrStr
    custom_certificate_arn: NotRequired[str]
    certificate_verification_dns_record: NotRequired[str]
