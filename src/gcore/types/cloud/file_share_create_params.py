# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = [
    "FileShareCreateParams",
    "CreateStandardFileShareSerializer",
    "CreateStandardFileShareSerializerNetwork",
    "CreateStandardFileShareSerializerAccess",
    "CreateDdnFileShareSerializer",
    "CreateDdnFileShareSerializerShareSettings",
    "CreateVastFileShareSerializer",
    "CreateVastFileShareSerializerShareSettings",
    "CreateVastFileShareSerializerShareSettingsQuota",
    "CreateVastFileShareSerializerShareSettingsQuotaDefaultGroupQuota",
    "CreateVastFileShareSerializerShareSettingsQuotaDefaultUserQuota",
]


class CreateStandardFileShareSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    name: Required[str]
    """File share name"""

    network: Required[CreateStandardFileShareSerializerNetwork]
    """File share network configuration"""

    protocol: Required[Literal["NFS"]]
    """File share protocol"""

    size: Required[int]
    """File share size in GiB"""

    access: Iterable[CreateStandardFileShareSerializerAccess]
    """Access Rules"""

    tags: Dict[str, str]
    """Key-value tags to associate with the resource.

    A tag is a key-value pair that can be associated with a resource, enabling
    efficient filtering and grouping for better organization and management. Both
    tag keys and values have a maximum length of 255 characters. Tag keys and values
    cannot contain characters from U+0080 to U+00FF or above U+FFFF. Some tags are
    read-only and cannot be modified by the user. Tags are also integrated with cost
    reports, allowing cost data to be filtered based on tag keys or values.
    """

    type_name: Literal["standard"]
    """Standard file share type"""

    volume_type: Literal["default_share_type"]
    """Deprecated. Use `type_name` instead."""


class CreateStandardFileShareSerializerNetwork(TypedDict, total=False):
    """File share network configuration"""

    network_id: Required[str]
    """Network ID."""

    subnet_id: str
    """Subnetwork ID.

    If the subnet is not selected, it will be selected automatically.
    """


class CreateStandardFileShareSerializerAccess(TypedDict, total=False):
    access_mode: Required[Literal["ro", "rw"]]
    """Access mode"""

    ip_address: Required[str]
    """Source IP or network"""


class CreateDdnFileShareSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    name: Required[str]
    """File share name"""

    protocol: Required[Literal["LUSTRE"]]
    """File share protocol"""

    size: Required[int]
    """File share size in GiB"""

    share_settings: CreateDdnFileShareSerializerShareSettings
    """Configuration settings for the share"""

    tags: Dict[str, str]
    """Key-value tags to associate with the resource.

    A tag is a key-value pair that can be associated with a resource, enabling
    efficient filtering and grouping for better organization and management. Both
    tag keys and values have a maximum length of 255 characters. Tag keys and values
    cannot contain characters from U+0080 to U+00FF or above U+FFFF. Some tags are
    read-only and cannot be modified by the user. Tags are also integrated with cost
    reports, allowing cost data to be filtered based on tag keys or values.
    """

    type_name: Literal["ddn"]
    """DDN file share type"""

    volume_type: Literal["ddn_share_type"]
    """Deprecated. Use `type_name` instead."""


class CreateDdnFileShareSerializerShareSettings(TypedDict, total=False):
    """Configuration settings for the share"""

    gid: int
    """When set created file share will be owned by user with given GID"""

    uid: int
    """When set created file share will be owned by group with given UID"""


class CreateVastFileShareSerializer(TypedDict, total=False):
    project_id: int
    """Project ID"""

    region_id: int
    """Region ID"""

    name: Required[str]
    """File share name"""

    protocol: Required[Literal["NFS"]]
    """File share protocol"""

    size: Required[int]
    """File share size in GiB"""

    share_settings: CreateVastFileShareSerializerShareSettings
    """Configuration settings for the share"""

    tags: Dict[str, str]
    """Key-value tags to associate with the resource.

    A tag is a key-value pair that can be associated with a resource, enabling
    efficient filtering and grouping for better organization and management. Both
    tag keys and values have a maximum length of 255 characters. Tag keys and values
    cannot contain characters from U+0080 to U+00FF or above U+FFFF. Some tags are
    read-only and cannot be modified by the user. Tags are also integrated with cost
    reports, allowing cost data to be filtered based on tag keys or values.
    """

    type_name: Literal["vast"]
    """Vast file share type"""

    volume_type: Literal["vast_share_type"]
    """Deprecated. Use `type_name` instead."""


