# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .ports import (
    PortsResource,
    AsyncPortsResource,
    PortsResourceWithRawResponse,
    AsyncPortsResourceWithRawResponse,
    PortsResourceWithStreamingResponse,
    AsyncPortsResourceWithStreamingResponse,
)
from .tasks import (
    TasksResource,
    AsyncTasksResource,
    TasksResourceWithRawResponse,
    AsyncTasksResourceWithRawResponse,
    TasksResourceWithStreamingResponse,
    AsyncTasksResourceWithStreamingResponse,
)
from .k8s.k8s import (
    K8SResource,
    AsyncK8SResource,
    K8SResourceWithRawResponse,
    AsyncK8SResourceWithRawResponse,
    K8SResourceWithStreamingResponse,
    AsyncK8SResourceWithStreamingResponse,
)
from .regions import (
    RegionsResource,
    AsyncRegionsResource,
    RegionsResourceWithRawResponse,
    AsyncRegionsResourceWithRawResponse,
    RegionsResourceWithStreamingResponse,
    AsyncRegionsResourceWithStreamingResponse,
)
from .secrets import (
    SecretsResource,
    AsyncSecretsResource,
    SecretsResourceWithRawResponse,
    AsyncSecretsResourceWithRawResponse,
    SecretsResourceWithStreamingResponse,
    AsyncSecretsResourceWithStreamingResponse,
)
from .projects import (
    ProjectsResource,
    AsyncProjectsResource,
    ProjectsResourceWithRawResponse,
    AsyncProjectsResourceWithRawResponse,
    ProjectsResourceWithStreamingResponse,
    AsyncProjectsResourceWithStreamingResponse,
)
from .ssh_keys import (
    SSHKeysResource,
    AsyncSSHKeysResource,
    SSHKeysResourceWithRawResponse,
    AsyncSSHKeysResourceWithRawResponse,
    SSHKeysResourceWithStreamingResponse,
    AsyncSSHKeysResourceWithStreamingResponse,
)
from ..._compat import cached_property
from .ip_ranges import (
    IPRangesResource,
    AsyncIPRangesResource,
    IPRangesResourceWithRawResponse,
    AsyncIPRangesResourceWithRawResponse,
    IPRangesResourceWithStreamingResponse,
    AsyncIPRangesResourceWithStreamingResponse,
)
from .audit_logs import (
    AuditLogsResource,
    AsyncAuditLogsResource,
    AuditLogsResourceWithRawResponse,
    AsyncAuditLogsResourceWithRawResponse,
    AuditLogsResourceWithStreamingResponse,
    AsyncAuditLogsResourceWithStreamingResponse,
)
from ..._resource import SyncAPIResource, AsyncAPIResource
from .users.users import (
    UsersResource,
    AsyncUsersResource,
    UsersResourceWithRawResponse,
    AsyncUsersResourceWithRawResponse,
    UsersResourceWithStreamingResponse,
    AsyncUsersResourceWithStreamingResponse,
)
from .cost_reports import (
    CostReportsResource,
    AsyncCostReportsResource,
    CostReportsResourceWithRawResponse,
    AsyncCostReportsResourceWithRawResponse,
    CostReportsResourceWithStreamingResponse,
    AsyncCostReportsResourceWithStreamingResponse,
)
from .floating_ips import (
    FloatingIPsResource,
    AsyncFloatingIPsResource,
    FloatingIPsResourceWithRawResponse,
    AsyncFloatingIPsResourceWithRawResponse,
    FloatingIPsResourceWithStreamingResponse,
    AsyncFloatingIPsResourceWithStreamingResponse,
)
from .quotas.quotas import (
    QuotasResource,
    AsyncQuotasResource,
    QuotasResourceWithRawResponse,
    AsyncQuotasResourceWithRawResponse,
    QuotasResourceWithStreamingResponse,
    AsyncQuotasResourceWithStreamingResponse,
)
from .usage_reports import (
    UsageReportsResource,
    AsyncUsageReportsResource,
    UsageReportsResourceWithRawResponse,
    AsyncUsageReportsResourceWithRawResponse,
    UsageReportsResourceWithStreamingResponse,
    AsyncUsageReportsResourceWithStreamingResponse,
)
from .pricing.pricing import (
    PricingResource,
    AsyncPricingResource,
    PricingResourceWithRawResponse,
    AsyncPricingResourceWithRawResponse,
    PricingResourceWithStreamingResponse,
    AsyncPricingResourceWithStreamingResponse,
)
from .volumes.volumes import (
    VolumesResource,
    AsyncVolumesResource,
    VolumesResourceWithRawResponse,
    AsyncVolumesResourceWithRawResponse,
    VolumesResourceWithStreamingResponse,
    AsyncVolumesResourceWithStreamingResponse,
)
from .placement_groups import (
    PlacementGroupsResource,
    AsyncPlacementGroupsResource,
    PlacementGroupsResourceWithRawResponse,
    AsyncPlacementGroupsResourceWithRawResponse,
    PlacementGroupsResourceWithStreamingResponse,
    AsyncPlacementGroupsResourceWithStreamingResponse,
)
from .volume_snapshots import (
    VolumeSnapshotsResource,
    AsyncVolumeSnapshotsResource,
    VolumeSnapshotsResourceWithRawResponse,
    AsyncVolumeSnapshotsResourceWithRawResponse,
    VolumeSnapshotsResourceWithStreamingResponse,
    AsyncVolumeSnapshotsResourceWithStreamingResponse,
)
from .networks.networks import (
    NetworksResource,
    AsyncNetworksResource,
    NetworksResourceWithRawResponse,
    AsyncNetworksResourceWithRawResponse,
    NetworksResourceWithStreamingResponse,
    AsyncNetworksResourceWithStreamingResponse,
)
from .snapshot_schedules import (
    SnapshotSchedulesResource,
    AsyncSnapshotSchedulesResource,
    SnapshotSchedulesResourceWithRawResponse,
    AsyncSnapshotSchedulesResourceWithRawResponse,
    SnapshotSchedulesResourceWithStreamingResponse,
    AsyncSnapshotSchedulesResourceWithStreamingResponse,
)
from .baremetal.baremetal import (
    BaremetalResource,
    AsyncBaremetalResource,
    BaremetalResourceWithRawResponse,
    AsyncBaremetalResourceWithRawResponse,
    BaremetalResourceWithStreamingResponse,
    AsyncBaremetalResourceWithStreamingResponse,
)
from .databases.databases import (
    DatabasesResource,
    AsyncDatabasesResource,
    DatabasesResourceWithRawResponse,
    AsyncDatabasesResourceWithRawResponse,
    DatabasesResourceWithStreamingResponse,
    AsyncDatabasesResourceWithStreamingResponse,
)
from .inference.inference import (
    InferenceResource,
    AsyncInferenceResource,
    InferenceResourceWithRawResponse,
    AsyncInferenceResourceWithRawResponse,
    InferenceResourceWithStreamingResponse,
    AsyncInferenceResourceWithStreamingResponse,
)
from .instances.instances import (
    InstancesResource,
    AsyncInstancesResource,
    InstancesResourceWithRawResponse,
    AsyncInstancesResourceWithRawResponse,
    InstancesResourceWithStreamingResponse,
    AsyncInstancesResourceWithStreamingResponse,
)
from .billing_reservations import (
    BillingReservationsResource,
    AsyncBillingReservationsResource,
    BillingReservationsResourceWithRawResponse,
    AsyncBillingReservationsResourceWithRawResponse,
    BillingReservationsResourceWithStreamingResponse,
    AsyncBillingReservationsResourceWithStreamingResponse,
)
from .registries.registries import (
    RegistriesResource,
    AsyncRegistriesResource,
    RegistriesResourceWithRawResponse,
    AsyncRegistriesResourceWithRawResponse,
    RegistriesResourceWithStreamingResponse,
    AsyncRegistriesResourceWithStreamingResponse,
)
from .file_shares.file_shares import (
    FileSharesResource,
    AsyncFileSharesResource,
    FileSharesResourceWithRawResponse,
    AsyncFileSharesResourceWithRawResponse,
    FileSharesResourceWithStreamingResponse,
    AsyncFileSharesResourceWithStreamingResponse,
)
from .gpu_virtual.gpu_virtual import (
    GPUVirtualResource,
    AsyncGPUVirtualResource,
    GPUVirtualResourceWithRawResponse,
    AsyncGPUVirtualResourceWithRawResponse,
    GPUVirtualResourceWithStreamingResponse,
    AsyncGPUVirtualResourceWithStreamingResponse,
)
from .gpu_baremetal.gpu_baremetal import (
    GPUBaremetalResource,
    AsyncGPUBaremetalResource,
    GPUBaremetalResourceWithRawResponse,
    AsyncGPUBaremetalResourceWithRawResponse,
    GPUBaremetalResourceWithStreamingResponse,
    AsyncGPUBaremetalResourceWithStreamingResponse,
)
from .load_balancers.load_balancers import (
    LoadBalancersResource,
    AsyncLoadBalancersResource,
    LoadBalancersResourceWithRawResponse,
    AsyncLoadBalancersResourceWithRawResponse,
    LoadBalancersResourceWithStreamingResponse,
    AsyncLoadBalancersResourceWithStreamingResponse,
)
from .security_groups.security_groups import (
    SecurityGroupsResource,
    AsyncSecurityGroupsResource,
    SecurityGroupsResourceWithRawResponse,
    AsyncSecurityGroupsResourceWithRawResponse,
    SecurityGroupsResourceWithStreamingResponse,
    AsyncSecurityGroupsResourceWithStreamingResponse,
)
from .baremetal_regional.baremetal_regional import (
    BaremetalRegionalResource,
    AsyncBaremetalRegionalResource,
    BaremetalRegionalResourceWithRawResponse,
    AsyncBaremetalRegionalResourceWithRawResponse,
    BaremetalRegionalResourceWithStreamingResponse,
    AsyncBaremetalRegionalResourceWithStreamingResponse,
)
from .instances_regional.instances_regional import (
    InstancesRegionalResource,
    AsyncInstancesRegionalResource,
    InstancesRegionalResourceWithRawResponse,
    AsyncInstancesRegionalResourceWithRawResponse,
    InstancesRegionalResourceWithStreamingResponse,
    AsyncInstancesRegionalResourceWithStreamingResponse,
)
from .reserved_fixed_ips.reserved_fixed_ips import (
    ReservedFixedIPsResource,
    AsyncReservedFixedIPsResource,
    ReservedFixedIPsResourceWithRawResponse,
    AsyncReservedFixedIPsResourceWithRawResponse,
    ReservedFixedIPsResourceWithStreamingResponse,
    AsyncReservedFixedIPsResourceWithStreamingResponse,
)

