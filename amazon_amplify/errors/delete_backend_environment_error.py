from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.dependent_service_failure_exception import DependentServiceFailureException
from ..models.internal_failure_exception import InternalFailureException
from ..models.not_found_exception import NotFoundException
from ..models.unauthorized_exception import UnauthorizedException

DeleteBackendEnvironmentErrorBody: TypeAlias = (
    BadRequestException
    | UnauthorizedException
    | NotFoundException
    | InternalFailureException
    | DependentServiceFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteBackendEnvironmentError:
    def map(self, status_code: int, content: bytes) -> DeleteBackendEnvironmentErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 401:
                return decode_json[UnauthorizedException](content)
            case 404:
                return decode_json[NotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case 503:
                return decode_json[DependentServiceFailureException](content)
            case _:
                return RawError(status_code, content)


delete_backend_environment_error_mapper: Final[
    ErrorMapper[DeleteBackendEnvironmentErrorBody]
] = _DeleteBackendEnvironmentError()
