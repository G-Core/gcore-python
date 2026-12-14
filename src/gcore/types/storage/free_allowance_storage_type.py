# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import Literal

from ..._models import BaseModel
from .free_allowance_metric import FreeAllowanceMetric

__all__ = ["FreeAllowanceStorageType"]


class FreeAllowanceStorageType(BaseModel):
    metrics: List[FreeAllowanceMetric]
    """Usage against the allowance, one entry per metric"""

    type: Literal["standard", "sftp"]
    """Storage type"""
