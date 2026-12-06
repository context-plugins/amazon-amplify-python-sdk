from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    code: str
    message: str


class ResourceNotFoundExceptionDict(TypedDict):
    code: str
    message: str
