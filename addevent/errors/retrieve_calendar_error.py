from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetrieveCalendarErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetrieveCalendarError:
    def map(self, status_code: int, content: bytes) -> RetrieveCalendarErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve_calendar_error_mapper: Final[ErrorMapper[RetrieveCalendarErrorBody]] = _RetrieveCalendarError()
