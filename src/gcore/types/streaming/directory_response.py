# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .directory_base import DirectoryBase

__all__ = ["DirectoryResponse"]


class DirectoryResponse(BaseModel):
    """Response with a single directory.

    The directory object is wrapped in the "directory" key.
    """

    directory: DirectoryBase
