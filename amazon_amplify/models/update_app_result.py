from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .app import App, AppDict


class UpdateAppResult(SdkBaseModel):
    app: App


class UpdateAppResultDict(TypedDict):
    app: AppDict
