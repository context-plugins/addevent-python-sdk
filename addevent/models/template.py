from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Template(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier for the template. This is the value that should be used when assigning a template to an event
    or calendar."""

    name: Optional[str] = UNSET
    """The template's name."""

    template_type: Optional[str] = UNSET
    """The template type. Only templates of a single type will be returned in a list."""

    created: Optional[str] = UNSET
    """Time at which the template was created."""

    modified: Optional[str] = UNSET
    """Time at which the template was last updated."""


class TemplateDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    template_type: NotRequired[str]
    created: NotRequired[str]
    modified: NotRequired[str]
