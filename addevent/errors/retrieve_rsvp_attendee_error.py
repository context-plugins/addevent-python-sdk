from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetrieveRsvpAttendeeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetrieveRsvpAttendeeError:
    def map(self, status_code: int, content: bytes) -> RetrieveRsvpAttendeeErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve_rsvp_attendee_error_mapper: Final[ErrorMapper[RetrieveRsvpAttendeeErrorBody]] = _RetrieveRsvpAttendeeError()
