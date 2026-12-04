from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links import Links, LinksDict
from .pagination import Pagination, PaginationDict
from .subscriber import Subscriber, SubscriberDict


class SubscriberSearch200(SdkBaseModel):
    pagination: Optional[Pagination] = UNSET
    """Meta data about the search results and paging."""

    links: Optional[Links] = UNSET
    """Links to additional search results."""

    subscribers: Optional[list[Subscriber]] = UNSET


class SubscriberSearch200Dict(TypedDict):
    pagination: NotRequired[PaginationDict]
    links: NotRequired[LinksDict]
    subscribers: NotRequired[list[SubscriberDict]]
