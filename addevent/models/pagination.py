from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Pagination(SdkBaseModel):
    """Meta data about the search results and paging."""

    current_page: Optional[int] = UNSET
    """Page number of the current page of search results."""

    next_page: Optional[int] = UNSET
    """Page number of the next page of search results."""

    previous_page: Optional[int] = UNSET
    """Page number of the previous page of search results."""

    total_items: Optional[int] = UNSET
    """The total number of objects in the search results."""

    total_pages: Optional[int] = UNSET
    """The total number of pages of search results."""

    page_size: Optional[int] = UNSET
    """The number of search results per page"""


class PaginationDict(TypedDict):
    current_page: NotRequired[int]
    next_page: NotRequired[int]
    previous_page: NotRequired[int]
    total_items: NotRequired[int]
    total_pages: NotRequired[int]
    page_size: NotRequired[int]
