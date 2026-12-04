from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttendingSearchRsvpAttendees(str, Enum):
    GOING = "going"
    MAYBE = "maybe"
    NOT_GOING = "not-going"

    __str__ = str.__str__


AttendingSearchRsvpAttendeesOrStr: TypeAlias = Annotated[
    AttendingSearchRsvpAttendees | str, open_enum_validator(AttendingSearchRsvpAttendees)
]
