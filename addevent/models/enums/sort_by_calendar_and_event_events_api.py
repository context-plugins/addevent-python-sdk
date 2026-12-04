from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCalendarAndEventEventsApi(str, Enum):
    CREATED = "created"
    TITLE = "title"
    CALENDAR_ID = "calendar_id"
    DATETIME_START = "datetime_start"

    __str__ = str.__str__


SortByCalendarAndEventEventsApiOrStr: TypeAlias = Annotated[
    SortByCalendarAndEventEventsApi | str, open_enum_validator(SortByCalendarAndEventEventsApi)
]
