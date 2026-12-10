# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gcore import Gcore, AsyncGcore
from tests.utils import assert_matches_type
from gcore.types.cloud import RouterPrice

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestRouters:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_preview(self, client: Gcore) -> None:
        router = client.cloud.pricing.routers.preview(
            project_id=1,
            region_id=1,
        )
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    def test_method_preview_with_all_params(self, client: Gcore) -> None:
        router = client.cloud.pricing.routers.preview(
            project_id=1,
            region_id=1,
            external_gateway={
                "network_id": "3d1e9779-b8ad-4c8e-a1a4-0a03671f07f7",
                "snat_enabled": True,
            },
        )
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    def test_raw_response_preview(self, client: Gcore) -> None:
        response = client.cloud.pricing.routers.with_raw_response.preview(
            project_id=1,
            region_id=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        router = response.parse()
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    def test_streaming_response_preview(self, client: Gcore) -> None:
        with client.cloud.pricing.routers.with_streaming_response.preview(
            project_id=1,
            region_id=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            router = response.parse()
            assert_matches_type(RouterPrice, router, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncRouters:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_preview(self, async_client: AsyncGcore) -> None:
        router = await async_client.cloud.pricing.routers.preview(
            project_id=1,
            region_id=1,
        )
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    async def test_method_preview_with_all_params(self, async_client: AsyncGcore) -> None:
        router = await async_client.cloud.pricing.routers.preview(
            project_id=1,
            region_id=1,
            external_gateway={
                "network_id": "3d1e9779-b8ad-4c8e-a1a4-0a03671f07f7",
                "snat_enabled": True,
            },
        )
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncGcore) -> None:
        response = await async_client.cloud.pricing.routers.with_raw_response.preview(
            project_id=1,
            region_id=1,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        router = await response.parse()
        assert_matches_type(RouterPrice, router, path=["response"])

    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncGcore) -> None:
        async with async_client.cloud.pricing.routers.with_streaming_response.preview(
            project_id=1,
            region_id=1,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            router = await response.parse()
            assert_matches_type(RouterPrice, router, path=["response"])

        assert cast(Any, response.is_closed) is True
