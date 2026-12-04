from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Attending(str, Enum):
    """The attendee's response to the event. The following responses are allowed: ``going``, ``maybe``,
    ``not-going``."""

    GOING = "going"
    MAYBE = "maybe"
    NOT_GOING = "not-going"

    __str__ = str.__str__


AttendingOrStr: TypeAlias = Annotated[Attending | str, open_enum_validator(Attending)]
