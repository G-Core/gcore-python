# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, overload

import httpx

from .vip.vip import (
    VipResource,
    AsyncVipResource,
    VipResourceWithRawResponse,
    AsyncVipResourceWithRawResponse,
    VipResourceWithStreamingResponse,
    AsyncVipResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ...._utils import path_template, required_args, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncOffsetPage, AsyncOffsetPage
from ....types.cloud import (
    InterfaceIPFamily,
    reserved_fixed_ip_list_params,
    reserved_fixed_ip_create_params,
    reserved_fixed_ip_update_params,
)
from ...._base_client import AsyncPaginator, make_request_options
from .reserved_fixed_ips_custom import ReservedFixedIPsResourceCustomMixin, AsyncReservedFixedIPsResourceCustomMixin
from ....types.cloud.task_id_list import TaskIDList
from ....types.cloud.reserved_fixed_ip import ReservedFixedIP
from ....types.cloud.interface_ip_family import InterfaceIPFamily

__all__ = ["ReservedFixedIPsResource", "AsyncReservedFixedIPsResource"]


class ReservedFixedIPsResource(ReservedFixedIPsResourceCustomMixin, SyncAPIResource):
    """
    Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
    """

    @cached_property
    def vip(self) -> VipResource:
        return VipResource(self._client)

    @cached_property
    def with_raw_response(self) -> ReservedFixedIPsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return ReservedFixedIPsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ReservedFixedIPsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return ReservedFixedIPsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        type: Literal["external"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          ip_family: Which subnets should be selected: IPv4, IPv6 or use dual stack.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        subnet_id: str,
        type: Literal["subnet"],
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          subnet_id: Reserved fixed IP will be allocated in this subnet

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        network_id: str,
        type: Literal["any_subnet"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          network_id: Reserved fixed IP will be allocated in a subnet of this network

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          ip_family: Which subnets should be selected: IPv4, IPv6 or use dual stack.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        ip_address: str,
        network_id: str,
        type: Literal["ip_address"],
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          ip_address: Reserved fixed IP will be allocated the given IP address

          network_id: Reserved fixed IP will be allocated in a subnet of this network

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        port_id: str,
        type: Literal["port"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID to make a reserved fixed IP (for example, `vip_port_id` of the Load
              Balancer entity).

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["type"],
        ["subnet_id", "type"],
        ["network_id", "type"],
        ["ip_address", "network_id", "type"],
        ["port_id", "type"],
    )
    def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        type: Literal["external"] | Literal["subnet"] | Literal["any_subnet"] | Literal["ip_address"] | Literal["port"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        subnet_id: str | Omit = omit,
        network_id: str | Omit = omit,
        ip_address: str | Omit = omit,
        port_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        return self._post(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}", project_id=project_id, region_id=region_id
            ),
            body=maybe_transform(
                {
                    "type": type,
                    "ip_family": ip_family,
                    "is_vip": is_vip,
                    "subnet_id": subnet_id,
                    "network_id": network_id,
                    "ip_address": ip_address,
                    "port_id": port_id,
                },
                reserved_fixed_ip_create_params.ReservedFixedIPCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TaskIDList,
        )

    def update(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        is_vip: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReservedFixedIP:
        """
        Use
        [PATCH /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.patch)
        instead. A VIP is a port that holds the shared address. Each port that can take
        the address lists it in `allowed_address_pairs`, in the network of the VIP. A
        port needs no VIP flag. To share its address, update the ports that take it.
        This route continues to work. Later, we will deprecate it and then remove it. We
        will tell you in advance.

        Update the VIP status of a reserved fixed IP.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          is_vip: If reserved fixed IP should be a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return self._patch(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            body=maybe_transform({"is_vip": is_vip}, reserved_fixed_ip_update_params.ReservedFixedIPUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReservedFixedIP,
        )

    def list(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        available_only: bool | Omit = omit,
        device_id: str | Omit = omit,
        external_only: bool | Omit = omit,
        internal_only: bool | Omit = omit,
        ip_address: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        order_by: Literal[
            "created_at.asc",
            "created_at.desc",
            "fixed_ip_address.asc",
            "fixed_ip_address.desc",
            "name.asc",
            "name.desc",
            "status.asc",
            "status.desc",
            "updated_at.asc",
            "updated_at.desc",
        ]
        | Omit = omit,
        vip_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncOffsetPage[ReservedFixedIP]:
        """
        Use [GET /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.get)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. Send `attached=false` to get only
        the ports that no server uses. This route continues to work. Later, we will
        deprecate it and then remove it. We will tell you in advance.

        List all reserved fixed IPs in the specified project and region.

        Args:
          project_id: Project ID

          region_id: Region ID

          available_only: Set True if response should only list IP addresses that are not attached to any
              instance

          device_id: Filter IPs by device ID it is attached to

          external_only: Set to true if the response should only list public IP addresses

          internal_only: Set to true if the response should only list private IP addresses

          ip_address: Optional. An IPv4 address to filter results by. Regular expression allowed

          limit: Optional. Limit the number of returned items

          offset: Optional. Offset value is used to exclude the first set of records from the
              result

          order_by: Optional. Ordering reserved fixed IP list result by name, status, `updated_at`,
              `fixed_ip_address` or `created_at` fields of the reserved fixed IP and
              directions (status.asc).

          vip_only: Set to true if the response should only list VIPs

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        return self._get_api_list(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}", project_id=project_id, region_id=region_id
            ),
            page=SyncOffsetPage[ReservedFixedIP],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "available_only": available_only,
                        "device_id": device_id,
                        "external_only": external_only,
                        "internal_only": internal_only,
                        "ip_address": ip_address,
                        "limit": limit,
                        "offset": offset,
                        "order_by": order_by,
                        "vip_only": vip_only,
                    },
                    reserved_fixed_ip_list_params.ReservedFixedIPListParams,
                ),
            ),
            model=ReservedFixedIP,
        )

    def delete(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use
        [DELETE /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.delete)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. This route continues to work.
        Later, we will deprecate it and then remove it. We will tell you in advance.

        Delete a specific reserved fixed IP and all its associated resources.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return self._delete(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TaskIDList,
        )

    def get(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReservedFixedIP:
        """
        Use
        [GET /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.get)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. This route continues to work.
        Later, we will deprecate it and then remove it. We will tell you in advance.

        Get detailed information about a specific reserved fixed IP.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return self._get(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReservedFixedIP,
        )


class AsyncReservedFixedIPsResource(AsyncReservedFixedIPsResourceCustomMixin, AsyncAPIResource):
    """
    Reserved fixed IPs are static IP addresses that persist independently of instances and can be used as virtual IPs (VIPs) for high availability.
    """

    @cached_property
    def vip(self) -> AsyncVipResource:
        return AsyncVipResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncReservedFixedIPsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return AsyncReservedFixedIPsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncReservedFixedIPsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return AsyncReservedFixedIPsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        type: Literal["external"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          ip_family: Which subnets should be selected: IPv4, IPv6 or use dual stack.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        subnet_id: str,
        type: Literal["subnet"],
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          subnet_id: Reserved fixed IP will be allocated in this subnet

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        network_id: str,
        type: Literal["any_subnet"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          network_id: Reserved fixed IP will be allocated in a subnet of this network

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          ip_family: Which subnets should be selected: IPv4, IPv6 or use dual stack.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        ip_address: str,
        network_id: str,
        type: Literal["ip_address"],
        is_vip: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          ip_address: Reserved fixed IP will be allocated the given IP address

          network_id: Reserved fixed IP will be allocated in a subnet of this network

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          is_vip: If reserved fixed IP is a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        port_id: str,
        type: Literal["port"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use [POST /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.post)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. A port keeps its IP addresses for
        its whole life. This route continues to work. Later, we will deprecate it and
        then remove it. We will tell you in advance.

        Create a new reserved fixed IP with the specified configuration.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID to make a reserved fixed IP (for example, `vip_port_id` of the Load
              Balancer entity).

          type: Type of the reserved fixed IP. `external`: the platform selects an address in a
              public network. `subnet`: an address in the subnet `subnet_id`. `any_subnet`: an
              address in a subnet of the network `network_id`. `ip_address`: the address
              `ip_address` in the network `network_id`. `port`: the address of the port
              `port_id`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["type"],
        ["subnet_id", "type"],
        ["network_id", "type"],
        ["ip_address", "network_id", "type"],
        ["port_id", "type"],
    )
    async def create(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        type: Literal["external"] | Literal["subnet"] | Literal["any_subnet"] | Literal["ip_address"] | Literal["port"],
        ip_family: Optional[InterfaceIPFamily] | Omit = omit,
        is_vip: bool | Omit = omit,
        subnet_id: str | Omit = omit,
        network_id: str | Omit = omit,
        ip_address: str | Omit = omit,
        port_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        return await self._post(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}", project_id=project_id, region_id=region_id
            ),
            body=await async_maybe_transform(
                {
                    "type": type,
                    "ip_family": ip_family,
                    "is_vip": is_vip,
                    "subnet_id": subnet_id,
                    "network_id": network_id,
                    "ip_address": ip_address,
                    "port_id": port_id,
                },
                reserved_fixed_ip_create_params.ReservedFixedIPCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TaskIDList,
        )

    async def update(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        is_vip: bool,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReservedFixedIP:
        """
        Use
        [PATCH /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.patch)
        instead. A VIP is a port that holds the shared address. Each port that can take
        the address lists it in `allowed_address_pairs`, in the network of the VIP. A
        port needs no VIP flag. To share its address, update the ports that take it.
        This route continues to work. Later, we will deprecate it and then remove it. We
        will tell you in advance.

        Update the VIP status of a reserved fixed IP.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          is_vip: If reserved fixed IP should be a VIP

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return await self._patch(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            body=await async_maybe_transform(
                {"is_vip": is_vip}, reserved_fixed_ip_update_params.ReservedFixedIPUpdateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReservedFixedIP,
        )

    def list(
        self,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        available_only: bool | Omit = omit,
        device_id: str | Omit = omit,
        external_only: bool | Omit = omit,
        internal_only: bool | Omit = omit,
        ip_address: str | Omit = omit,
        limit: int | Omit = omit,
        offset: int | Omit = omit,
        order_by: Literal[
            "created_at.asc",
            "created_at.desc",
            "fixed_ip_address.asc",
            "fixed_ip_address.desc",
            "name.asc",
            "name.desc",
            "status.asc",
            "status.desc",
            "updated_at.asc",
            "updated_at.desc",
        ]
        | Omit = omit,
        vip_only: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ReservedFixedIP, AsyncOffsetPage[ReservedFixedIP]]:
        """
        Use [GET /v1/projects/{`project_id`}/ports](#operation/GlobalPortListView.get)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. Send `attached=false` to get only
        the ports that no server uses. This route continues to work. Later, we will
        deprecate it and then remove it. We will tell you in advance.

        List all reserved fixed IPs in the specified project and region.

        Args:
          project_id: Project ID

          region_id: Region ID

          available_only: Set True if response should only list IP addresses that are not attached to any
              instance

          device_id: Filter IPs by device ID it is attached to

          external_only: Set to true if the response should only list public IP addresses

          internal_only: Set to true if the response should only list private IP addresses

          ip_address: Optional. An IPv4 address to filter results by. Regular expression allowed

          limit: Optional. Limit the number of returned items

          offset: Optional. Offset value is used to exclude the first set of records from the
              result

          order_by: Optional. Ordering reserved fixed IP list result by name, status, `updated_at`,
              `fixed_ip_address` or `created_at` fields of the reserved fixed IP and
              directions (status.asc).

          vip_only: Set to true if the response should only list VIPs

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        return self._get_api_list(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}", project_id=project_id, region_id=region_id
            ),
            page=AsyncOffsetPage[ReservedFixedIP],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "available_only": available_only,
                        "device_id": device_id,
                        "external_only": external_only,
                        "internal_only": internal_only,
                        "ip_address": ip_address,
                        "limit": limit,
                        "offset": offset,
                        "order_by": order_by,
                        "vip_only": vip_only,
                    },
                    reserved_fixed_ip_list_params.ReservedFixedIPListParams,
                ),
            ),
            model=ReservedFixedIP,
        )

    async def delete(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TaskIDList:
        """
        Use
        [DELETE /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.delete)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. This route continues to work.
        Later, we will deprecate it and then remove it. We will tell you in advance.

        Delete a specific reserved fixed IP and all its associated resources.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return await self._delete(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TaskIDList,
        )

    async def get(
        self,
        port_id: str,
        *,
        project_id: int | None = None,
        region_id: int | None = None,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ReservedFixedIP:
        """
        Use
        [GET /v1/projects/{`project_id`}/ports/{`port_id`}](#operation/GlobalPortDetailView.get)
        instead. A reserved fixed IP is a port. These routes are a legacy view of ports,
        and the ports routes manage the same resource. This route continues to work.
        Later, we will deprecate it and then remove it. We will tell you in advance.

        Get detailed information about a specific reserved fixed IP.

        Args:
          project_id: Project ID

          region_id: Region ID

          port_id: Port ID

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if project_id is None:
            project_id = self._client._get_cloud_project_id_path_param()
        if region_id is None:
            region_id = self._client._get_cloud_region_id_path_param()
        if not port_id:
            raise ValueError(f"Expected a non-empty value for `port_id` but received {port_id!r}")
        return await self._get(
            path_template(
                "/cloud/v1/reserved_fixed_ips/{project_id}/{region_id}/{port_id}",
                project_id=project_id,
                region_id=region_id,
                port_id=port_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ReservedFixedIP,
        )


class ReservedFixedIPsResourceWithRawResponse:
    def __init__(self, reserved_fixed_ips: ReservedFixedIPsResource) -> None:
        self._reserved_fixed_ips = reserved_fixed_ips

        self.create = to_raw_response_wrapper(
            reserved_fixed_ips.create,
        )
        self.update = to_raw_response_wrapper(
            reserved_fixed_ips.update,
        )
        self.list = to_raw_response_wrapper(
            reserved_fixed_ips.list,
        )
        self.delete = to_raw_response_wrapper(
            reserved_fixed_ips.delete,
        )
        self.get = to_raw_response_wrapper(
            reserved_fixed_ips.get,
        )
        self.create_and_poll = to_raw_response_wrapper(
            reserved_fixed_ips.create_and_poll,
        )
        self.delete_and_poll = to_raw_response_wrapper(
            reserved_fixed_ips.delete_and_poll,
        )

    @cached_property
    def vip(self) -> VipResourceWithRawResponse:
        return VipResourceWithRawResponse(self._reserved_fixed_ips.vip)


class AsyncReservedFixedIPsResourceWithRawResponse:
    def __init__(self, reserved_fixed_ips: AsyncReservedFixedIPsResource) -> None:
        self._reserved_fixed_ips = reserved_fixed_ips

        self.create = async_to_raw_response_wrapper(
            reserved_fixed_ips.create,
        )
        self.update = async_to_raw_response_wrapper(
            reserved_fixed_ips.update,
        )
        self.list = async_to_raw_response_wrapper(
            reserved_fixed_ips.list,
        )
        self.delete = async_to_raw_response_wrapper(
            reserved_fixed_ips.delete,
        )
        self.get = async_to_raw_response_wrapper(
            reserved_fixed_ips.get,
        )
        self.create_and_poll = async_to_raw_response_wrapper(
            reserved_fixed_ips.create_and_poll,
        )
        self.delete_and_poll = async_to_raw_response_wrapper(
            reserved_fixed_ips.delete_and_poll,
        )

    @cached_property
    def vip(self) -> AsyncVipResourceWithRawResponse:
        return AsyncVipResourceWithRawResponse(self._reserved_fixed_ips.vip)


class ReservedFixedIPsResourceWithStreamingResponse:
    def __init__(self, reserved_fixed_ips: ReservedFixedIPsResource) -> None:
        self._reserved_fixed_ips = reserved_fixed_ips

        self.create = to_streamed_response_wrapper(
            reserved_fixed_ips.create,
        )
        self.update = to_streamed_response_wrapper(
            reserved_fixed_ips.update,
        )
        self.list = to_streamed_response_wrapper(
            reserved_fixed_ips.list,
        )
        self.delete = to_streamed_response_wrapper(
            reserved_fixed_ips.delete,
        )
        self.get = to_streamed_response_wrapper(
            reserved_fixed_ips.get,
        )
        self.create_and_poll = to_streamed_response_wrapper(
            reserved_fixed_ips.create_and_poll,
        )
        self.delete_and_poll = to_streamed_response_wrapper(
            reserved_fixed_ips.delete_and_poll,
        )

    @cached_property
    def vip(self) -> VipResourceWithStreamingResponse:
        return VipResourceWithStreamingResponse(self._reserved_fixed_ips.vip)


class AsyncReservedFixedIPsResourceWithStreamingResponse:
    def __init__(self, reserved_fixed_ips: AsyncReservedFixedIPsResource) -> None:
        self._reserved_fixed_ips = reserved_fixed_ips

        self.create = async_to_streamed_response_wrapper(
            reserved_fixed_ips.create,
        )
        self.update = async_to_streamed_response_wrapper(
            reserved_fixed_ips.update,
        )
        self.list = async_to_streamed_response_wrapper(
            reserved_fixed_ips.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            reserved_fixed_ips.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            reserved_fixed_ips.get,
        )
        self.create_and_poll = async_to_streamed_response_wrapper(
            reserved_fixed_ips.create_and_poll,
        )
        self.delete_and_poll = async_to_streamed_response_wrapper(
            reserved_fixed_ips.delete_and_poll,
        )

    @cached_property
    def vip(self) -> AsyncVipResourceWithStreamingResponse:
        return AsyncVipResourceWithStreamingResponse(self._reserved_fixed_ips.vip)
