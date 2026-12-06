from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .webhook import Webhook, WebhookDict


class UpdateWebhookResult(SdkBaseModel):
    webhook: Webhook


class UpdateWebhookResultDict(TypedDict):
    webhook: WebhookDict
