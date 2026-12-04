from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Geolocation(SdkBaseModel):
    """The user's location where they subscribed to a calendar or RSVPd to an event. Note that for users that are
    located in regions covered by GDPR, this data is automatically annonymized. You can also choose to annonymize all
    geolcation data collection for your account from your settings page."""

    ip: Optional[str] = UNSET
    city: Optional[str] = UNSET
    region: Optional[str] = UNSET
    country: Optional[str] = UNSET
    location: Optional[str] = UNSET
    postal: Optional[str] = UNSET


class GeolocationDict(TypedDict):
    ip: NotRequired[str]
    city: NotRequired[str]
    region: NotRequired[str]
    country: NotRequired[str]
    location: NotRequired[str]
    postal: NotRequired[str]
