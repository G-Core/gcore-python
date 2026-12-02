# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .interface_ip_family import InterfaceIPFamily

__all__ = [
    "ReservedFixedIPCreateParams",
    "NewReservedFixedIPExternalSerializer",
    "NewReservedFixedIPSpecificSubnetSerializer",
    "NewReservedFixedIPAnySubnetSerializer",
    "NewReservedFixedIPSpecificIPAddressSerializer",
    "NewReservedFixedIPSpecificPortSerializer",
]


class NewReservedFixedIPExternalSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    type: Required[Literal["external"]]
    """Type of the reserved fixed IP.

    `external`: the platform selects an address in a public network. `subnet`: an
    address in the subnet `subnet_id`. `any_subnet`: an address in a subnet of the
    network `network_id`. `ip_address`: the address `ip_address` in the network
    `network_id`. `port`: the address of the port `port_id`.
    """

    ip_family: Optional[InterfaceIPFamily]
    """Which subnets should be selected: IPv4, IPv6 or use dual stack."""

    is_vip: bool
    """If reserved fixed IP is a VIP"""


class NewReservedFixedIPSpecificSubnetSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    subnet_id: Required[str]
    """Reserved fixed IP will be allocated in this subnet"""

    type: Required[Literal["subnet"]]
    """Type of the reserved fixed IP.

    `external`: the platform selects an address in a public network. `subnet`: an
    address in the subnet `subnet_id`. `any_subnet`: an address in a subnet of the
    network `network_id`. `ip_address`: the address `ip_address` in the network
    `network_id`. `port`: the address of the port `port_id`.
    """

    is_vip: bool
    """If reserved fixed IP is a VIP"""


class NewReservedFixedIPAnySubnetSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    network_id: Required[str]
    """Reserved fixed IP will be allocated in a subnet of this network"""

    type: Required[Literal["any_subnet"]]
    """Type of the reserved fixed IP.

    `external`: the platform selects an address in a public network. `subnet`: an
    address in the subnet `subnet_id`. `any_subnet`: an address in a subnet of the
    network `network_id`. `ip_address`: the address `ip_address` in the network
    `network_id`. `port`: the address of the port `port_id`.
    """

    ip_family: Optional[InterfaceIPFamily]
    """Which subnets should be selected: IPv4, IPv6 or use dual stack."""

    is_vip: bool
    """If reserved fixed IP is a VIP"""


class NewReservedFixedIPSpecificIPAddressSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    ip_address: Required[str]
    """Reserved fixed IP will be allocated the given IP address"""

    network_id: Required[str]
    """Reserved fixed IP will be allocated in a subnet of this network"""

    type: Required[Literal["ip_address"]]
    """Type of the reserved fixed IP.

    `external`: the platform selects an address in a public network. `subnet`: an
    address in the subnet `subnet_id`. `any_subnet`: an address in a subnet of the
    network `network_id`. `ip_address`: the address `ip_address` in the network
    `network_id`. `port`: the address of the port `port_id`.
    """

    is_vip: bool
    """If reserved fixed IP is a VIP"""


class NewReservedFixedIPSpecificPortSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    port_id: Required[str]
    """
    Port ID to make a reserved fixed IP (for example, `vip_port_id` of the Load
    Balancer entity).
    """

    type: Required[Literal["port"]]
    """Type of the reserved fixed IP.

    `external`: the platform selects an address in a public network. `subnet`: an
    address in the subnet `subnet_id`. `any_subnet`: an address in a subnet of the
    network `network_id`. `ip_address`: the address `ip_address` in the network
    `network_id`. `port`: the address of the port `port_id`.
    """


ReservedFixedIPCreateParams: TypeAlias = Union[
    NewReservedFixedIPExternalSerializer,
    NewReservedFixedIPSpecificSubnetSerializer,
    NewReservedFixedIPAnySubnetSerializer,
    NewReservedFixedIPSpecificIPAddressSerializer,
    NewReservedFixedIPSpecificPortSerializer,
]
