from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_step import StatusStepOrStr


class Step(SdkBaseModel):
    step_name: str = Field(alias="stepName")
    """The name of the execution step."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start date and time of the execution step."""

    status: StatusStepOrStr
    """The status of the execution step."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end date and time of the execution step."""

    log_url: Optional[str] = Field(default=UNSET, alias="logUrl")
    """The URL to the logs for the execution step."""

    artifacts_url: Optional[str] = Field(default=UNSET, alias="artifactsUrl")
    """The URL to the build artifact for the execution step."""

    test_artifacts_url: Optional[str] = Field(default=UNSET, alias="testArtifactsUrl")
    """The URL to the test artifact for the execution step."""

    test_config_url: Optional[str] = Field(default=UNSET, alias="testConfigUrl")
    """The URL to the test configuration for the execution step."""

    screenshots: Optional[dict[str, str]] = UNSET
    """The list of screenshot URLs for the execution step, if relevant."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current step status."""

    context: Optional[str] = UNSET
    """The context for the current step. Includes a build image if the step is build."""


class StepDict(TypedDict):
    step_name: str
    start_time: RFC3339DateTime
    status: StatusStepOrStr
    end_time: RFC3339DateTime
    log_url: NotRequired[str]
    artifacts_url: NotRequired[str]
    test_artifacts_url: NotRequired[str]
    test_config_url: NotRequired[str]
    screenshots: NotRequired[dict[str, str]]
    status_reason: NotRequired[str]
    context: NotRequired[str]
