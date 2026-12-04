from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortByCalendarAndEventCalendarsApi(str, Enum):
    CREATED = "created"
    TITLE = "title"

    __str__ = str.__str__


SortByCalendarAndEventCalendarsApiOrStr: TypeAlias = Annotated[
    SortByCalendarAndEventCalendarsApi | str, open_enum_validator(SortByCalendarAndEventCalendarsApi)
]
