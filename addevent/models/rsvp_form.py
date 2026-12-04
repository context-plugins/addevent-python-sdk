from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RsvpForm(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for the RSVP form. This is the value that should be used when assigning an RSVP form to an
    event."""

    name: Optional[str] = UNSET
    """The template's name."""

    created: Optional[str] = UNSET
    """Time at which the RSVP form was created."""

    modified: Optional[str] = UNSET
    """Time at which the RSVP form was last updated."""


class RsvpFormDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    created: NotRequired[str]
    modified: NotRequired[str]