class CreateVastFileShareSerializerShareSettingsQuotaDefaultGroupQuota(TypedDict, total=False):
    """Quota for each group without an override."""

    hard_limit: Required[int]
    """Maximum capacity in bytes.

    Write operations fail when the usage reaches this limit. It must not be more
    than the file share size.
    """

    grace_period: Optional[str]
    """Time after the usage goes above `soft_limit`, in the `D HH:MM:SS` format.

    The maximum is 365 days. You must also specify `soft_limit`.
    """

    soft_limit: Optional[int]
    """Capacity in bytes that starts the grace period.

    Write operations fail when the grace period ends and the usage is still above
    this limit. It must not be more than `hard_limit`.
    """


class CreateVastFileShareSerializerShareSettingsQuotaDefaultUserQuota(TypedDict, total=False):
    """Quota for each user without an override."""

    hard_limit: Required[int]
    """Maximum capacity in bytes.

    Write operations fail when the usage reaches this limit. It must not be more
    than the file share size.
    """

    grace_period: Optional[str]
    """Time after the usage goes above `soft_limit`, in the `D HH:MM:SS` format.

    The maximum is 365 days. You must also specify `soft_limit`.
    """

    soft_limit: Optional[int]
    """Capacity in bytes that starts the grace period.

    Write operations fail when the grace period ends and the usage is still above
    this limit. It must not be more than `hard_limit`.
    """


class CreateVastFileShareSerializerShareSettingsQuota(TypedDict, total=False):
    """Default user and group quotas.

    Use the update request to add quotas for specified users and groups after they write to the file share.
    """

    default_group_quota: CreateVastFileShareSerializerShareSettingsQuotaDefaultGroupQuota
    """Quota for each group without an override."""

    default_user_quota: CreateVastFileShareSerializerShareSettingsQuotaDefaultUserQuota
    """Quota for each user without an override."""


class CreateVastFileShareSerializerShareSettings(TypedDict, total=False):
    """Configuration settings for the share"""

    allowed_characters: Literal["LCD", "NPL"]
    """Determines which characters are allowed in file names. Choose between:

    - Lowest Common Denominator (LCD), allows only characters allowed by all VAST
      Cluster-supported protocols
    - Native Protocol Limit (NPL), imposes no limitation beyond that of the client
      protocol.
    """

    path_length: Literal["LCD", "NPL"]
    """Affects the maximum limit of file path component name length. Choose between:

    - Lowest Common Denominator (LCD), imposes the lowest common denominator file
      length limit of all VAST Cluster-supported protocols. With this option, the
      limitation on the length of a single component of the path is 255 characters
    - Native Protocol Limit (NPL), imposes no limitation beyond that of the client
      protocol.
    """

    quota: CreateVastFileShareSerializerShareSettingsQuota
    """Default user and group quotas.

    Use the update request to add quotas for specified users and groups after they
    write to the file share.
    """

    root_squash: bool
    """Enables or disables root squash for NFS clients.

    - If `true`, root squash is enabled: the root user is mapped to nobody for all
      file and folder management operations on the export.
    - If `false`, root squash is disabled: the NFS client `root` user retains root
      privileges. Use this option if you trust the root user not to perform
      operations that will corrupt data.
    """

    trash_access: bool
    """Enables or disables access to the hidden `.vast_trash` folder of the share.

    - If `false`, the folder is not accessible.
    - If `true`, clients within the share's access range can move files and folders
      to `.vast_trash` for asynchronous deletion, which is much faster than deleting
      large directory trees in place.

    Requires `root_squash` to be disabled, because VAST ignores trash folder access
    for hosts that are under root squash.
    """


FileShareCreateParams: TypeAlias = Union[
    CreateStandardFileShareSerializer, CreateDdnFileShareSerializer, CreateVastFileShareSerializer
]
