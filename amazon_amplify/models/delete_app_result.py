from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .app import App, AppDict


class DeleteAppResult(SdkBaseModel):
    app: App


class DeleteAppResultDict(TypedDict):
    app: AppDict
