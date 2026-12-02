# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from .tag import Tag
from .logging import Logging
from ..._models import BaseModel
from .floating_ip import FloatingIP
from .ddos_profile import DDOSProfile
from .interface_ip_family import InterfaceIPFamily
from .provisioning_status import ProvisioningStatus
from .load_balancer_statistics import LoadBalancerStatistics
from .load_balancer_instance_role import LoadBalancerInstanceRole
from .load_balancer_operating_status import LoadBalancerOperatingStatus
from .load_balancer_member_connectivity import LoadBalancerMemberConnectivity

__all__ = ["LoadBalancer", "AdditionalVip", "Flavor", "Listener", "VrrpIP"]


class AdditionalVip(BaseModel):
    ip_address: str
    """IP address"""

    subnet_id: str
    """Subnet UUID"""


class Flavor(BaseModel):
    """Load balancer flavor. Null when using the default flavor."""

    flavor_id: str
    """Flavor ID is the same as name"""

    flavor_name: str
    """Flavor name"""

    ram: int
    """RAM size in MiB"""

    vcpus: int
    """Virtual CPU count. For bare metal flavors, it's a physical CPU count"""


class Listener(BaseModel):
    id: str
    """Listener ID"""


class VrrpIP(BaseModel):
    ip_address: str
    """IP address"""

    role: LoadBalancerInstanceRole
    """LoadBalancer instance role to which VRRP IP belong"""

    subnet_id: str
    """Subnet UUID"""


class LoadBalancer(BaseModel):
    id: str
    """Load balancer ID"""

    additional_vips: List[AdditionalVip]
    """List of additional IP addresses"""

    admin_state_up: bool
    """Administrative state of the resource.

    When set to true, the resource is enabled and operational. When set to false,
    the resource is disabled and will not process traffic. Defaults to true.
    """

    created_at: datetime
    """Datetime when the load balancer was created"""

    creator_task_id: Optional[str] = None
    """Task that created this entity.

    Null when the load balancer wasn't created via a tracked task.
    """

    ddos_profile: Optional[DDOSProfile] = None
    """Loadbalancer advanced DDoS protection profile.

    Null unless requested via `with_ddos`, or when no profile is attached.
    """

    flavor: Optional[Flavor] = None
    """Load balancer flavor. Null when using the default flavor."""

    floating_ips: List[FloatingIP]
    """List of assigned floating IPs"""

    listeners: List[Listener]
    """Load balancer listeners"""

    logging: Optional[Logging] = None
    """Logging configuration. Null when logging isn't configured."""

    name: str
    """Load balancer name"""

    operating_status: LoadBalancerOperatingStatus
    """Load balancer operating status"""

    preferred_connectivity: LoadBalancerMemberConnectivity
    """
    Preferred option to establish connectivity between load balancer and its pools
    members
    """

    project_id: int
    """Project ID"""

    provisioning_status: ProvisioningStatus
    """Load balancer lifecycle status"""

    region: str
    """Region name"""

    region_id: int
    """Region ID"""

    stats: Optional[LoadBalancerStatistics] = None
    """Statistics of load balancer. Null unless requested via `show_stats`."""

    tags_v2: List[Tag]
    """List of key-value tags associated with the resource.

    A tag is a key-value pair that can be associated with a resource, enabling
    efficient filtering and grouping for better organization and management. Some
    tags are read-only and cannot be modified by the user. Tags are also integrated
    with cost reports, allowing cost data to be filtered based on tag keys or
    values.
    """

    task_id: Optional[str] = None
    """The UUID of the active task that currently holds a lock on the resource.

    This lock prevents concurrent modifications to ensure consistency. If `null`,
    the resource is not locked.
    """

    updated_at: Optional[datetime] = None
    """Datetime when the load balancer was last updated. Null until the first update."""

    vip_address: str
    """Load balancer IP address"""

    vip_fqdn: Optional[str] = None
    """Fully qualified domain name for the load balancer VIP.

    Null when no FQDN is assigned.
    """

    vip_ip_family: Optional[InterfaceIPFamily] = None
    """Load balancer IP family"""

    vip_network_id: str
    """ID of the network of the load balancer VIP port."""

    vip_port_id: str
    """The ID of the Virtual IP (VIP) port."""

    vip_subnet_id: str
    """ID of the subnet of `vip_address`.

    For a dual-stack load balancer, the subnet of the other address family is in
    `additional_vips`.
    """

    vrrp_ips: List[VrrpIP]
    """List of VRRP IP addresses"""
