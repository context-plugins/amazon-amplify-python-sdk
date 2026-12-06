from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .app import App, AppDict


class CreateAppResult(SdkBaseModel):
    app: App


class CreateAppResultDict(TypedDict):
    app: AppDict
