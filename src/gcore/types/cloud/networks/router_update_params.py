# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

__all__ = ["RouterUpdateParams", "ExternalGatewayInfo", "Route"]


class RouterUpdateParams(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    external_gateway_info: Optional[ExternalGatewayInfo]
    """
    A merge patch of the gateway: an omitted field keeps the current value of the
    router.
    """

    name: str
    """New name of router"""

    routes: Iterable[Route]
    """List of custom routes."""


class ExternalGatewayInfo(TypedDict, total=False):
    """
    A merge patch of the gateway: an omitted field keeps the current value of the router.
    """

    enable_snat: bool
    """Is SNAT enabled.

    If omitted, the router keeps its current value. A new external gateway gets
    true.
    """

    network_id: str
    """ID of the external network to connect the router to.

    If omitted, the router keeps its current external network. If the router has no
    external gateway, the platform selects one.
    """


class Route(TypedDict, total=False):
    destination: Required[str]
    """CIDR of destination IPv4 or IPv6 subnet."""

    nexthop: Required[str]
    """
    IPv4 or IPv6 address to forward traffic to if it's destination IP matches
    'destination' CIDR.
    """
