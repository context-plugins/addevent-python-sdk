from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WeekdayBegin(str, Enum):
    """The day of the week that the calendar starts on. Values are ``sunday`` or ``monday``."""

    SUNDAY = "sunday"
    MONDAY = "monday"

    __str__ = str.__str__


WeekdayBeginOrStr: TypeAlias = Annotated[WeekdayBegin | str, open_enum_validator(WeekdayBegin)]
