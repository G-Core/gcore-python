# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gcore import Gcore, AsyncGcore
from tests.utils import assert_matches_type
from gcore.pagination import SyncOffsetPage, AsyncOffsetPage
from gcore.types.cloud import K8SClusterVersion

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestVersions:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Gcore) -> None:
        version = client.cloud.k8s.versions.list(
            project_id=1,
            region_id=7,
        )
        assert_matches_type(SyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Gcore) -> None:
        version = client.cloud.k8s.versions.list(
            project_id=1,
            region_id=7,
            limit=1000,
            offset=0,
        )
        assert_matches_type(SyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Gcore) -> None:
        response = client.cloud.k8s.versions.with_raw_response.list(
            project_id=1,
            region_id=7,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = response.parse()
        assert_matches_type(SyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Gcore) -> None:
        with client.cloud.k8s.versions.with_streaming_response.list(
            project_id=1,
            region_id=7,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = response.parse()
            assert_matches_type(SyncOffsetPage[K8SClusterVersion], version, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncVersions:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncGcore) -> None:
        version = await async_client.cloud.k8s.versions.list(
            project_id=1,
            region_id=7,
        )
        assert_matches_type(AsyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncGcore) -> None:
        version = await async_client.cloud.k8s.versions.list(
            project_id=1,
            region_id=7,
            limit=1000,
            offset=0,
        )
        assert_matches_type(AsyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGcore) -> None:
        response = await async_client.cloud.k8s.versions.with_raw_response.list(
            project_id=1,
            region_id=7,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        version = await response.parse()
        assert_matches_type(AsyncOffsetPage[K8SClusterVersion], version, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGcore) -> None:
        async with async_client.cloud.k8s.versions.with_streaming_response.list(
            project_id=1,
            region_id=7,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            version = await response.parse()
            assert_matches_type(AsyncOffsetPage[K8SClusterVersion], version, path=["response"])

        assert cast(Any, response.is_closed) is True
