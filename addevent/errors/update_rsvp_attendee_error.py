from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_body_model400 import InvalidRequestBodyModel400

UpdateRsvpAttendeeErrorBody: TypeAlias = InvalidRequestBodyModel400 | RawError


@dataclass(frozen=True, slots=True)
class _UpdateRsvpAttendeeError:
    def map(self, status_code: int, content: bytes) -> UpdateRsvpAttendeeErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestBodyModel400](content)
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_rsvp_attendee_error_mapper: Final[ErrorMapper[UpdateRsvpAttendeeErrorBody]] = _UpdateRsvpAttendeeError()