__all__ = ["CloudResource", "AsyncCloudResource"]


class CloudResource(SyncAPIResource):
    @cached_property
    def projects(self) -> ProjectsResource:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return ProjectsResource(self._client)

    @cached_property
    def tasks(self) -> TasksResource:
        return TasksResource(self._client)

    @cached_property
    def regions(self) -> RegionsResource:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return RegionsResource(self._client)

    @cached_property
    def quotas(self) -> QuotasResource:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return QuotasResource(self._client)

    @cached_property
    def secrets(self) -> SecretsResource:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return SecretsResource(self._client)

    @cached_property
    def ssh_keys(self) -> SSHKeysResource:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return SSHKeysResource(self._client)

    @cached_property
    def ip_ranges(self) -> IPRangesResource:
        return IPRangesResource(self._client)

    @cached_property
    def load_balancers(self) -> LoadBalancersResource:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return LoadBalancersResource(self._client)

    @cached_property
    def reserved_fixed_ips(self) -> ReservedFixedIPsResource:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return ReservedFixedIPsResource(self._client)

    @cached_property
    def ports(self) -> PortsResource:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return PortsResource(self._client)

    @cached_property
    def networks(self) -> NetworksResource:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return NetworksResource(self._client)

    @cached_property
    def volumes(self) -> VolumesResource:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return VolumesResource(self._client)

    @cached_property
    def floating_ips(self) -> FloatingIPsResource:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return FloatingIPsResource(self._client)

    @cached_property
    def security_groups(self) -> SecurityGroupsResource:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return SecurityGroupsResource(self._client)

    @cached_property
    def users(self) -> UsersResource:
        return UsersResource(self._client)

    @cached_property
    def inference(self) -> InferenceResource:
        return InferenceResource(self._client)

    @cached_property
    def placement_groups(self) -> PlacementGroupsResource:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return PlacementGroupsResource(self._client)

    @cached_property
    def baremetal(self) -> BaremetalResource:
        return BaremetalResource(self._client)

    @cached_property
    def baremetal_regional(self) -> BaremetalRegionalResource:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return BaremetalRegionalResource(self._client)

    @cached_property
    def registries(self) -> RegistriesResource:
        return RegistriesResource(self._client)

    @cached_property
    def file_shares(self) -> FileSharesResource:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return FileSharesResource(self._client)

    @cached_property
    def billing_reservations(self) -> BillingReservationsResource:
        return BillingReservationsResource(self._client)

    @cached_property
    def gpu_baremetal(self) -> GPUBaremetalResource:
        return GPUBaremetalResource(self._client)

    @cached_property
    def gpu_virtual(self) -> GPUVirtualResource:
        return GPUVirtualResource(self._client)

    @cached_property
    def instances(self) -> InstancesResource:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return InstancesResource(self._client)

    @cached_property
    def instances_regional(self) -> InstancesRegionalResource:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return InstancesRegionalResource(self._client)

    @cached_property
    def k8s(self) -> K8SResource:
        return K8SResource(self._client)

    @cached_property
    def audit_logs(self) -> AuditLogsResource:
        return AuditLogsResource(self._client)

    @cached_property
    def cost_reports(self) -> CostReportsResource:
        return CostReportsResource(self._client)

    @cached_property
    def usage_reports(self) -> UsageReportsResource:
        return UsageReportsResource(self._client)

    @cached_property
    def pricing(self) -> PricingResource:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return PricingResource(self._client)

    @cached_property
    def databases(self) -> DatabasesResource:
        return DatabasesResource(self._client)

    @cached_property
    def snapshot_schedules(self) -> SnapshotSchedulesResource:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return SnapshotSchedulesResource(self._client)

    @cached_property
    def volume_snapshots(self) -> VolumeSnapshotsResource:
        return VolumeSnapshotsResource(self._client)

    @cached_property
    def with_raw_response(self) -> CloudResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return CloudResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CloudResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return CloudResourceWithStreamingResponse(self)


