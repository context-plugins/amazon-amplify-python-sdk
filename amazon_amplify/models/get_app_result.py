from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .app import App, AppDict


class GetAppResult(SdkBaseModel):
    app: App


class GetAppResultDict(TypedDict):
    app: AppDict
