from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .domain_association import DomainAssociation, DomainAssociationDict


class DeleteDomainAssociationResult(SdkBaseModel):
    domain_association: DomainAssociation = Field(alias="domainAssociation")


class DeleteDomainAssociationResultDict(TypedDict):
    domain_association: DomainAssociationDict
