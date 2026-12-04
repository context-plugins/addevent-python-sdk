from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Timezone(SdkBaseModel):
    name: Optional[str] = UNSET
    """The timezone's name. This is the value that should be used in the ``timezone`` property when creating/updating an
    event or a calendar."""

    local_time: Optional[str] = UNSET
    """The local time in the timezone when the response is generated."""

    is_dst: Optional[bool] = UNSET
    """Whether or not the timezone is currently observing daylight savings time."""

    utc_offset: Optional[int] = UNSET
    """The difference in minutes between UTC (formerly GMT) and the timezone. Shows ``-`` to indicate a negative
    difference."""

    utc_offset_hours: Optional[str] = UNSET
    """The difference in hours between UTC (formerly GMT) and the timezone. Shows ``-`` or ``+`` to indicate a positive
    or negative difference."""

    tzid_abbr: Optional[str] = UNSET
    """Abbreviation for the timezone. This is typically the three letter acronym that is used when displaying the
    timezone e.g. ``PST``, ``CET``. This value should not be used in the timezone property when creating/updating an
    event or calendar."""


class TimezoneDict(TypedDict):
    name: NotRequired[str]
    local_time: NotRequired[str]
    is_dst: NotRequired[bool]
    utc_offset: NotRequired[int]
    utc_offset_hours: NotRequired[str]
    tzid_abbr: NotRequired[str]
