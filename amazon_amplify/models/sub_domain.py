from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sub_domain_setting import SubDomainSetting, SubDomainSettingDict


class SubDomain(SdkBaseModel):
    sub_domain_setting: SubDomainSetting = Field(alias="subDomainSetting")
    verified: bool
    """The verified status of the subdomain"""

    dns_record: str = Field(alias="dnsRecord")
    """The DNS record for the subdomain."""


class SubDomainDict(TypedDict):
    sub_domain_setting: SubDomainSettingDict
    verified: bool
    dns_record: str
