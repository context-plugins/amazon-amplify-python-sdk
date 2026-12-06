from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStep(str, Enum):
    """The status of the execution step."""

    CREATED = "CREATED"
    PENDING = "PENDING"
    PROVISIONING = "PROVISIONING"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    SUCCEED = "SUCCEED"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"

    __str__ = str.__str__


StatusStepOrStr: TypeAlias = Annotated[StatusStep | str, open_enum_validator(StatusStep)]
