from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app import App, AppDict


class ListAppsResult(SdkBaseModel):
    apps: list[App]
    """A list of Amplify apps."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. Set to null to start listing apps from start. If non-null, the pagination token is returned
    in a result. Pass its value in here to list more projects."""


class ListAppsResultDict(TypedDict):
    apps: list[AppDict]
    next_token: NotRequired[str]
