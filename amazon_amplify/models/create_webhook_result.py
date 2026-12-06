from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .webhook import Webhook, WebhookDict


class CreateWebhookResult(SdkBaseModel):
    webhook: Webhook


class CreateWebhookResultDict(TypedDict):
    webhook: WebhookDict
