from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DependentServiceFailureException(SdkBaseModel):
    message: Optional[str] = UNSET


class DependentServiceFailureExceptionDict(TypedDict):
    message: NotRequired[str]
