from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateStatus(str, Enum):
    """The status of the domain update operation that is currently in progress. The following list describes the valid
    update states. REQUESTING_CERTIFICATE The certificate is in the process of being updated. PENDING_VERIFICATION
    Indicates that an Amplify managed certificate is in the process of being verified. This occurs during the creation
    of a custom domain or when a custom domain is updated to use a managed certificate. IMPORTING_CUSTOM_CERTIFICATE
    Indicates that an Amplify custom certificate is in the process of being imported. This occurs during the creation of
    a custom domain or when a custom"""

    REQUESTING_CERTIFICATE = "REQUESTING_CERTIFICATE"
    PENDING_VERIFICATION = "PENDING_VERIFICATION"
    IMPORTING_CUSTOM_CERTIFICATE = "IMPORTING_CUSTOM_CERTIFICATE"
    PENDING_DEPLOYMENT = "PENDING_DEPLOYMENT"
    AWAITING_APP_CNAME = "AWAITING_APP_CNAME"
    UPDATE_COMPLETE = "UPDATE_COMPLETE"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


UpdateStatusOrStr: TypeAlias = Annotated[UpdateStatus | str, open_enum_validator(UpdateStatus)]
