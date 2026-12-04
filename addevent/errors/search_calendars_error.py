from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_query_parameters_search_calendars400 import InvalidQueryParametersSearchCalendars400

SearchCalendarsErrorBody: TypeAlias = InvalidQueryParametersSearchCalendars400 | RawError


@dataclass(frozen=True, slots=True)
class _SearchCalendarsError:
    def map(self, status_code: int, content: bytes) -> SearchCalendarsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidQueryParametersSearchCalendars400](content)
            case _:
                return RawError(status_code, content)


search_calendars_error_mapper: Final[ErrorMapper[SearchCalendarsErrorBody]] = _SearchCalendarsError()
