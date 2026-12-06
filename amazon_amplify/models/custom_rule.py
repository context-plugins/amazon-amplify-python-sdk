from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomRule(SdkBaseModel):
    source: str
    """The source pattern for a URL rewrite or redirect rule."""

    target: str
    """The target pattern for a URL rewrite or redirect rule."""

    status: Optional[str] = UNSET
    """The status code for a URL rewrite or redirect rule. 200 Represents a 200 rewrite rule. 301 Represents a 301
    (moved permanently) redirect rule. This and all future requests should be directed to the target URL. 302 Represents
    a 302 temporary redirect rule. 404 Represents a 404 redirect rule. 404-200 Represents a 404 rewrite rule."""

    condition: Optional[str] = UNSET
    """The condition for a URL rewrite or redirect rule, such as a country code."""


class CustomRuleDict(TypedDict):
    source: str
    target: str
    status: NotRequired[str]
    condition: NotRequired[str]
