from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.internal_failure_exception import InternalFailureException
from ..models.resource_not_found_exception import ResourceNotFoundException

TagResourceErrorBody: TypeAlias = BadRequestException | ResourceNotFoundException | InternalFailureException | RawError


@dataclass(frozen=True, slots=True)
class _TagResourceError:
    def map(self, status_code: int, content: bytes) -> TagResourceErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


tag_resource_error_mapper: Final[ErrorMapper[TagResourceErrorBody]] = _TagResourceError()
