# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["DirectoryCreateParams"]


class DirectoryCreateParams(TypedDict, total=False):
    name: Required[str]
    """Title of the directory, from 1 to 255 characters.

    The title must be unique among the directories with the same parent.
    """

    parent_id: Optional[int]
    """ID of a parent directory. "null" if it's in the root."""
