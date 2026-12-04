from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Links(SdkBaseModel):
    """Links to additional search results."""

    next_page_url: Optional[str] = UNSET
    """Link to the next page of search results."""

    previous_page_url: Optional[str] = UNSET
    """Link to the previous page of search results."""


class LinksDict(TypedDict):
    next_page_url: NotRequired[str]
    previous_page_url: NotRequired[str]