class AsyncCloudResource(AsyncAPIResource):
    @cached_property
    def projects(self) -> AsyncProjectsResource:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return AsyncProjectsResource(self._client)

    @cached_property
    def tasks(self) -> AsyncTasksResource:
        return AsyncTasksResource(self._client)

    @cached_property
    def regions(self) -> AsyncRegionsResource:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return AsyncRegionsResource(self._client)

    @cached_property
    def quotas(self) -> AsyncQuotasResource:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return AsyncQuotasResource(self._client)

    @cached_property
    def secrets(self) -> AsyncSecretsResource:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return AsyncSecretsResource(self._client)

    @cached_property
    def ssh_keys(self) -> AsyncSSHKeysResource:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return AsyncSSHKeysResource(self._client)

    @cached_property
    def ip_ranges(self) -> AsyncIPRangesResource:
        return AsyncIPRangesResource(self._client)

    @cached_property
    def load_balancers(self) -> AsyncLoadBalancersResource:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return AsyncLoadBalancersResource(self._client)

    @cached_property
    def reserved_fixed_ips(self) -> AsyncReservedFixedIPsResource:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return AsyncReservedFixedIPsResource(self._client)

    @cached_property
    def ports(self) -> AsyncPortsResource:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return AsyncPortsResource(self._client)

    @cached_property
    def networks(self) -> AsyncNetworksResource:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return AsyncNetworksResource(self._client)

    @cached_property
    def volumes(self) -> AsyncVolumesResource:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return AsyncVolumesResource(self._client)

    @cached_property
    def floating_ips(self) -> AsyncFloatingIPsResource:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return AsyncFloatingIPsResource(self._client)

    @cached_property
    def security_groups(self) -> AsyncSecurityGroupsResource:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return AsyncSecurityGroupsResource(self._client)

    @cached_property
    def users(self) -> AsyncUsersResource:
        return AsyncUsersResource(self._client)

    @cached_property
    def inference(self) -> AsyncInferenceResource:
        return AsyncInferenceResource(self._client)

    @cached_property
    def placement_groups(self) -> AsyncPlacementGroupsResource:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return AsyncPlacementGroupsResource(self._client)

    @cached_property
    def baremetal(self) -> AsyncBaremetalResource:
        return AsyncBaremetalResource(self._client)

    @cached_property
    def baremetal_regional(self) -> AsyncBaremetalRegionalResource:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return AsyncBaremetalRegionalResource(self._client)

    @cached_property
    def registries(self) -> AsyncRegistriesResource:
        return AsyncRegistriesResource(self._client)

    @cached_property
    def file_shares(self) -> AsyncFileSharesResource:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return AsyncFileSharesResource(self._client)

    @cached_property
    def billing_reservations(self) -> AsyncBillingReservationsResource:
        return AsyncBillingReservationsResource(self._client)

    @cached_property
    def gpu_baremetal(self) -> AsyncGPUBaremetalResource:
        return AsyncGPUBaremetalResource(self._client)

    @cached_property
    def gpu_virtual(self) -> AsyncGPUVirtualResource:
        return AsyncGPUVirtualResource(self._client)

    @cached_property
    def instances(self) -> AsyncInstancesResource:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return AsyncInstancesResource(self._client)

    @cached_property
    def instances_regional(self) -> AsyncInstancesRegionalResource:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return AsyncInstancesRegionalResource(self._client)

    @cached_property
    def k8s(self) -> AsyncK8SResource:
        return AsyncK8SResource(self._client)

    @cached_property
    def audit_logs(self) -> AsyncAuditLogsResource:
        return AsyncAuditLogsResource(self._client)

    @cached_property
    def cost_reports(self) -> AsyncCostReportsResource:
        return AsyncCostReportsResource(self._client)

    @cached_property
    def usage_reports(self) -> AsyncUsageReportsResource:
        return AsyncUsageReportsResource(self._client)

    @cached_property
    def pricing(self) -> AsyncPricingResource:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return AsyncPricingResource(self._client)

    @cached_property
    def databases(self) -> AsyncDatabasesResource:
        return AsyncDatabasesResource(self._client)

    @cached_property
    def snapshot_schedules(self) -> AsyncSnapshotSchedulesResource:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return AsyncSnapshotSchedulesResource(self._client)

    @cached_property
    def volume_snapshots(self) -> AsyncVolumeSnapshotsResource:
        return AsyncVolumeSnapshotsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncCloudResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCloudResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCloudResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return AsyncCloudResourceWithStreamingResponse(self)


