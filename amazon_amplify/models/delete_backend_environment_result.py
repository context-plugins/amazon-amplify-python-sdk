from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .backend_environment import BackendEnvironment, BackendEnvironmentDict


class DeleteBackendEnvironmentResult(SdkBaseModel):
    backend_environment: BackendEnvironment = Field(alias="backendEnvironment")


class DeleteBackendEnvironmentResultDict(TypedDict):
    backend_environment: BackendEnvironmentDict
