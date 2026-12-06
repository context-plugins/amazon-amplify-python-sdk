from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppsBranchesDeploymentsRequest(SdkBaseModel):
    file_map: Optional[dict[str, str]] = Field(default=UNSET, alias="fileMap")
    """An optional file map that contains the file name as the key and the file content md5 hash as the value. If this
    argument is provided, the service will generate a unique upload URL per file. Otherwise, the service will only
    generate a single upload URL for the zipped files."""


class AppsBranchesDeploymentsRequestDict(TypedDict):
    file_map: NotRequired[dict[str, str]]