class CloudResourceWithRawResponse:
    def __init__(self, cloud: CloudResource) -> None:
        self._cloud = cloud

    @cached_property
    def projects(self) -> ProjectsResourceWithRawResponse:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return ProjectsResourceWithRawResponse(self._cloud.projects)

    @cached_property
    def tasks(self) -> TasksResourceWithRawResponse:
        return TasksResourceWithRawResponse(self._cloud.tasks)

    @cached_property
    def regions(self) -> RegionsResourceWithRawResponse:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return RegionsResourceWithRawResponse(self._cloud.regions)

    @cached_property
    def quotas(self) -> QuotasResourceWithRawResponse:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return QuotasResourceWithRawResponse(self._cloud.quotas)

    @cached_property
    def secrets(self) -> SecretsResourceWithRawResponse:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return SecretsResourceWithRawResponse(self._cloud.secrets)

    @cached_property
    def ssh_keys(self) -> SSHKeysResourceWithRawResponse:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return SSHKeysResourceWithRawResponse(self._cloud.ssh_keys)

    @cached_property
    def ip_ranges(self) -> IPRangesResourceWithRawResponse:
        return IPRangesResourceWithRawResponse(self._cloud.ip_ranges)

    @cached_property
    def load_balancers(self) -> LoadBalancersResourceWithRawResponse:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return LoadBalancersResourceWithRawResponse(self._cloud.load_balancers)

    @cached_property
    def reserved_fixed_ips(self) -> ReservedFixedIPsResourceWithRawResponse:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return ReservedFixedIPsResourceWithRawResponse(self._cloud.reserved_fixed_ips)

    @cached_property
    def ports(self) -> PortsResourceWithRawResponse:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return PortsResourceWithRawResponse(self._cloud.ports)

    @cached_property
    def networks(self) -> NetworksResourceWithRawResponse:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return NetworksResourceWithRawResponse(self._cloud.networks)

    @cached_property
    def volumes(self) -> VolumesResourceWithRawResponse:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return VolumesResourceWithRawResponse(self._cloud.volumes)

    @cached_property
    def floating_ips(self) -> FloatingIPsResourceWithRawResponse:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return FloatingIPsResourceWithRawResponse(self._cloud.floating_ips)

    @cached_property
    def security_groups(self) -> SecurityGroupsResourceWithRawResponse:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return SecurityGroupsResourceWithRawResponse(self._cloud.security_groups)

    @cached_property
    def users(self) -> UsersResourceWithRawResponse:
        return UsersResourceWithRawResponse(self._cloud.users)

    @cached_property
    def inference(self) -> InferenceResourceWithRawResponse:
        return InferenceResourceWithRawResponse(self._cloud.inference)

    @cached_property
    def placement_groups(self) -> PlacementGroupsResourceWithRawResponse:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return PlacementGroupsResourceWithRawResponse(self._cloud.placement_groups)

    @cached_property
    def baremetal(self) -> BaremetalResourceWithRawResponse:
        return BaremetalResourceWithRawResponse(self._cloud.baremetal)

    @cached_property
    def baremetal_regional(self) -> BaremetalRegionalResourceWithRawResponse:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return BaremetalRegionalResourceWithRawResponse(self._cloud.baremetal_regional)

    @cached_property
    def registries(self) -> RegistriesResourceWithRawResponse:
        return RegistriesResourceWithRawResponse(self._cloud.registries)

    @cached_property
    def file_shares(self) -> FileSharesResourceWithRawResponse:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return FileSharesResourceWithRawResponse(self._cloud.file_shares)

    @cached_property
    def billing_reservations(self) -> BillingReservationsResourceWithRawResponse:
        return BillingReservationsResourceWithRawResponse(self._cloud.billing_reservations)

    @cached_property
    def gpu_baremetal(self) -> GPUBaremetalResourceWithRawResponse:
        return GPUBaremetalResourceWithRawResponse(self._cloud.gpu_baremetal)

    @cached_property
    def gpu_virtual(self) -> GPUVirtualResourceWithRawResponse:
        return GPUVirtualResourceWithRawResponse(self._cloud.gpu_virtual)

    @cached_property
    def instances(self) -> InstancesResourceWithRawResponse:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return InstancesResourceWithRawResponse(self._cloud.instances)

    @cached_property
    def instances_regional(self) -> InstancesRegionalResourceWithRawResponse:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return InstancesRegionalResourceWithRawResponse(self._cloud.instances_regional)

    @cached_property
    def k8s(self) -> K8SResourceWithRawResponse:
        return K8SResourceWithRawResponse(self._cloud.k8s)

    @cached_property
    def audit_logs(self) -> AuditLogsResourceWithRawResponse:
        return AuditLogsResourceWithRawResponse(self._cloud.audit_logs)

    @cached_property
    def cost_reports(self) -> CostReportsResourceWithRawResponse:
        return CostReportsResourceWithRawResponse(self._cloud.cost_reports)

    @cached_property
    def usage_reports(self) -> UsageReportsResourceWithRawResponse:
        return UsageReportsResourceWithRawResponse(self._cloud.usage_reports)

    @cached_property
    def pricing(self) -> PricingResourceWithRawResponse:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return PricingResourceWithRawResponse(self._cloud.pricing)

    @cached_property
    def databases(self) -> DatabasesResourceWithRawResponse:
        return DatabasesResourceWithRawResponse(self._cloud.databases)

    @cached_property
    def snapshot_schedules(self) -> SnapshotSchedulesResourceWithRawResponse:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return SnapshotSchedulesResourceWithRawResponse(self._cloud.snapshot_schedules)

    @cached_property
    def volume_snapshots(self) -> VolumeSnapshotsResourceWithRawResponse:
        return VolumeSnapshotsResourceWithRawResponse(self._cloud.volume_snapshots)


