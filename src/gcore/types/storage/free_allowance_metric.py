# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["FreeAllowanceMetric"]


class FreeAllowanceMetric(BaseModel):
    billable: float
    """Usage above the allowance, billed at pay-as-you-go prices"""

    limit: float
    """Free allowance for the month; never prorated"""

    name: Literal["storage", "egress", "requests"]
    """Metric"""

    status: Literal["ok", "warning", "exceeded"]
    """
    ok below the warning threshold, warning from it, exceeded once the allowance is
    used up
    """

    unit: Literal["gib_month", "gb", "requests"]
    """Unit of used, limit and billable"""

    used: float
    """Usage in the period"""
