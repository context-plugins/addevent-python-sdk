from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_request_body_model400 import InvalidRequestBodyModel400

CreateRsvpAttendeeErrorBody: TypeAlias = InvalidRequestBodyModel400 | RawError


@dataclass(frozen=True, slots=True)
class _CreateRsvpAttendeeError:
    def map(self, status_code: int, content: bytes) -> CreateRsvpAttendeeErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidRequestBodyModel400](content)
            case _:
                return RawError(status_code, content)


create_rsvp_attendee_error_mapper: Final[ErrorMapper[CreateRsvpAttendeeErrorBody]] = _CreateRsvpAttendeeError()