class AsyncCloudResourceWithRawResponse:
    def __init__(self, cloud: AsyncCloudResource) -> None:
        self._cloud = cloud

    @cached_property
    def projects(self) -> AsyncProjectsResourceWithRawResponse:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return AsyncProjectsResourceWithRawResponse(self._cloud.projects)

    @cached_property
    def tasks(self) -> AsyncTasksResourceWithRawResponse:
        return AsyncTasksResourceWithRawResponse(self._cloud.tasks)

    @cached_property
    def regions(self) -> AsyncRegionsResourceWithRawResponse:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return AsyncRegionsResourceWithRawResponse(self._cloud.regions)

    @cached_property
    def quotas(self) -> AsyncQuotasResourceWithRawResponse:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return AsyncQuotasResourceWithRawResponse(self._cloud.quotas)

    @cached_property
    def secrets(self) -> AsyncSecretsResourceWithRawResponse:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return AsyncSecretsResourceWithRawResponse(self._cloud.secrets)

    @cached_property
    def ssh_keys(self) -> AsyncSSHKeysResourceWithRawResponse:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return AsyncSSHKeysResourceWithRawResponse(self._cloud.ssh_keys)

    @cached_property
    def ip_ranges(self) -> AsyncIPRangesResourceWithRawResponse:
        return AsyncIPRangesResourceWithRawResponse(self._cloud.ip_ranges)

    @cached_property
    def load_balancers(self) -> AsyncLoadBalancersResourceWithRawResponse:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return AsyncLoadBalancersResourceWithRawResponse(self._cloud.load_balancers)

    @cached_property
    def reserved_fixed_ips(self) -> AsyncReservedFixedIPsResourceWithRawResponse:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return AsyncReservedFixedIPsResourceWithRawResponse(self._cloud.reserved_fixed_ips)

    @cached_property
    def ports(self) -> AsyncPortsResourceWithRawResponse:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return AsyncPortsResourceWithRawResponse(self._cloud.ports)

    @cached_property
    def networks(self) -> AsyncNetworksResourceWithRawResponse:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return AsyncNetworksResourceWithRawResponse(self._cloud.networks)

    @cached_property
    def volumes(self) -> AsyncVolumesResourceWithRawResponse:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return AsyncVolumesResourceWithRawResponse(self._cloud.volumes)

    @cached_property
    def floating_ips(self) -> AsyncFloatingIPsResourceWithRawResponse:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return AsyncFloatingIPsResourceWithRawResponse(self._cloud.floating_ips)

    @cached_property
    def security_groups(self) -> AsyncSecurityGroupsResourceWithRawResponse:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return AsyncSecurityGroupsResourceWithRawResponse(self._cloud.security_groups)

    @cached_property
    def users(self) -> AsyncUsersResourceWithRawResponse:
        return AsyncUsersResourceWithRawResponse(self._cloud.users)

    @cached_property
    def inference(self) -> AsyncInferenceResourceWithRawResponse:
        return AsyncInferenceResourceWithRawResponse(self._cloud.inference)

    @cached_property
    def placement_groups(self) -> AsyncPlacementGroupsResourceWithRawResponse:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return AsyncPlacementGroupsResourceWithRawResponse(self._cloud.placement_groups)

    @cached_property
    def baremetal(self) -> AsyncBaremetalResourceWithRawResponse:
        return AsyncBaremetalResourceWithRawResponse(self._cloud.baremetal)

    @cached_property
    def baremetal_regional(self) -> AsyncBaremetalRegionalResourceWithRawResponse:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return AsyncBaremetalRegionalResourceWithRawResponse(self._cloud.baremetal_regional)

    @cached_property
    def registries(self) -> AsyncRegistriesResourceWithRawResponse:
        return AsyncRegistriesResourceWithRawResponse(self._cloud.registries)

    @cached_property
    def file_shares(self) -> AsyncFileSharesResourceWithRawResponse:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return AsyncFileSharesResourceWithRawResponse(self._cloud.file_shares)

    @cached_property
    def billing_reservations(self) -> AsyncBillingReservationsResourceWithRawResponse:
        return AsyncBillingReservationsResourceWithRawResponse(self._cloud.billing_reservations)

    @cached_property
    def gpu_baremetal(self) -> AsyncGPUBaremetalResourceWithRawResponse:
        return AsyncGPUBaremetalResourceWithRawResponse(self._cloud.gpu_baremetal)

    @cached_property
    def gpu_virtual(self) -> AsyncGPUVirtualResourceWithRawResponse:
        return AsyncGPUVirtualResourceWithRawResponse(self._cloud.gpu_virtual)

    @cached_property
    def instances(self) -> AsyncInstancesResourceWithRawResponse:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return AsyncInstancesResourceWithRawResponse(self._cloud.instances)

    @cached_property
    def instances_regional(self) -> AsyncInstancesRegionalResourceWithRawResponse:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return AsyncInstancesRegionalResourceWithRawResponse(self._cloud.instances_regional)

    @cached_property
    def k8s(self) -> AsyncK8SResourceWithRawResponse:
        return AsyncK8SResourceWithRawResponse(self._cloud.k8s)

    @cached_property
    def audit_logs(self) -> AsyncAuditLogsResourceWithRawResponse:
        return AsyncAuditLogsResourceWithRawResponse(self._cloud.audit_logs)

    @cached_property
    def cost_reports(self) -> AsyncCostReportsResourceWithRawResponse:
        return AsyncCostReportsResourceWithRawResponse(self._cloud.cost_reports)

    @cached_property
    def usage_reports(self) -> AsyncUsageReportsResourceWithRawResponse:
        return AsyncUsageReportsResourceWithRawResponse(self._cloud.usage_reports)

    @cached_property
    def pricing(self) -> AsyncPricingResourceWithRawResponse:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return AsyncPricingResourceWithRawResponse(self._cloud.pricing)

    @cached_property
    def databases(self) -> AsyncDatabasesResourceWithRawResponse:
        return AsyncDatabasesResourceWithRawResponse(self._cloud.databases)

    @cached_property
    def snapshot_schedules(self) -> AsyncSnapshotSchedulesResourceWithRawResponse:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return AsyncSnapshotSchedulesResourceWithRawResponse(self._cloud.snapshot_schedules)

    @cached_property
    def volume_snapshots(self) -> AsyncVolumeSnapshotsResourceWithRawResponse:
        return AsyncVolumeSnapshotsResourceWithRawResponse(self._cloud.volume_snapshots)


