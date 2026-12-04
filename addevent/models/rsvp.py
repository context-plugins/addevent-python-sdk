from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_rsvp_settings import EventRsvpSettings, EventRsvpSettingsDict
from .event_rsvp_stats import EventRsvpStats, EventRsvpStatsDict


class Rsvp(SdkBaseModel):
    settings: Optional[EventRsvpSettings] = UNSET
    """The event's RSVP settings. These settings only apply if ``rsvp_enabled`` is set to ``true``."""

    stats: Optional[EventRsvpStats] = UNSET
    """The event's RSVP stats."""


class RsvpDict(TypedDict):
    settings: NotRequired[EventRsvpSettingsDict]
    stats: NotRequired[EventRsvpStatsDict]
