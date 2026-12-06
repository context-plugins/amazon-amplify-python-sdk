from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .branch import Branch, BranchDict


class GetBranchResult(SdkBaseModel):
    branch: Branch


class GetBranchResultDict(TypedDict):
    branch: BranchDict
