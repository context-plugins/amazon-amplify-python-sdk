from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .backend_environment import BackendEnvironment, BackendEnvironmentDict


class ListBackendEnvironmentsResult(SdkBaseModel):
    backend_environments: list[BackendEnvironment] = Field(alias="backendEnvironments")
    """The list of backend environments for an Amplify app."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If a non-null pagination token is returned in a result, pass its value in another request to
    retrieve more entries."""


class ListBackendEnvironmentsResultDict(TypedDict):
    backend_environments: list[BackendEnvironmentDict]
    next_token: NotRequired[str]
