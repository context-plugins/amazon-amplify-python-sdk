from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_association import DomainAssociation, DomainAssociationDict


class ListDomainAssociationsResult(SdkBaseModel):
    domain_associations: list[DomainAssociation] = Field(alias="domainAssociations")
    """A list of domain associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A pagination token. If non-null, a pagination token is returned in a result. Pass its value in another request to
    retrieve more entries."""


class ListDomainAssociationsResultDict(TypedDict):
    domain_associations: list[DomainAssociationDict]
    next_token: NotRequired[str]
