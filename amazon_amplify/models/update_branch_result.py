from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .branch import Branch, BranchDict


class UpdateBranchResult(SdkBaseModel):
    branch: Branch


class UpdateBranchResultDict(TypedDict):
    branch: BranchDict
