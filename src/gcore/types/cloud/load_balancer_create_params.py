# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from .http_method import HTTPMethod
from .lb_algorithm import LbAlgorithm
from .lb_pool_protocol import LbPoolProtocol
from .interface_ip_family import InterfaceIPFamily
from .lb_listener_protocol import LbListenerProtocol
from .lb_health_monitor_type import LbHealthMonitorType
from .lb_session_persistence_type import LbSessionPersistenceType
from .laas_index_retention_policy_param import LaasIndexRetentionPolicyParam
from .load_balancer_member_connectivity import LoadBalancerMemberConnectivity

__all__ = [
    "LoadBalancerCreateParams",
    "FloatingIP",
    "FloatingIPNewInstanceFloatingIPInterfaceSerializer",
    "FloatingIPExistingInstanceFloatingIPInterfaceSerializer",
    "Listener",
    "ListenerPool",
    "ListenerPoolHealthmonitor",
    "ListenerPoolMember",
    "ListenerPoolSessionPersistence",
    "ListenerUserList",
    "Logging",
]


class LoadBalancerCreateParams(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    name: Required[str]
    """Load balancer name."""

    flavor: str
    """Load balancer flavor name"""

    floating_ip: FloatingIP
    """Floating IP configuration for assignment"""

    listeners: Iterable[Listener]
    """Load balancer listeners.

    Maximum 50 per LB (excluding Prometheus endpoint listener).
    """

    logging: Logging
    """Logging configuration"""

    preferred_connectivity: LoadBalancerMemberConnectivity
    """
    Preferred option to establish connectivity between load balancer and its pools
    members. L2 provides best performance, L3 provides less IPs usage. Applies to
    the pool members that have `instance_id` and `address`. A pool member that has
    `subnet_id` always uses that subnet.
    """

    tags: Dict[str, str]
    """Key-value tags to associate with the resource.

    A tag is a key-value pair that can be associated with a resource, enabling
    efficient filtering and grouping for better organization and management. Both
    tag keys and values have a maximum length of 255 characters. Tag keys and values
    cannot contain characters from U+0080 to U+00FF or above U+FFFF. Some tags are
    read-only and cannot be modified by the user. Tags are also integrated with cost
    reports, allowing cost data to be filtered based on tag keys or values.
    """

    vip_ip_family: InterfaceIPFamily
    """
    IP family for load balancer subnet auto-selection if `vip_network_id` is
    specified
    """

    vip_network_id: str
    """Network ID for load balancer.

    If not specified, default external network will be used. Mutually exclusive with
    `vip_port_id`
    """

    vip_port_id: str
    """The ID of an existing port of the project for the load balancer VIP.

    The port must not be attached to a device and must have no security groups. The
    listener settings control the access to the load balancer. Do not use it
    together with `vip_network_id`.
    """

    vip_subnet_id: str
    """Subnet ID for load balancer.

    If not specified, any subnet from `vip_network_id` will be selected. Ignored
    when `vip_network_id` is not specified.
    """


class FloatingIPNewInstanceFloatingIPInterfaceSerializer(TypedDict, total=False):
    source: Required[Literal["new"]]
    """A new floating IP will be created and attached to the instance.

    A floating IP is a public IP that makes the instance accessible from the
    internet, even if it only has a private IP. It works like SNAT, allowing
    outgoing and incoming traffic.
    """


class FloatingIPExistingInstanceFloatingIPInterfaceSerializer(TypedDict, total=False):
    existing_floating_id: Required[str]
    """
    An existing available floating IP id must be specified if the source is set to
    `existing`
    """

    source: Required[Literal["existing"]]
    """An existing available floating IP will be attached to the instance.

    A floating IP is a public IP that makes the instance accessible from the
    internet, even if it only has a private IP. It works like SNAT, allowing
    outgoing and incoming traffic.
    """


FloatingIP: TypeAlias = Union[
    FloatingIPNewInstanceFloatingIPInterfaceSerializer, FloatingIPExistingInstanceFloatingIPInterfaceSerializer
]


class ListenerPoolHealthmonitor(TypedDict, total=False):
    """Health monitor details"""

    delay: Required[int]
    """The time, in seconds, between sending probes to members"""

    max_retries: Required[int]
    """Number of successes before the member is switched to ONLINE state"""

    timeout: Required[int]
    """The maximum time to connect. Must be less than the delay value"""

    type: Required[LbHealthMonitorType]
    """Health monitor type. Once health monitor is created, cannot be changed."""

    admin_state_up: bool
    """Administrative state of the resource.

    When set to true, the resource is enabled and operational. When set to false,
    the resource is disabled and will not process traffic. Defaults to true.
    """

    domain_name: Optional[str]
    """Domain name for HTTP host header.

    Can only be used together with `HTTP` or `HTTPS` health monitor type. A name has
    1 to 253 characters. A name has labels that a dot separates, and can end with a
    dot. A label has 1 to 63 characters. A label starts with a letter, a digit or an
    underscore. The other characters of a label are letters, digits or hyphens. A
    label does not end with a hyphen.
    """

    expected_codes: Optional[str]
    """Expected HTTP response codes.

    Can be a single code, a comma-separated list of codes, or a single range of
    codes. Can only be used together with `HTTP` or `HTTPS` health monitor type. A
    code has three digits from 100 to 599. The first code of a range is not greater
    than the last code. For example, 200, 200,202,401,403,404, or 200-204. A value
    has 1 to 64 characters. If not specified, the default is 200.
    """

    http_method: Optional[HTTPMethod]
    """HTTP method.

    Can only be used together with `HTTP` or `HTTPS` health monitor type.
    """

    http_version: Optional[Literal["1.0", "1.1"]]
    """HTTP version.

    Can only be used together with `HTTP` or `HTTPS` health monitor type. Supported
    values: 1.0, 1.1.
    """

    max_retries_down: int
    """Number of failures before the member is switched to ERROR state."""

    url_path: Optional[str]
    """The HTTP path the health monitor requests on each member.

    Defaults to `/` if not set. Can only be used with `HTTP` or `HTTPS` health
    monitor type.

    Must start with `/` and has 1 to 255 characters. The path cannot start with
    `//`. Query strings (`?`), fragments (`#`), spaces and control characters are
    not allowed.

    Examples of valid paths:

    - `/` — check the root (most common, default)
    - `/healthz` — a dedicated health endpoint
    """


class ListenerPoolMember(TypedDict, total=False):
    address: Required[str]
    """Member IP address"""

    protocol_port: Required[int]
    """Member IP port"""

    admin_state_up: bool
    """Administrative state of the resource.

    When set to true, the resource is enabled and operational. When set to false,
    the resource is disabled and will not process traffic. Defaults to true.
    """

    backup: bool
    """
    Set to true if the member is a backup member, to which traffic will be sent
    exclusively when all non-backup members will be unreachable. It allows to
    realize ACTIVE-BACKUP load balancing without thinking about VRRP and VIP
    configuration. Default is false.
    """

    instance_id: Optional[str]
    """Either `subnet_id` or `instance_id` should be provided"""

    monitor_address: Optional[str]
    """An alternate IP address used for health monitoring of a backend member.

    Default is null which monitors the member address.
    """

    monitor_port: Optional[int]
    """An alternate protocol port used for health monitoring of a backend member.

    Default is null which monitors the member `protocol_port`.
    """

    subnet_id: Optional[str]
    """`subnet_id` in which `address` is present.

    Either `subnet_id` or `instance_id` should be provided
    """

    weight: int
    """Member weight.

    Valid values are 0 < `weight` <= 256, defaults to 1. Controls traffic
    distribution based on the pool's load balancing algorithm:

    - `ROUND_ROBIN`: Distributes connections to each member in turn according to
      weights. Higher weight = more turns in the cycle. Example: weights 3 vs 1 =
      ~75% vs ~25% of requests.
    - `LEAST_CONNECTIONS`: Sends new connections to the member with fewest active
      connections, performing round-robin within groups of the same normalized load.
      Higher weight = allowed to hold more simultaneous connections before being
      considered 'more loaded'. Example: weights 2 vs 1 means 20 vs 10 active
      connections is treated as balanced.
    - `SOURCE_IP`: Routes clients consistently to the same member by hashing client
      source IP; hash result is modulo total weight of running members. Higher
      weight = more hash buckets, so more client IPs map to that member. Example:
      weights 2 vs 1 = roughly two-thirds of distinct client IPs map to the
      higher-weight member.
    """


class ListenerPoolSessionPersistence(TypedDict, total=False):
    """Session persistence details"""

    type: Required[LbSessionPersistenceType]
    """Session persistence type"""

    cookie_name: Optional[str]
    """Cookie name. Required for the `APP_COOKIE` type. Not allowed for other types."""

    persistence_granularity: Optional[str]
    """Subnet mask if `source_ip` is used. For UDP ports only"""

    persistence_timeout: Optional[int]
    """Session persistence timeout. For UDP ports only"""


class ListenerPool(TypedDict, total=False):
    lb_algorithm: Required[LbAlgorithm]
    """Load balancer algorithm"""

    name: Required[str]
    """Pool name"""

    protocol: Required[LbPoolProtocol]
    """Protocol"""

    ca_secret_id: Optional[str]
    """Secret ID of CA certificate bundle"""

    crl_secret_id: Optional[str]
    """Secret ID of CA revocation list file"""

    healthmonitor: Optional[ListenerPoolHealthmonitor]
    """Health monitor details"""

    members: Iterable[ListenerPoolMember]
    """Pool members"""

    secret_id: Optional[str]
    """Secret ID for TLS client authentication to the member servers"""

    session_persistence: Optional[ListenerPoolSessionPersistence]
    """Session persistence details"""

    timeout_client_data: Optional[int]
    """Frontend client inactivity timeout in milliseconds.

    We are recommending to use `listener.timeout_client_data` instead.
    """

    timeout_member_connect: Optional[int]
    """Backend member connection timeout in milliseconds"""

    timeout_member_data: Optional[int]
    """Backend member inactivity timeout in milliseconds"""


class ListenerUserList(TypedDict, total=False):
    encrypted_password: Required[str]
    """
    Password hash for HTTP basic authentication in crypt(3) format, for example
    SHA-256 ($5$) or bcrypt ($2b$). Do not send the password as plain text. Do not
    use the $apr1$ format.
    """

    username: Required[str]
    """Username for HTTP basic authentication.

    Use 3 to 32 letters, digits, periods, underscores or hyphens. Start with a
    letter or a digit. Do not end with a hyphen. Do not use spaces.
    """


class Listener(TypedDict, total=False):
    name: Required[str]
    """Load balancer listener name"""

    protocol: Required[LbListenerProtocol]
    """Load balancer listener protocol"""

    protocol_port: Required[int]
    """Protocol port"""

    allowed_cidrs: Optional[SequenceNotStr[str]]
    """Network CIDRs from which service will be accessible. Order-insensitive."""

    connection_limit: int
    """Limit of the simultaneous connections.

    If -1 is provided, it is translated to the default value 100000.
    """

    insert_x_forwarded: bool
    """Add headers X-Forwarded-For, X-Forwarded-Port, X-Forwarded-Proto to requests.

    Only used with HTTP or `TERMINATED_HTTPS` protocols.
    """

    pools: Iterable[ListenerPool]
    """Member pools"""

    secret_id: str
    """
    ID of the secret where PKCS12 file is stored for `TERMINATED_HTTPS` or
    PROMETHEUS listener
    """

    sni_secret_id: SequenceNotStr[str]
    """
    List of secrets IDs containing PKCS12 format certificate/key bundles for
    `TERMINATED_HTTPS` or PROMETHEUS listeners
    """

    timeout_client_data: Optional[int]
    """Frontend client inactivity timeout in milliseconds"""

    timeout_member_connect: Optional[int]
    """Backend member connection timeout in milliseconds.

    We are recommending to use `pool.timeout_member_connect` instead.
    """

    timeout_member_data: Optional[int]
    """Backend member inactivity timeout in milliseconds.

    We are recommending to use `pool.timeout_member_data` instead.
    """

    user_list: Iterable[ListenerUserList]
    """Load balancer listener list of username and encrypted password items"""


class Logging(TypedDict, total=False):
    """Logging configuration"""

    destination_region_id: Optional[int]
    """Destination region id to which the logs will be written"""

    enabled: bool
    """Enable/disable forwarding logs to LaaS"""

    retention_policy: Optional[LaasIndexRetentionPolicyParam]
    """The logs retention policy"""

    topic_name: Optional[str]
    """The topic name to which the logs will be written"""
