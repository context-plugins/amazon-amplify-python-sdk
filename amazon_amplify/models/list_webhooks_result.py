from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .webhook import Webhook, WebhookDict


class ListWebhooksResult(SdkBaseModel):
    webhooks: list[Webhook]
    """A list of webhooks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If non-null, the pagination token is returned in a result. Pass its value in another request
    to retrieve more entries."""


class ListWebhooksResultDict(TypedDict):
    webhooks: list[WebhookDict]
    next_token: NotRequired[str]
