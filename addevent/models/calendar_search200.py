from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .calendar import Calendar, CalendarDict
from .links import Links, LinksDict
from .pagination import Pagination, PaginationDict


class CalendarSearch200(SdkBaseModel):
    pagination: Optional[Pagination] = UNSET
    """Meta data about the search results and paging."""

    links: Optional[Links] = UNSET
    """Links to additional search results."""

    calendars: Optional[list[Calendar]] = UNSET


class CalendarSearch200Dict(TypedDict):
    pagination: NotRequired[PaginationDict]
    links: NotRequired[LinksDict]
    calendars: NotRequired[list[CalendarDict]]
