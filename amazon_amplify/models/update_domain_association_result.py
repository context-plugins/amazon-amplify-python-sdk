from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_association import DomainAssociation, DomainAssociationDict


class UpdateDomainAssociationResult(SdkBaseModel):
    domain_association: DomainAssociation = Field(alias="domainAssociation")


class UpdateDomainAssociationResultDict(TypedDict):
    domain_association: DomainAssociationDict
