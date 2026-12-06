from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    code: str
    message: str


class ResourceNotFoundExceptionErrorDict(TypedDict):
    code: str
    message: str
