from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rsvp import Rsvp, RsvpDict


class Event(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for the event."""

    unique_key: Optional[str] = UNSET
    """Public identifier for the event that is used for sharing the event."""

    title: Optional[str] = UNSET
    """The event's title."""

    calendar_id: Optional[str] = UNSET
    """The ID of the calendar that the event is associated with."""

    datetime_start: Optional[str] = UNSET
    """The start date & time of the event. Datetimes are in ``YYYY-MM-DD hh:mm:ss`` format e.g. 2023-11-28 10:00:00"""

    datetime_end: Optional[str] = UNSET
    """The end date & time of the event. Datetimes are in ``YYYY-MM-DD hh:mm:ss`` format e.g. 2023-11-28 10:00:00"""

    all_day_event: Optional[bool] = UNSET
    """Whether the event is an all day event."""

    timezone: Optional[str] = UNSET
    """The event's timezone. The value ``floating`` means that the event will appear at the same time in each user's
    timezone. For example, the event will be at 2 pm local time for users in Paris and 2 pm local time for users in San
    Francisco."""

    recurring_rule: Optional[str] = UNSET
    """The event's recurring rule in the iCalendar Standard's format. If this value is empty, then the event does not
    repeat."""

    description: Optional[str] = UNSET
    """The event's description."""

    internal_name: Optional[str] = UNSET
    """An internal name for the event. This will not be displayed publicly."""

    location: Optional[str] = UNSET
    """The location of the event. This can be an address or a URL, for example, a meeting or webinar link."""

    location_id: Optional[int] = UNSET
    """The ID of a saved location that is associated with the event. The value ``0`` indicates that a saved location is
    not being used."""

    organizer_name: Optional[str] = UNSET
    """The event organizer's name."""

    organizer_email: Optional[EmailStr] = UNSET
    """The event organizer's email."""

    reminder: Optional[int] = UNSET
    """The number of minutes prior to the start of an event that a reminder notification will be sent to the user via
    their calendar app. Event reminders are currently only supported by:
    * Apple Calendar
    * Outlook desktop
    * Office 365 and Outlook.com (when using the Microsoft Events API)"""

    color: Optional[int] = UNSET
    """The event's color. This appears in the dashboard and on calendar landing pages or embeddable calendars. Values
    are between ``1`` and ``20`` and correspond to the colors on the calendar's palette."""

    free_busy: Optional[str] = UNSET
    """Indicates whether the event appears as *free* or *busy* in the user's calendar. Values are ``free``, ``busy``, or
    ``default``."""

    landing_page_template_id: Optional[str] = UNSET
    """The ID of the custom event landing page template that is associated with the event. The value ``default``
    indicates that the standard AddEvent template is being used."""

    rsvp_enabled: Optional[bool] = UNSET
    """Whether the event requires a user to respond and enter their information before adding the event to their
    calendar."""

    rsvp: Optional[Rsvp] = UNSET
    custom_data: Optional[dict[str, Any]] = UNSET
    """Arbitary key-value pairs that can be attached to an event. Useful for storing additional structured data on an
    object, for example, storing external IDs to link an event to another system or linking to custom images for each
    event."""

    link_long: Optional[str] = UNSET
    """The public URL to the event landing page. Used for sharing the event."""

    link_short: Optional[str] = UNSET
    """The public short URL to the event landing page. Used for sharing the event."""

    created: Optional[str] = UNSET
    """Time at which the event was created."""

    modified: Optional[str] = UNSET
    """Time at which the event was last updated."""


class EventDict(TypedDict):
    id: NotRequired[str]
    unique_key: NotRequired[str]
    title: NotRequired[str]
    calendar_id: NotRequired[str]
    datetime_start: NotRequired[str]
    datetime_end: NotRequired[str]
    all_day_event: NotRequired[bool]
    timezone: NotRequired[str]
    recurring_rule: NotRequired[str]
    description: NotRequired[str]
    internal_name: NotRequired[str]
    location: NotRequired[str]
    location_id: NotRequired[int]
    organizer_name: NotRequired[str]
    organizer_email: NotRequired[EmailStr]
    reminder: NotRequired[int]
    color: NotRequired[int]
    free_busy: NotRequired[str]
    landing_page_template_id: NotRequired[str]
    rsvp_enabled: NotRequired[bool]
    rsvp: NotRequired[RsvpDict]
    custom_data: NotRequired[dict[str, Any]]
    link_long: NotRequired[str]
    link_short: NotRequired[str]
    created: NotRequired[str]
    modified: NotRequired[str]
