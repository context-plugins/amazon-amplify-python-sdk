from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .backend_environment import BackendEnvironment, BackendEnvironmentDict


class GetBackendEnvironmentResult(SdkBaseModel):
    backend_environment: BackendEnvironment = Field(alias="backendEnvironment")


class GetBackendEnvironmentResultDict(TypedDict):
    backend_environment: BackendEnvironmentDict
