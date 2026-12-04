from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .property_validation_error_calendar_and_event_calendars_api import (
    PropertyValidationErrorCalendarAndEventCalendarsApi,
    PropertyValidationErrorCalendarAndEventCalendarsApiDict,
)


class InvalidRequestBodyModel400(SdkBaseModel):
    error_id: Optional[str] = UNSET
    """A UUID which can be used to troubleshoot the error."""

    error_message: Optional[str] = UNSET
    """Additional information about the error."""

    property_validation_errors: Optional[list[PropertyValidationErrorCalendarAndEventCalendarsApi]] = UNSET
    """An array of invalid property names, and the associated reason that the property is invalid."""


class InvalidRequestBodyModel400Dict(TypedDict):
    error_id: NotRequired[str]
    error_message: NotRequired[str]
    property_validation_errors: NotRequired[list[PropertyValidationErrorCalendarAndEventCalendarsApiDict]]
