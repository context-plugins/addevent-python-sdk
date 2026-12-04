from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .geolocation import Geolocation, GeolocationDict


class Subscriber(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier of the calendar subscriber."""

    calendar_id: Optional[str] = UNSET
    """The ID of the calendar that this subscriber is associated with."""

    subscriber_status: Optional[str] = UNSET
    """Indicates whether the calendar subscriber's feed has recently updated or if the subscriber is blocked. Subscriber
    status is one of the following values:
    * ``active``: the calendar feed has synced within the last 30 days
    * ``inactive``: the calendar feed has not synced within the last 30 days
    * ``blocked``: the subscriber has been blocked by the calendar owner. The calendar feed appears as empty for the
        subscriber"""

    calendar_type: Optional[str] = UNSET
    """Calendar service that was used to subscribe to the calendar. Calendar type is one of the following values:
    ``apple``, ``appleical``, ``google``, ``office365``, ``outlook``, ``outlookcom``, ``yahoo``, ``other``."""

    sync_count: Optional[int] = UNSET
    """The number of times that the subscriber's calendar feed has synced."""

    synced: Optional[str] = UNSET
    """Time at which the subscriber last pulled an updated calendar feed. The subscriber's calendar should reflect the
    AddEvent calendar at this point in time."""

    subscriber_form_data: Optional[dict[str, Any]] = UNSET
    """The values entered by the user in the subscriber form before subscribing to this calendar. If users can subscribe
    to the calendar anonymously, then this object will be empty."""

    subscriber_form_labels: Optional[dict[str, Any]] = UNSET
    """The names of the input fields for the subscriber form. The names of these input fields can be matched to the
    values entered by the subscriber using the keys of both objects. If users can subscribe to the calendar anonymously,
    then this object will be empty."""

    geo_location: Optional[Geolocation] = UNSET
    """The user's location where they subscribed to a calendar or RSVPd to an event. Note that for users that are
    located in regions covered by GDPR, this data is automatically annonymized. You can also choose to annonymize all
    geolcation data collection for your account from your settings page."""

    created: Optional[str] = UNSET
    """Time at which the subscriber was created."""


class SubscriberDict(TypedDict):
    id: NotRequired[str]
    calendar_id: NotRequired[str]
    subscriber_status: NotRequired[str]
    calendar_type: NotRequired[str]
    sync_count: NotRequired[int]
    synced: NotRequired[str]
    subscriber_form_data: NotRequired[dict[str, Any]]
    subscriber_form_labels: NotRequired[dict[str, Any]]
    geo_location: NotRequired[GeolocationDict]
    created: NotRequired[str]
