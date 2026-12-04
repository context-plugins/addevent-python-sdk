from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetrieveEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetrieveEventError:
    def map(self, status_code: int, content: bytes) -> RetrieveEventErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve_event_error_mapper: Final[ErrorMapper[RetrieveEventErrorBody]] = _RetrieveEventError()
