# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List
from datetime import datetime

from ..._models import BaseModel
from .free_allowance_storage_type import FreeAllowanceStorageType

__all__ = ["FreeAllowance"]


class FreeAllowance(BaseModel):
    period_end: datetime
    """End of the counted period, when the allowance resets (exclusive)"""

    period_start: datetime
    """Start of the counted period: the 1st of the current month (UTC)"""

    results: List[FreeAllowanceStorageType]
    """Allowance per storage type; empty when the client's plan has no free tier"""
