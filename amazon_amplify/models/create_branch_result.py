from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .branch import Branch, BranchDict


class CreateBranchResult(SdkBaseModel):
    branch: Branch


class CreateBranchResultDict(TypedDict):
    branch: BranchDict
