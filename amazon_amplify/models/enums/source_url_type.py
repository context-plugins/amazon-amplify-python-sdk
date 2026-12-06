from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SourceUrlType(str, Enum):
    """The type of source specified by the sourceURL. If the value is ZIP, the source is a .zip file. If the value is
    BUCKET_PREFIX, the source is an Amazon S3 bucket and prefix. If no value is specified, the default is ZIP."""

    ZIP = "ZIP"
    BUCKET_PREFIX = "BUCKET_PREFIX"

    __str__ = str.__str__


SourceUrlTypeOrStr: TypeAlias = Annotated[SourceUrlType | str, open_enum_validator(SourceUrlType)]