class CloudResourceWithStreamingResponse:
    def __init__(self, cloud: CloudResource) -> None:
        self._cloud = cloud

    @cached_property
    def projects(self) -> ProjectsResourceWithStreamingResponse:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return ProjectsResourceWithStreamingResponse(self._cloud.projects)

    @cached_property
    def tasks(self) -> TasksResourceWithStreamingResponse:
        return TasksResourceWithStreamingResponse(self._cloud.tasks)

    @cached_property
    def regions(self) -> RegionsResourceWithStreamingResponse:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return RegionsResourceWithStreamingResponse(self._cloud.regions)

    @cached_property
    def quotas(self) -> QuotasResourceWithStreamingResponse:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return QuotasResourceWithStreamingResponse(self._cloud.quotas)

    @cached_property
    def secrets(self) -> SecretsResourceWithStreamingResponse:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return SecretsResourceWithStreamingResponse(self._cloud.secrets)

    @cached_property
    def ssh_keys(self) -> SSHKeysResourceWithStreamingResponse:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return SSHKeysResourceWithStreamingResponse(self._cloud.ssh_keys)

    @cached_property
    def ip_ranges(self) -> IPRangesResourceWithStreamingResponse:
        return IPRangesResourceWithStreamingResponse(self._cloud.ip_ranges)

    @cached_property
    def load_balancers(self) -> LoadBalancersResourceWithStreamingResponse:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return LoadBalancersResourceWithStreamingResponse(self._cloud.load_balancers)

    @cached_property
    def reserved_fixed_ips(self) -> ReservedFixedIPsResourceWithStreamingResponse:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return ReservedFixedIPsResourceWithStreamingResponse(self._cloud.reserved_fixed_ips)

    @cached_property
    def ports(self) -> PortsResourceWithStreamingResponse:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return PortsResourceWithStreamingResponse(self._cloud.ports)

    @cached_property
    def networks(self) -> NetworksResourceWithStreamingResponse:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return NetworksResourceWithStreamingResponse(self._cloud.networks)

    @cached_property
    def volumes(self) -> VolumesResourceWithStreamingResponse:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return VolumesResourceWithStreamingResponse(self._cloud.volumes)

    @cached_property
    def floating_ips(self) -> FloatingIPsResourceWithStreamingResponse:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return FloatingIPsResourceWithStreamingResponse(self._cloud.floating_ips)

    @cached_property
    def security_groups(self) -> SecurityGroupsResourceWithStreamingResponse:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return SecurityGroupsResourceWithStreamingResponse(self._cloud.security_groups)

    @cached_property
    def users(self) -> UsersResourceWithStreamingResponse:
        return UsersResourceWithStreamingResponse(self._cloud.users)

    @cached_property
    def inference(self) -> InferenceResourceWithStreamingResponse:
        return InferenceResourceWithStreamingResponse(self._cloud.inference)

    @cached_property
    def placement_groups(self) -> PlacementGroupsResourceWithStreamingResponse:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return PlacementGroupsResourceWithStreamingResponse(self._cloud.placement_groups)

    @cached_property
    def baremetal(self) -> BaremetalResourceWithStreamingResponse:
        return BaremetalResourceWithStreamingResponse(self._cloud.baremetal)

    @cached_property
    def baremetal_regional(self) -> BaremetalRegionalResourceWithStreamingResponse:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return BaremetalRegionalResourceWithStreamingResponse(self._cloud.baremetal_regional)

    @cached_property
    def registries(self) -> RegistriesResourceWithStreamingResponse:
        return RegistriesResourceWithStreamingResponse(self._cloud.registries)

    @cached_property
    def file_shares(self) -> FileSharesResourceWithStreamingResponse:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return FileSharesResourceWithStreamingResponse(self._cloud.file_shares)

    @cached_property
    def billing_reservations(self) -> BillingReservationsResourceWithStreamingResponse:
        return BillingReservationsResourceWithStreamingResponse(self._cloud.billing_reservations)

    @cached_property
    def gpu_baremetal(self) -> GPUBaremetalResourceWithStreamingResponse:
        return GPUBaremetalResourceWithStreamingResponse(self._cloud.gpu_baremetal)

    @cached_property
    def gpu_virtual(self) -> GPUVirtualResourceWithStreamingResponse:
        return GPUVirtualResourceWithStreamingResponse(self._cloud.gpu_virtual)

    @cached_property
    def instances(self) -> InstancesResourceWithStreamingResponse:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return InstancesResourceWithStreamingResponse(self._cloud.instances)

    @cached_property
    def instances_regional(self) -> InstancesRegionalResourceWithStreamingResponse:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return InstancesRegionalResourceWithStreamingResponse(self._cloud.instances_regional)

    @cached_property
    def k8s(self) -> K8SResourceWithStreamingResponse:
        return K8SResourceWithStreamingResponse(self._cloud.k8s)

    @cached_property
    def audit_logs(self) -> AuditLogsResourceWithStreamingResponse:
        return AuditLogsResourceWithStreamingResponse(self._cloud.audit_logs)

    @cached_property
    def cost_reports(self) -> CostReportsResourceWithStreamingResponse:
        return CostReportsResourceWithStreamingResponse(self._cloud.cost_reports)

    @cached_property
    def usage_reports(self) -> UsageReportsResourceWithStreamingResponse:
        return UsageReportsResourceWithStreamingResponse(self._cloud.usage_reports)

    @cached_property
    def pricing(self) -> PricingResourceWithStreamingResponse:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return PricingResourceWithStreamingResponse(self._cloud.pricing)

    @cached_property
    def databases(self) -> DatabasesResourceWithStreamingResponse:
        return DatabasesResourceWithStreamingResponse(self._cloud.databases)

    @cached_property
    def snapshot_schedules(self) -> SnapshotSchedulesResourceWithStreamingResponse:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return SnapshotSchedulesResourceWithStreamingResponse(self._cloud.snapshot_schedules)

    @cached_property
    def volume_snapshots(self) -> VolumeSnapshotsResourceWithStreamingResponse:
        return VolumeSnapshotsResourceWithStreamingResponse(self._cloud.volume_snapshots)


