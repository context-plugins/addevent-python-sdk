from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CalendarStats(SdkBaseModel):
    subscriber_active_count: Optional[int] = UNSET
    """The number of active subscribers on the calendar. An active subscriber means that the calendar feed has synced
    within the last 30 days."""

    subscribers_all_count: Optional[int] = UNSET
    """The total number of subscribers on the calendar. This includes all active subscribers, as well as inactive
    subscribers (which means that the calendar feed has not synced within the last 30 days), and calendar subscribers
    who were manually blocked by the calendar owner."""

    events_count: Optional[int] = UNSET
    """The total number of events on the calendar."""


class CalendarStatsDict(TypedDict):
    subscriber_active_count: NotRequired[int]
    subscribers_all_count: NotRequired[int]
    events_count: NotRequired[int]
