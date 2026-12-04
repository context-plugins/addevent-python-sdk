from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_query_parameters_search_calendar_subscribers400 import (
    InvalidQueryParametersSearchCalendarSubscribers400,
)

SearchCalendarSubscribersErrorBody: TypeAlias = InvalidQueryParametersSearchCalendarSubscribers400 | RawError


@dataclass(frozen=True, slots=True)
class _SearchCalendarSubscribersError:
    def map(self, status_code: int, content: bytes) -> SearchCalendarSubscribersErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidQueryParametersSearchCalendarSubscribers400](content)
            case _:
                return RawError(status_code, content)


search_calendar_subscribers_error_mapper: Final[
    ErrorMapper[SearchCalendarSubscribersErrorBody]
] = _SearchCalendarSubscribersError()