class AsyncCloudResourceWithStreamingResponse:
    def __init__(self, cloud: AsyncCloudResource) -> None:
        self._cloud = cloud

    @cached_property
    def projects(self) -> AsyncProjectsResourceWithStreamingResponse:
        """
        Projects are organizational units that group cloud resources for access control and billing.
        """
        return AsyncProjectsResourceWithStreamingResponse(self._cloud.projects)

    @cached_property
    def tasks(self) -> AsyncTasksResourceWithStreamingResponse:
        return AsyncTasksResourceWithStreamingResponse(self._cloud.tasks)

    @cached_property
    def regions(self) -> AsyncRegionsResourceWithStreamingResponse:
        """
        Regions represent available Gcore cloud data centers with information about supported services and volume types.
        """
        return AsyncRegionsResourceWithStreamingResponse(self._cloud.regions)

    @cached_property
    def quotas(self) -> AsyncQuotasResourceWithStreamingResponse:
        """
        Quotas define the maximum amount of cloud resources (compute, storage, networking, GPU, and more) available to a client, both globally and per region.
        """
        return AsyncQuotasResourceWithStreamingResponse(self._cloud.quotas)

    @cached_property
    def secrets(self) -> AsyncSecretsResourceWithStreamingResponse:
        """
        Secrets store sensitive data such as TLS certificates and private keys in encrypted form within a cloud region.
        """
        return AsyncSecretsResourceWithStreamingResponse(self._cloud.secrets)

    @cached_property
    def ssh_keys(self) -> AsyncSSHKeysResourceWithStreamingResponse:
        """
        SSH key pairs provide secure authentication to cloud instances, supporting both generated and imported public keys.
        """
        return AsyncSSHKeysResourceWithStreamingResponse(self._cloud.ssh_keys)

    @cached_property
    def ip_ranges(self) -> AsyncIPRangesResourceWithStreamingResponse:
        return AsyncIPRangesResourceWithStreamingResponse(self._cloud.ip_ranges)

    @cached_property
    def load_balancers(self) -> AsyncLoadBalancersResourceWithStreamingResponse:
        """
        Load balancers distribute incoming traffic across multiple instances with support for listeners, pools, and health monitoring.
        """
        return AsyncLoadBalancersResourceWithStreamingResponse(self._cloud.load_balancers)

    @cached_property
    def reserved_fixed_ips(self) -> AsyncReservedFixedIPsResourceWithStreamingResponse:
        """
        Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
        """
        return AsyncReservedFixedIPsResourceWithStreamingResponse(self._cloud.reserved_fixed_ips)

    @cached_property
    def ports(self) -> AsyncPortsResourceWithStreamingResponse:
        """
        Ports reserve IP addresses on a network and act as network interfaces of compute resources, with their own security groups and allowed address pairs.
        """
        return AsyncPortsResourceWithStreamingResponse(self._cloud.ports)

    @cached_property
    def networks(self) -> AsyncNetworksResourceWithStreamingResponse:
        """
        Networks provide software-defined networking infrastructure for connecting instances and other cloud resources within a region.
        """
        return AsyncNetworksResourceWithStreamingResponse(self._cloud.networks)

    @cached_property
    def volumes(self) -> AsyncVolumesResourceWithStreamingResponse:
        """
        Volumes are block storage devices that can be attached to instances as boot or data disks, with support for resizing and type changes.
        """
        return AsyncVolumesResourceWithStreamingResponse(self._cloud.volumes)

    @cached_property
    def floating_ips(self) -> AsyncFloatingIPsResourceWithStreamingResponse:
        """A floating IP is a static IP address that points to one of your Instances.

        It allows you to redirect network traffic to any of your Instances in the same datacenter.
        """
        return AsyncFloatingIPsResourceWithStreamingResponse(self._cloud.floating_ips)

    @cached_property
    def security_groups(self) -> AsyncSecurityGroupsResourceWithStreamingResponse:
        """
        Security groups act as virtual firewalls controlling inbound and outbound traffic for instances and other resources.
        """
        return AsyncSecurityGroupsResourceWithStreamingResponse(self._cloud.security_groups)

    @cached_property
    def users(self) -> AsyncUsersResourceWithStreamingResponse:
        return AsyncUsersResourceWithStreamingResponse(self._cloud.users)

    @cached_property
    def inference(self) -> AsyncInferenceResourceWithStreamingResponse:
        return AsyncInferenceResourceWithStreamingResponse(self._cloud.inference)

    @cached_property
    def placement_groups(self) -> AsyncPlacementGroupsResourceWithStreamingResponse:
        """
        Placement groups set an affinity or anti-affinity policy for virtual machines, in any region of the project.
        """
        return AsyncPlacementGroupsResourceWithStreamingResponse(self._cloud.placement_groups)

    @cached_property
    def baremetal(self) -> AsyncBaremetalResourceWithStreamingResponse:
        return AsyncBaremetalResourceWithStreamingResponse(self._cloud.baremetal)

    @cached_property
    def baremetal_regional(self) -> AsyncBaremetalRegionalResourceWithStreamingResponse:
        """Region-pathed bare metal servers and flavors.

        This client is temporary, and a future release will remove it. Use `cloud.baremetal` in new code.
        """
        return AsyncBaremetalRegionalResourceWithStreamingResponse(self._cloud.baremetal_regional)

    @cached_property
    def registries(self) -> AsyncRegistriesResourceWithStreamingResponse:
        return AsyncRegistriesResourceWithStreamingResponse(self._cloud.registries)

    @cached_property
    def file_shares(self) -> AsyncFileSharesResourceWithStreamingResponse:
        """
        File shares provide NFS-based shared storage that can be mounted by virtual machines and Kubernetes clusters for persistent data.
        """
        return AsyncFileSharesResourceWithStreamingResponse(self._cloud.file_shares)

    @cached_property
    def billing_reservations(self) -> AsyncBillingReservationsResourceWithStreamingResponse:
        return AsyncBillingReservationsResourceWithStreamingResponse(self._cloud.billing_reservations)

    @cached_property
    def gpu_baremetal(self) -> AsyncGPUBaremetalResourceWithStreamingResponse:
        return AsyncGPUBaremetalResourceWithStreamingResponse(self._cloud.gpu_baremetal)

    @cached_property
    def gpu_virtual(self) -> AsyncGPUVirtualResourceWithStreamingResponse:
        return AsyncGPUVirtualResourceWithStreamingResponse(self._cloud.gpu_virtual)

    @cached_property
    def instances(self) -> AsyncInstancesResourceWithStreamingResponse:
        """
        Instances are cloud virtual machines that boot from a volume and connect to networks through ports, in any region of the project.
        """
        return AsyncInstancesResourceWithStreamingResponse(self._cloud.instances)

    @cached_property
    def instances_regional(self) -> AsyncInstancesRegionalResourceWithStreamingResponse:
        """
        Instances are cloud virtual machines with configurable CPU, memory, storage, and networking, supporting various operating systems and workloads.
        """
        return AsyncInstancesRegionalResourceWithStreamingResponse(self._cloud.instances_regional)

    @cached_property
    def k8s(self) -> AsyncK8SResourceWithStreamingResponse:
        return AsyncK8SResourceWithStreamingResponse(self._cloud.k8s)

    @cached_property
    def audit_logs(self) -> AsyncAuditLogsResourceWithStreamingResponse:
        return AsyncAuditLogsResourceWithStreamingResponse(self._cloud.audit_logs)

    @cached_property
    def cost_reports(self) -> AsyncCostReportsResourceWithStreamingResponse:
        return AsyncCostReportsResourceWithStreamingResponse(self._cloud.cost_reports)

    @cached_property
    def usage_reports(self) -> AsyncUsageReportsResourceWithStreamingResponse:
        return AsyncUsageReportsResourceWithStreamingResponse(self._cloud.usage_reports)

    @cached_property
    def pricing(self) -> AsyncPricingResourceWithStreamingResponse:
        """
        Pricing gives the prices of instances, bare metal servers, ports and routers in all regions of the project: flavor prices, the price of a configuration before you create it, and the price of an existing server.
        """
        return AsyncPricingResourceWithStreamingResponse(self._cloud.pricing)

    @cached_property
    def databases(self) -> AsyncDatabasesResourceWithStreamingResponse:
        return AsyncDatabasesResourceWithStreamingResponse(self._cloud.databases)

    @cached_property
    def snapshot_schedules(self) -> AsyncSnapshotSchedulesResourceWithStreamingResponse:
        """
        Snapshot schedule policies describe when volume snapshots are taken and which volumes they cover. Volume membership is owned by the policy: attach and detach are policy-side operations, so a volume can join or leave a policy without being recreated.
        """
        return AsyncSnapshotSchedulesResourceWithStreamingResponse(self._cloud.snapshot_schedules)

    @cached_property
    def volume_snapshots(self) -> AsyncVolumeSnapshotsResourceWithStreamingResponse:
        return AsyncVolumeSnapshotsResourceWithStreamingResponse(self._cloud.volume_snapshots)
