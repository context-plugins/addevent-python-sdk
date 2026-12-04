from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attending import Attending, AttendingOrStr
from .enums.notify import NotifyOrStr


class AttendeeInput(SdkBaseModel):
    email: Optional[EmailStr] = UNSET
    """Email address of the RSVP attendee. Update and reminder emails about the event will be sent to this email
    address. Email addresses must be unique for each attendee of a given event."""

    attending: AttendingOrStr = Attending.GOING
    """The attendee's response to the event. The following responses are allowed: ``going``, ``maybe``,
    ``not-going``."""

    notify: Optional[NotifyOrStr] = UNSET
    """By default, no attendee confirmation or organizer notification emails are sent when a new RSVP attendee is
    created via the API. If this parameter is set to ``active`` then when a new RSVP attendee is created via the API:

    * an attendee confirmation email is sent to the RSVP attendee's email address if confirmation emails are enabled for
        the event
    * an internal organizer notification email is sent to to the organizer notification email addresses listed under
        RSVP settings(``notify_emails``) if ``notify_frequency`` is set to ``all`` for an event.

    Note that attendee reminder and follow-up emails are not affected by this setting."""

    rsvp_form_data: Optional[dict[str, Any]] = UNSET
    """The default RSVP form has one required input field (``name``: the user's name). **You must provide a value for
    this field when making the request.**

    Create a custom RSVP forms to collect additional information about your RSVP attendees -
    https://dashboard.addevent.com/forms/rsvp"""


class AttendeeInputDict(TypedDict):
    email: NotRequired[EmailStr]
    attending: NotRequired[AttendingOrStr]
    notify: NotRequired[NotifyOrStr]
    rsvp_form_data: NotRequired[dict[str, Any]]
