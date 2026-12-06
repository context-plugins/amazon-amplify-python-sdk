from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RepositoryCloneMethod(str, Enum):
    """This is for internal use. The Amplify service uses this parameter to specify the authentication protocol to use
    to access the Git repository for an Amplify app. Amplify specifies TOKEN for a GitHub repository, SIGV4 for an
    Amazon Web Services CodeCommit repository, and SSH for GitLab and Bitbucket repositories."""

    SSH = "SSH"
    TOKEN = "TOKEN"
    SIGV4 = "SIGV4"

    __str__ = str.__str__


RepositoryCloneMethodOrStr: TypeAlias = Annotated[
    RepositoryCloneMethod | str, open_enum_validator(RepositoryCloneMethod)
]
