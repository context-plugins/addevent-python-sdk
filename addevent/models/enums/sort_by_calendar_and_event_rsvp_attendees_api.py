from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCalendarAndEventRsvpAttendeesApi(str, Enum):
    CREATED = "created"
    EVENT_ID = "event_id"
    ATTENDING = "attending"
    EMAIL = "email"

    __str__ = str.__str__


SortByCalendarAndEventRsvpAttendeesApiOrStr: TypeAlias = Annotated[
    SortByCalendarAndEventRsvpAttendeesApi | str, open_enum_validator(SortByCalendarAndEventRsvpAttendeesApi)
]
