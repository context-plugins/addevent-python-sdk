from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PropertyValidationError400InvalidQueryParameters(SdkBaseModel):
    """An array of invalid parameter names, and the associated reason that the property is invalid."""

    name: Optional[str] = UNSET
    reason: Optional[str] = UNSET


class PropertyValidationError400InvalidQueryParametersDict(TypedDict):
    name: NotRequired[str]
    reason: NotRequired[str]
