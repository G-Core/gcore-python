# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import Annotated, TypeAlias

from ..._utils import PropertyInfo
from .directory_item import DirectoryItem
from .directory_video import DirectoryVideo

__all__ = ["DirectoryContentItem"]

DirectoryContentItem: TypeAlias = Annotated[
    Union[DirectoryItem, DirectoryVideo], PropertyInfo(discriminator="item_type")
]
