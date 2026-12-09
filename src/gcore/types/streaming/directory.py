# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel
from .directory_detail import DirectoryDetail

__all__ = ["Directory"]


class Directory(BaseModel):
    directory: DirectoryDetail
