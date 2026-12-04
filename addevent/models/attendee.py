from __future__ import annotations

from typing import Any

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geolocation import Geolocation, GeolocationDict


class Attendee(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier of the RSVP attendee."""

    event_id: Optional[str] = UNSET
    """The ID of the event associated with the RSVP attendee."""

    email: Optional[EmailStr] = UNSET
    """Email address of the attendee. Update and reminder emails about the event will be sent to this email address."""

    attending: Optional[str] = UNSET
    """The attendee's response to the event. Attendee response is one of the following values: ``going``, ``maybe``,
    ``not-going``."""

    rsvp_form_data: Optional[dict[str, Any]] = UNSET
    """Values entered by the user in the RSVP form when responding to the event. The default RSVP form contains a single
    input field to collect the user's name (``name``). Other data can be collected using a custom RSVP form."""

    rsvp_form_labels: Optional[dict[str, Any]] = UNSET
    """The names of the input fields for the RSVP form. The names of these input fields can be matched to the values
    entered by the attendee using the keys of both objects."""

    geo_location: Optional[Geolocation] = UNSET
    """The user's location where they subscribed to a calendar or RSVPd to an event. Note that for users that are
    located in regions covered by GDPR, this data is automatically annonymized. You can also choose to annonymize all
    geolcation data collection for your account from your settings page."""

    created: Optional[str] = UNSET
    """Time at which the attendee was created."""

    modified: Optional[str] = UNSET
    """Time at which the attendee was last updated."""


class AttendeeDict(TypedDict):
    id: NotRequired[str]
    event_id: NotRequired[str]
    email: NotRequired[EmailStr]
    attending: NotRequired[str]
    rsvp_form_data: NotRequired[dict[str, Any]]
    rsvp_form_labels: NotRequired[dict[str, Any]]
    geo_location: NotRequired[GeolocationDict]
    created: NotRequired[str]
    modified: NotRequired[str]
