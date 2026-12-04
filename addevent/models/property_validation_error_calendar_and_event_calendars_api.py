from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PropertyValidationErrorCalendarAndEventCalendarsApi(SdkBaseModel):
    name: Optional[str] = UNSET
    reason: Optional[str] = UNSET


class PropertyValidationErrorCalendarAndEventCalendarsApiDict(TypedDict):
    name: NotRequired[str]
    reason: NotRequired[str]
