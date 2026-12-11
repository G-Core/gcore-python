# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from .flavors import (
    FlavorsResource,
    AsyncFlavorsResource,
    FlavorsResourceWithRawResponse,
    AsyncFlavorsResourceWithRawResponse,
    FlavorsResourceWithStreamingResponse,
    AsyncFlavorsResourceWithStreamingResponse,
)
from .versions import (
    VersionsResource,
    AsyncVersionsResource,
    VersionsResourceWithRawResponse,
    AsyncVersionsResourceWithRawResponse,
    VersionsResourceWithStreamingResponse,
    AsyncVersionsResourceWithStreamingResponse,
)
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from .clusters.clusters import (
    ClustersResource,
    AsyncClustersResource,
    ClustersResourceWithRawResponse,
    AsyncClustersResourceWithRawResponse,
    ClustersResourceWithStreamingResponse,
    AsyncClustersResourceWithStreamingResponse,
)

__all__ = ["K8SResource", "AsyncK8SResource"]


class K8SResource(SyncAPIResource):
    @cached_property
    def versions(self) -> VersionsResource:
        return VersionsResource(self._client)

    @cached_property
    def flavors(self) -> FlavorsResource:
        return FlavorsResource(self._client)

    @cached_property
    def clusters(self) -> ClustersResource:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return ClustersResource(self._client)

    @cached_property
    def with_raw_response(self) -> K8SResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return K8SResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> K8SResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return K8SResourceWithStreamingResponse(self)


class AsyncK8SResource(AsyncAPIResource):
    @cached_property
    def versions(self) -> AsyncVersionsResource:
        return AsyncVersionsResource(self._client)

    @cached_property
    def flavors(self) -> AsyncFlavorsResource:
        return AsyncFlavorsResource(self._client)

    @cached_property
    def clusters(self) -> AsyncClustersResource:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return AsyncClustersResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncK8SResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return AsyncK8SResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncK8SResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return AsyncK8SResourceWithStreamingResponse(self)


class K8SResourceWithRawResponse:
    def __init__(self, k8s: K8SResource) -> None:
        self._k8s = k8s

    @cached_property
    def versions(self) -> VersionsResourceWithRawResponse:
        return VersionsResourceWithRawResponse(self._k8s.versions)

    @cached_property
    def flavors(self) -> FlavorsResourceWithRawResponse:
        return FlavorsResourceWithRawResponse(self._k8s.flavors)

    @cached_property
    def clusters(self) -> ClustersResourceWithRawResponse:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return ClustersResourceWithRawResponse(self._k8s.clusters)


class AsyncK8SResourceWithRawResponse:
    def __init__(self, k8s: AsyncK8SResource) -> None:
        self._k8s = k8s

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithRawResponse:
        return AsyncVersionsResourceWithRawResponse(self._k8s.versions)

    @cached_property
    def flavors(self) -> AsyncFlavorsResourceWithRawResponse:
        return AsyncFlavorsResourceWithRawResponse(self._k8s.flavors)

    @cached_property
    def clusters(self) -> AsyncClustersResourceWithRawResponse:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return AsyncClustersResourceWithRawResponse(self._k8s.clusters)


class K8SResourceWithStreamingResponse:
    def __init__(self, k8s: K8SResource) -> None:
        self._k8s = k8s

    @cached_property
    def versions(self) -> VersionsResourceWithStreamingResponse:
        return VersionsResourceWithStreamingResponse(self._k8s.versions)

    @cached_property
    def flavors(self) -> FlavorsResourceWithStreamingResponse:
        return FlavorsResourceWithStreamingResponse(self._k8s.flavors)

    @cached_property
    def clusters(self) -> ClustersResourceWithStreamingResponse:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return ClustersResourceWithStreamingResponse(self._k8s.clusters)


class AsyncK8SResourceWithStreamingResponse:
    def __init__(self, k8s: AsyncK8SResource) -> None:
        self._k8s = k8s

    @cached_property
    def versions(self) -> AsyncVersionsResourceWithStreamingResponse:
        return AsyncVersionsResourceWithStreamingResponse(self._k8s.versions)

    @cached_property
    def flavors(self) -> AsyncFlavorsResourceWithStreamingResponse:
        return AsyncFlavorsResourceWithStreamingResponse(self._k8s.flavors)

    @cached_property
    def clusters(self) -> AsyncClustersResourceWithStreamingResponse:
        """
        Managed Kubernetes clusters with configurable worker node pools, networking, and cluster add-ons.
        """
        return AsyncClustersResourceWithStreamingResponse(self._k8s.clusters)
