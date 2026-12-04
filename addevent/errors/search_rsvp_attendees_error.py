from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_query_parameters_search_rsvp_attendees400 import InvalidQueryParametersSearchRsvpAttendees400

SearchRsvpAttendeesErrorBody: TypeAlias = InvalidQueryParametersSearchRsvpAttendees400 | RawError


@dataclass(frozen=True, slots=True)
class _SearchRsvpAttendeesError:
    def map(self, status_code: int, content: bytes) -> SearchRsvpAttendeesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidQueryParametersSearchRsvpAttendees400](content)
            case _:
                return RawError(status_code, content)


search_rsvp_attendees_error_mapper: Final[ErrorMapper[SearchRsvpAttendeesErrorBody]] = _SearchRsvpAttendeesError()
