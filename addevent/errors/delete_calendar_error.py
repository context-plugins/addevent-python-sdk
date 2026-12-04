from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCalendarErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCalendarError:
    def map(self, status_code: int, content: bytes) -> DeleteCalendarErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_calendar_error_mapper: Final[ErrorMapper[DeleteCalendarErrorBody]] = _DeleteCalendarError()
