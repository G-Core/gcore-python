# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from .directory_base import DirectoryBase
from .directory_content_item import DirectoryContentItem

__all__ = ["DirectoryDetail"]


class DirectoryDetail(DirectoryBase):
    items: List[DirectoryContentItem]
    """Contents of the directory, subdirectories and videos in one list.

    Paginated, see the "page" and "per_page" parameters. Empty array if the
    directory is empty or the page is past the end.
    """
