from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .webhook import Webhook, WebhookDict


class DeleteWebhookResult(SdkBaseModel):
    webhook: Webhook


class DeleteWebhookResultDict(TypedDict):
    webhook: WebhookDict
