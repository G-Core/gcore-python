# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["RouterCreateParams", "ExternalGatewayInfo", "Interface", "Route"]


class RouterCreateParams(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    name: Required[str]
    """name of router"""

    external_gateway_info: Optional[ExternalGatewayInfo]
    """External gateway configuration.

    Omit `network_id` to let the platform select the external network. If omitted,
    the router is created without an external gateway.
    """

    interfaces: Optional[Iterable[Interface]]
    """List of interfaces to attach to router immediately after creation."""

    routes: Optional[Iterable[Route]]
    """List of custom routes."""


class ExternalGatewayInfo(TypedDict, total=False):
    """External gateway configuration.

    Omit `network_id` to let the platform select the external network. If omitted, the router is created without an external gateway.
    """

    enable_snat: bool
    """Is SNAT enabled. Defaults to true."""

    network_id: str
    """ID of the external network to connect the router to.

    If omitted, the platform selects one.
    """


class Interface(TypedDict, total=False):
    subnet_id: Required[str]
    """id of the subnet to attach to."""

    type: Literal["subnet"]
    """Interface type. `subnet`: attach the router to the subnet `subnet_id`."""


class Route(TypedDict, total=False):
    destination: Required[str]
    """CIDR of destination IPv4 or IPv6 subnet."""

    nexthop: Required[str]
    """
    IPv4 or IPv6 address to forward traffic to if it's destination IP matches
    'destination' CIDR.
    """
