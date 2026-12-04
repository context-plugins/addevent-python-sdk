from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventRsvpSettings(SdkBaseModel):
    """The event's RSVP settings. These settings only apply if ``rsvp_enabled`` is set to ``true``."""

    rsvp_form_id: Optional[str] = UNSET
    """The ID of the custom event landing page template that is associated with the event. The value ``default``
    indicates that the standard AddEvent template is being used."""

    seats_limited: Optional[bool] = UNSET
    """Whether the number of seats for an event is limited. If ``true``, then a limit of ``seats_limit`` responses
    applies to the event. If ``false`` there is no limit to the number of responses that will be accepted."""

    seats_limit: Optional[int] = UNSET
    """The number of seats that the event is limited to. Once this limit is reached, no additional responses will be
    accepted for the event."""

    inactive: Optional[bool] = UNSET
    """Whether the event is still accepting RSVP responses. If ``true``, then no additional responses will be accepted
    for the event."""

    notify_emails: Optional[str] = UNSET
    """A comma-separated list of email addresses that will be sent internal notification emails based on the
    ``notify_frequency`` setting."""

    notify_frequency: Optional[str] = UNSET
    """Indicates how often internal notification emails should be sent for new RSVP attendees:

    * ``none``: don't send any notification emails
    * ``all``: send a notification email for each new RSVP attendee
    * ``summary``: send a daily summary email with a list of the new RSVP attendees from that day"""


class EventRsvpSettingsDict(TypedDict):
    rsvp_form_id: NotRequired[str]
    seats_limited: NotRequired[bool]
    seats_limit: NotRequired[int]
    inactive: NotRequired[bool]
    notify_emails: NotRequired[str]
    notify_frequency: NotRequired[str]
