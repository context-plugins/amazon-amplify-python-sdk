from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Webhook(SdkBaseModel):
    webhook_arn: str = Field(alias="webhookArn")
    """The Amazon Resource Name (ARN) for the webhook."""

    webhook_id: str = Field(alias="webhookId")
    """The ID of the webhook."""

    webhook_url: str = Field(alias="webhookUrl")
    """The URL of the webhook."""

    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    """The unique ID of an Amplify app."""

    branch_name: str = Field(alias="branchName")
    """The name for a branch that is part of an Amplify app."""

    description: str
    """The description for a webhook."""

    create_time: RFC3339DateTime = Field(alias="createTime")
    """A timestamp of when Amplify created the webhook in your Git repository."""

    update_time: RFC3339DateTime = Field(alias="updateTime")
    """A timestamp of when Amplify updated the webhook in your Git repository."""


class WebhookDict(TypedDict):
    webhook_arn: str
    webhook_id: str
    webhook_url: str
    app_id: NotRequired[str]
    branch_name: str
    description: str
    create_time: RFC3339DateTime
    update_time: RFC3339DateTime
