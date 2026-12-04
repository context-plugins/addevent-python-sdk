from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar_stats import CalendarStats, CalendarStatsDict


class Calendar(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for the calendar."""

    unique_key: Optional[str] = UNSET
    """A public identifier for the calendar that is used for sharing the calendar."""

    title: Optional[str] = UNSET
    """The calendar's title."""

    timezone: Optional[str] = UNSET
    """The default timezone for events on the calendar."""

    weekday_begin: Optional[str] = UNSET
    """Day of the week that the calendar begins on. Values are ``sunday`` or ``monday``."""

    is_default_calendar: Optional[bool] = UNSET
    """Whether the calendar is the default calendar on the account."""

    description: Optional[str] = UNSET
    """The calendar's description. This appears on the calendar landing page."""

    internal_name: Optional[str] = UNSET
    """An internal name for the calendar. This will not be displayed publicly."""

    calendar_color: Optional[int] = UNSET
    """The color of the calendar which appears in the dashboard. Values are between ``1`` and ``20`` and correspond to
    the colors on the calendar's palette."""

    palette_id: Optional[str] = UNSET
    """The ID of the custom color palette that is associated with the calendar. The value ``default`` indicates that the
    standard AddEvent palette is being used."""

    landing_page_template_id: Optional[str] = UNSET
    """The ID of the custom calendar landing page template that is associated with the calendar. The value ``default``
    indicates that the standard AddEvent template is being used."""

    embeddable_calendar_template_id: Optional[str] = UNSET
    """The ID of the custom embeddable calendar template that is associated with the calendar. The value ``default``
    indicates that the standard AddEvent template is being used."""

    stats: Optional[CalendarStats] = UNSET
    custom_data: Optional[dict[str, Any]] = UNSET
    """Arbitary key-value pairs that can be attached to a calendar. Useful for storing additional structured data on an
    object, for example, storing external IDs to link a calendar to another system or linking to custom images for each
    calendar."""

    link_long: Optional[str] = UNSET
    """The public URL to the calendar landing page. Used for sharing the calendar."""

    link_short: Optional[str] = UNSET
    """The public short URL to the calendar landing page. Used for sharing the calendar."""

    created: Optional[str] = UNSET
    """Time at which the calendar was created."""

    modified: Optional[str] = UNSET
    """Time at which the calendar was last updated."""


class CalendarDict(TypedDict):
    id: NotRequired[str]
    unique_key: NotRequired[str]
    title: NotRequired[str]
    timezone: NotRequired[str]
    weekday_begin: NotRequired[str]
    is_default_calendar: NotRequired[bool]
    description: NotRequired[str]
    internal_name: NotRequired[str]
    calendar_color: NotRequired[int]
    palette_id: NotRequired[str]
    landing_page_template_id: NotRequired[str]
    embeddable_calendar_template_id: NotRequired[str]
    stats: NotRequired[CalendarStatsDict]
    custom_data: NotRequired[dict[str, Any]]
    link_long: NotRequired[str]
    link_short: NotRequired[str]
    created: NotRequired[str]
    modified: NotRequired[str]
