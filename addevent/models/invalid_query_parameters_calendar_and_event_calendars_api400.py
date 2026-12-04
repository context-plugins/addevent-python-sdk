from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .property_validation_error400_invalid_query_parameters import (
    PropertyValidationError400InvalidQueryParameters,
    PropertyValidationError400InvalidQueryParametersDict,
)


class InvalidQueryParametersCalendarAndEventCalendarsApi400(SdkBaseModel):
    error_id: Optional[str] = UNSET
    """A UUID which can be used to troubleshoot the error."""

    error_message: Optional[str] = UNSET
    """Additional information about the error."""

    property_validation_errors: Optional[list[PropertyValidationError400InvalidQueryParameters]] = UNSET


class InvalidQueryParametersCalendarAndEventCalendarsApi400Dict(TypedDict):
    error_id: NotRequired[str]
    error_message: NotRequired[str]
    property_validation_errors: NotRequired[list[PropertyValidationError400InvalidQueryParametersDict]]
