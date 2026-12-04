from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetrieveCalendarSubscriberErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetrieveCalendarSubscriberError:
    def map(self, status_code: int, content: bytes) -> RetrieveCalendarSubscriberErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve_calendar_subscriber_error_mapper: Final[
    ErrorMapper[RetrieveCalendarSubscriberErrorBody]
] = _RetrieveCalendarSubscriberError()
