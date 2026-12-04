from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteRsvpAttendeeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteRsvpAttendeeError:
    def map(self, status_code: int, content: bytes) -> DeleteRsvpAttendeeErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_rsvp_attendee_error_mapper: Final[ErrorMapper[DeleteRsvpAttendeeErrorBody]] = _DeleteRsvpAttendeeError()
