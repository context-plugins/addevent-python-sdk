from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.weekday_begin import WeekdayBegin, WeekdayBeginOrStr


class CalendarInput(SdkBaseModel):
    title: Optional[str] = UNSET
    """The calendar's title. It must be a non-empty, single-line string."""

    timezone: str = "America/Los_Angeles"
    """The default timezone for events created on this calendar. The ``List timezones`` endpoint returns all of the
    timezone values that are supported, or you can use our <a
    href="https://www.addevent.com/c/documentation/tools/time-zone-lookup" target="_blank">Timezone Lookup Tool</a> to
    find a timezone. Defaults to ``America/Los_Angeles``."""

    weekday_begin: WeekdayBeginOrStr = WeekdayBegin.SUNDAY
    """The day of the week that the calendar starts on. Values are ``sunday`` or ``monday``."""

    description: Optional[str] = UNSET
    """The calendar's description. This appears on the calendar landing page and can be used to display additional
    information to users about the calendar. Accepts plain text and simplified HTML."""

    internal_name: Optional[str] = UNSET
    """An internal name for the calendar which will not be displayed publicly. This can be used internally to
    distinguish between calendars, to add additional information/context to a calendar, or to store an external ID that
    relates to another system."""

    calendar_color: int = 1
    """The color of the calendar. This appears in the dashboard. Accepts values between ``1`` and ``20`` that correspond
    to the colors on the calendar's palette."""

    landing_page_template_id: str = "default"
    """The ID of the custom calendar landing page template to associate with the calendar. Accepts the value
    ``default``, which uses the standard AddEvent template, or the ID of a custom template, which can be retrieved with
    the ``List calendar templates`` endpoint."""

    embeddable_calendar_template_id: str = "default"
    """The ID of the custom embeddable calendar template to associate with the calendar. Accepts the value ``default``,
    which uses the standard AddEvent template, or the ID of a custom template, which can be retrieved with the ``List
    calendar templates`` endpoint."""

    custom_data: Optional[dict[str, Any]] = UNSET
    """Arbitary key-value pairs that can be attached to a calendar. Useful for storing additional structured data on an
    object, for example, storing external IDs to link a calendar to another system or linking to custom images for each
    calendar."""


class CalendarInputDict(TypedDict):
    title: NotRequired[str]
    timezone: NotRequired[str]
    weekday_begin: NotRequired[WeekdayBeginOrStr]
    description: NotRequired[str]
    internal_name: NotRequired[str]
    calendar_color: NotRequired[int]
    landing_page_template_id: NotRequired[str]
    embeddable_calendar_template_id: NotRequired[str]
    custom_data: NotRequired[dict[str, Any]]
