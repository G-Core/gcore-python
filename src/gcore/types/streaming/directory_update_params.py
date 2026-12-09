# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["DirectoryUpdateParams"]


class DirectoryUpdateParams(TypedDict, total=False):
    name: str
    """Title of the directory, from 1 to 255 characters.

    The title must be unique among the directories with the same parent. Omit this
    if you don't want to change.
    """

    parent_id: Optional[int]
    """ID of a parent directory.

    Send "null" to move the directory to the root. Omit this if you don't want to
    change.
    """
