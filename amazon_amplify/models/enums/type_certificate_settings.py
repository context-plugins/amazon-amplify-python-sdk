from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCertificateSettings(str, Enum):
    """The certificate type. Specify AMPLIFY_MANAGED to use the default certificate that Amplify provisions for you.
    Specify CUSTOM to use your own certificate that you have already added to Certificate Manager in your Amazon Web
    Services account. Make sure you request (or import) the certificate in the US East (N. Virginia) Region (us-east-1).
    For more information about using ACM, see Importing certificates into Certificate Manager in the ACM User guide."""

    AMPLIFY_MANAGED = "AMPLIFY_MANAGED"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeCertificateSettingsOrStr: TypeAlias = Annotated[
    TypeCertificateSettings | str, open_enum_validator(TypeCertificateSettings)
]
