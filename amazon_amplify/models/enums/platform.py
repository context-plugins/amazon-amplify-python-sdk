from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Platform(str, Enum):
    """The platform for the Amplify app. For a static app, set the platform type to WEB. For a dynamic server-side
    rendered (SSR) app, set the platform type to WEB_COMPUTE. For an app requiring Amplify Hosting's original SSR
    support only, set the platform type to WEB_DYNAMIC. If you are deploying an SSG only app with Next.js 14 or later,
    you must use the platform type WEB_COMPUTE."""

    WEB = "WEB"
    WEB_DYNAMIC = "WEB_DYNAMIC"
    WEB_COMPUTE = "WEB_COMPUTE"

    __str__ = str.__str__


PlatformOrStr: TypeAlias = Annotated[Platform | str, open_enum_validator(Platform)]
