from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .webhook import Webhook, WebhookDict


class GetWebhookResult(SdkBaseModel):
    webhook: Webhook


class GetWebhookResultDict(TypedDict):
    webhook: WebhookDict
