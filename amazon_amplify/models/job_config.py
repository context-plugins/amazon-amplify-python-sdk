from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.build_compute_type import BuildComputeTypeOrStr


class JobConfig(SdkBaseModel):
    build_compute_type: BuildComputeTypeOrStr = Field(alias="buildComputeType")
    """Specifies the size of the build instance. Amplify supports three instance sizes: STANDARD_8GB, LARGE_16GB, and
    XLARGE_72GB. If you don't specify a value, Amplify uses the STANDARD_8GB default. The following list describes the
    CPU, memory, and storage capacity for each build instance type: STANDARD_8GB vCPUs: 4 Memory: 8 GiB Disk space: 128
    GB LARGE_16GB vCPUs: 8 Memory: 16 GiB Disk space: 128 GB XLARGE_72GB vCPUs: 36 Memory: 72 GiB Disk space: 256 GB"""


class JobConfigDict(TypedDict):
    build_compute_type: BuildComputeTypeOrStr
