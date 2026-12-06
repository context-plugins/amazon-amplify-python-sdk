from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .branch import Branch, BranchDict


class DeleteBranchResult(SdkBaseModel):
    branch: Branch


class DeleteBranchResultDict(TypedDict):
    branch: BranchDict
