# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["RouterPrice", "EgressTraffic"]


class EgressTraffic(BaseModel):
    """Price of the outgoing traffic through the router gateway.

    The totals do not include it. Null when the router has no gateway.
    """

    discount_percent: float
    """Discount in percent. 0 when there is no discount."""

    per_gb: float
    """Price of one GB of used traffic after the discount."""

    per_gb_before_discount: float
    """Price of one GB before the discount."""


class RouterPrice(BaseModel):
    currency: str
    """Currency code."""

    discount_percent: float
    """Discount in percent. 0 when there is no discount."""

    egress_traffic: Optional[EgressTraffic] = None
    """Price of the outgoing traffic through the router gateway.

    The totals do not include it. Null when the router has no gateway.
    """

    hourly: float
    """Price per hour after the discount."""

    monthly: float
    """Price per month after the discount."""

    monthly_before_discount: float
    """Price per month before the discount."""

    tax_percent: float
    """Tax in percent. The traffic price includes it."""
