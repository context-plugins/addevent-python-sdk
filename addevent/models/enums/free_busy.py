from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FreeBusy(str, Enum):
    """Indicates whether the event appears as *free* or *busy* when the user adds it to their calendar. Accepts the
    following values:
    * ``free``: the event appears as free and does not block the user's calendars
    * ``busy``: the event appears as busy and blocks the user's calendar
    * ``default``: the event uses the user's default free/busy setting"""

    FREE = "free"
    BUSY = "busy"
    DEFAULT = "default"

    __str__ = str.__str__


FreeBusyOrStr: TypeAlias = Annotated[FreeBusy | str, open_enum_validator(FreeBusy)]
