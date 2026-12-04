from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_query_parameters_search_events400 import InvalidQueryParametersSearchEvents400

SearchEventsErrorBody: TypeAlias = InvalidQueryParametersSearchEvents400 | RawError


@dataclass(frozen=True, slots=True)
class _SearchEventsError:
    def map(self, status_code: int, content: bytes) -> SearchEventsErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidQueryParametersSearchEvents400](content)
            case _:
                return RawError(status_code, content)


search_events_error_mapper: Final[ErrorMapper[SearchEventsErrorBody]] = _SearchEventsError()
