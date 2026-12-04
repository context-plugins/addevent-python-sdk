from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEventErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventError:
    def map(self, status_code: int, content: bytes) -> DeleteEventErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_event_error_mapper: Final[ErrorMapper[DeleteEventErrorBody]] = _DeleteEventError()
