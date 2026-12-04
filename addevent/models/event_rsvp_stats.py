from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventRsvpStats(SdkBaseModel):
    """The event's RSVP stats."""

    seats_left: Optional[int] = UNSET
    """The number of seats left for the event. Calculated as ``seats_limit - count_going``."""

    count_total: Optional[int] = UNSET
    """The total number of RSVP attendees who have responded to an event, regardless of their response."""

    count_going: Optional[int] = UNSET
    """The number of RSVP attendees who have responded ``going`` to an event."""

    count_maybe: Optional[int] = UNSET
    """The number of RSVP attendees who have responded ``maybe`` to an event."""

    count_cantgo: Optional[int] = UNSET
    """The number of RSVP attendees who have responded ``not-going`` to an event."""


class EventRsvpStatsDict(TypedDict):
    seats_left: NotRequired[int]
    count_total: NotRequired[int]
    count_going: NotRequired[int]
    count_maybe: NotRequired[int]
    count_cantgo: NotRequired[int]
