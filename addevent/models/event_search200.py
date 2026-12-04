from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event import Event, EventDict
from .links import Links, LinksDict
from .pagination import Pagination, PaginationDict


class EventSearch200(SdkBaseModel):
    pagination: Optional[Pagination] = UNSET
    """Meta data about the search results and paging."""

    links: Optional[Links] = UNSET
    """Links to additional search results."""

    events: Optional[list[Event]] = UNSET


class EventSearch200Dict(TypedDict):
    pagination: NotRequired[PaginationDict]
    links: NotRequired[LinksDict]
    events: NotRequired[list[EventDict]]
