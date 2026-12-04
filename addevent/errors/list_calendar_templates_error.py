from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.invalid_query_parameters_model400 import InvalidQueryParametersModel400

ListCalendarTemplatesErrorBody: TypeAlias = InvalidQueryParametersModel400 | RawError


@dataclass(frozen=True, slots=True)
class _ListCalendarTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListCalendarTemplatesErrorBody:
        match status_code:
            case 400:
                return decode_json[InvalidQueryParametersModel400](content)
            case _:
                return RawError(status_code, content)


list_calendar_templates_error_mapper: Final[ErrorMapper[ListCalendarTemplatesErrorBody]] = _ListCalendarTemplatesError()
