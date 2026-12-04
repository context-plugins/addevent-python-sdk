from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attendee import Attendee, AttendeeDict
from .links import Links, LinksDict
from .pagination import Pagination, PaginationDict


class AttendeeSearch200(SdkBaseModel):
    pagination: Optional[Pagination] = UNSET
    """Meta data about the search results and paging."""

    links: Optional[Links] = UNSET
    """Links to additional search results."""

    rsvps: Optional[list[Attendee]] = UNSET


class AttendeeSearch200Dict(TypedDict):
    pagination: NotRequired[PaginationDict]
    links: NotRequired[LinksDict]
    rsvps: NotRequired[list[AttendeeDict]]
