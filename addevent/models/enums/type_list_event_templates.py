from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListEventTemplates(str, Enum):
    EVENT_LANDING = "event-landing"

    __str__ = str.__str__


TypeListEventTemplatesOrStr: TypeAlias = Annotated[
    TypeListEventTemplates | str, open_enum_validator(TypeListEventTemplates)
]
