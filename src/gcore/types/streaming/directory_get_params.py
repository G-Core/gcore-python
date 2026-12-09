# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DirectoryGetParams"]


class DirectoryGetParams(TypedDict, total=False):
    page: int
    """Page number. Starts at 1."""

    per_page: int
    """Number of directory items (subdirectories and videos) per page.

    The maximum is 100, a larger value is reduced to 100.
    """

    search: str
    """Case-insensitive search by part of the name or slug of subdirectories and
    videos.

    When set, the search covers all levels of the client's directories, not only the
    requested one. The characters "\\__" and "%" in the search text work as wildcards
    (any one character, any number of characters). The "items_count" field does not
    depend on it.
    """
