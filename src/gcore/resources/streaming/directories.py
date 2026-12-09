# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Any, Optional, cast

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncPageStreamingItems, AsyncPageStreamingItems
from ..._base_client import AsyncPaginator, make_request_options
from ...types.streaming import (
    directory_get_params,
    directory_list_params,
    directory_create_params,
    directory_update_params,
)
from ...types.streaming.directory import Directory
from ...types.streaming.directories_tree import DirectoriesTree
from ...types.streaming.directory_response import DirectoryResponse
from ...types.streaming.directory_content_item import DirectoryContentItem

__all__ = ["DirectoriesResource", "AsyncDirectoriesResource"]


class DirectoriesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DirectoriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return DirectoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DirectoriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return DirectoriesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        parent_id: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoryResponse:
        """
        Use this method to create a new directory entity.

        Args:
          name: Title of the directory, from 1 to 255 characters. The title must be unique among
              the directories with the same parent.

          parent_id: ID of a parent directory. "null" if it's in the root.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/streaming/directories",
            body=maybe_transform(
                {
                    "name": name,
                    "parent_id": parent_id,
                },
                directory_create_params.DirectoryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoryResponse,
        )

    def update(
        self,
        directory_id: int,
        *,
        name: str | Omit = omit,
        parent_id: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoryResponse:
        """
        Change a directory name or move to another "parent_id".

        Args:
          name: Title of the directory, from 1 to 255 characters. The title must be unique among
              the directories with the same parent. Omit this if you don't want to change.

          parent_id: ID of a parent directory. Send "null" to move the directory to the root. Omit
              this if you don't want to change.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._patch(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            body=maybe_transform(
                {
                    "name": name,
                    "parent_id": parent_id,
                },
                directory_update_params.DirectoryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoryResponse,
        )

    def list(
        self,
        *,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPageStreamingItems[DirectoryContentItem]:
        """
        List of directories and videos at the root level of the client's video hosting.
        For the hierarchical structure, use the "/directories/tree" method.

        Use the "id" of a directory from this list as "directory_id" when uploading
        videos or creating subdirectories.

        The list is paginated. Use "page" and "per_page" to go through it. The
        pagination data is returned in the "x-page", "x-per-page", "x-total" and
        "x-total-pages" response headers. A page past the end returns an empty "items"
        array.

        The items are sorted: directories first, then videos. Within each group the
        newest items come first.

        Args:
          page: Page number. Starts at 1.

          per_page: Number of items (directories and videos) per page. The maximum is 100, a larger
              value is reduced to 100.

          search: Case-insensitive search by part of the name or slug of directories and videos.
              When set, the search covers all levels of the client's directories, not only the
              root level. The characters "\\__" and "%" in the search text work as wildcards
              (any one character, any number of characters).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/streaming/directories",
            page=SyncPageStreamingItems[DirectoryContentItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    directory_list_params.DirectoryListParams,
                ),
            ),
            model=cast(Any, DirectoryContentItem),  # Union types cannot be passed in as arguments in the type system
        )

    def delete(
        self,
        directory_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a directory **and all entities inside**.

        After its execution, all contents of the directory will be deleted recursively:

        - Subdirectories
        - Videos

        The directory and contents are deleted permanently and irreversibly. Therefore,
        it is impossible to restore files after this.

        For details, see the Product Documentation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        directory_id: int,
        *,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directory:
        """Complete directory structure with contents.

        The structure contains both
        subfolders and videos in a continuous list.

        The contents ("items") are paginated. Use "page" and "per_page" to go through
        them. The pagination data is returned in the "x-page", "x-per-page", "x-total"
        and "x-total-pages" response headers. A page past the end returns an empty
        "items" array. The "items_count" field is the total number of objects in the
        directory and is the same on every page.

        The items are sorted: subdirectories first, then videos. Within each group the
        newest items come first.

        Args:
          page: Page number. Starts at 1.

          per_page: Number of directory items (subdirectories and videos) per page. The maximum is
              100, a larger value is reduced to 100.

          search: Case-insensitive search by part of the name or slug of subdirectories and
              videos. When set, the search covers all levels of the client's directories, not
              only the requested one. The characters "\\__" and "%" in the search text work as
              wildcards (any one character, any number of characters). The "items_count" field
              does not depend on it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    directory_get_params.DirectoryGetParams,
                ),
            ),
            cast_to=Directory,
        )

    def get_tree(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoriesTree:
        """
        Tree structure of directories.

        This endpoint returns hierarchical data about directories in video hosting.
        """
        return self._get(
            "/streaming/directories/tree",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoriesTree,
        )


class AsyncDirectoriesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDirectoriesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDirectoriesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDirectoriesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return AsyncDirectoriesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        parent_id: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoryResponse:
        """
        Use this method to create a new directory entity.

        Args:
          name: Title of the directory, from 1 to 255 characters. The title must be unique among
              the directories with the same parent.

          parent_id: ID of a parent directory. "null" if it's in the root.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/streaming/directories",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "parent_id": parent_id,
                },
                directory_create_params.DirectoryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoryResponse,
        )

    async def update(
        self,
        directory_id: int,
        *,
        name: str | Omit = omit,
        parent_id: Optional[int] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoryResponse:
        """
        Change a directory name or move to another "parent_id".

        Args:
          name: Title of the directory, from 1 to 255 characters. The title must be unique among
              the directories with the same parent. Omit this if you don't want to change.

          parent_id: ID of a parent directory. Send "null" to move the directory to the root. Omit
              this if you don't want to change.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._patch(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "parent_id": parent_id,
                },
                directory_update_params.DirectoryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoryResponse,
        )

    def list(
        self,
        *,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[DirectoryContentItem, AsyncPageStreamingItems[DirectoryContentItem]]:
        """
        List of directories and videos at the root level of the client's video hosting.
        For the hierarchical structure, use the "/directories/tree" method.

        Use the "id" of a directory from this list as "directory_id" when uploading
        videos or creating subdirectories.

        The list is paginated. Use "page" and "per_page" to go through it. The
        pagination data is returned in the "x-page", "x-per-page", "x-total" and
        "x-total-pages" response headers. A page past the end returns an empty "items"
        array.

        The items are sorted: directories first, then videos. Within each group the
        newest items come first.

        Args:
          page: Page number. Starts at 1.

          per_page: Number of items (directories and videos) per page. The maximum is 100, a larger
              value is reduced to 100.

          search: Case-insensitive search by part of the name or slug of directories and videos.
              When set, the search covers all levels of the client's directories, not only the
              root level. The characters "\\__" and "%" in the search text work as wildcards
              (any one character, any number of characters).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/streaming/directories",
            page=AsyncPageStreamingItems[DirectoryContentItem],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    directory_list_params.DirectoryListParams,
                ),
            ),
            model=cast(Any, DirectoryContentItem),  # Union types cannot be passed in as arguments in the type system
        )

    async def delete(
        self,
        directory_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a directory **and all entities inside**.

        After its execution, all contents of the directory will be deleted recursively:

        - Subdirectories
        - Videos

        The directory and contents are deleted permanently and irreversibly. Therefore,
        it is impossible to restore files after this.

        For details, see the Product Documentation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        directory_id: int,
        *,
        page: int | Omit = omit,
        per_page: int | Omit = omit,
        search: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Directory:
        """Complete directory structure with contents.

        The structure contains both
        subfolders and videos in a continuous list.

        The contents ("items") are paginated. Use "page" and "per_page" to go through
        them. The pagination data is returned in the "x-page", "x-per-page", "x-total"
        and "x-total-pages" response headers. A page past the end returns an empty
        "items" array. The "items_count" field is the total number of objects in the
        directory and is the same on every page.

        The items are sorted: subdirectories first, then videos. Within each group the
        newest items come first.

        Args:
          page: Page number. Starts at 1.

          per_page: Number of directory items (subdirectories and videos) per page. The maximum is
              100, a larger value is reduced to 100.

          search: Case-insensitive search by part of the name or slug of subdirectories and
              videos. When set, the search covers all levels of the client's directories, not
              only the requested one. The characters "\\__" and "%" in the search text work as
              wildcards (any one character, any number of characters). The "items_count" field
              does not depend on it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            path_template("/streaming/directories/{directory_id}", directory_id=directory_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "page": page,
                        "per_page": per_page,
                        "search": search,
                    },
                    directory_get_params.DirectoryGetParams,
                ),
            ),
            cast_to=Directory,
        )

    async def get_tree(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DirectoriesTree:
        """
        Tree structure of directories.

        This endpoint returns hierarchical data about directories in video hosting.
        """
        return await self._get(
            "/streaming/directories/tree",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DirectoriesTree,
        )


class DirectoriesResourceWithRawResponse:
    def __init__(self, directories: DirectoriesResource) -> None:
        self._directories = directories

        self.create = to_raw_response_wrapper(
            directories.create,
        )
        self.update = to_raw_response_wrapper(
            directories.update,
        )
        self.list = to_raw_response_wrapper(
            directories.list,
        )
        self.delete = to_raw_response_wrapper(
            directories.delete,
        )
        self.get = to_raw_response_wrapper(
            directories.get,
        )
        self.get_tree = to_raw_response_wrapper(
            directories.get_tree,
        )


class AsyncDirectoriesResourceWithRawResponse:
    def __init__(self, directories: AsyncDirectoriesResource) -> None:
        self._directories = directories

        self.create = async_to_raw_response_wrapper(
            directories.create,
        )
        self.update = async_to_raw_response_wrapper(
            directories.update,
        )
        self.list = async_to_raw_response_wrapper(
            directories.list,
        )
        self.delete = async_to_raw_response_wrapper(
            directories.delete,
        )
        self.get = async_to_raw_response_wrapper(
            directories.get,
        )
        self.get_tree = async_to_raw_response_wrapper(
            directories.get_tree,
        )


class DirectoriesResourceWithStreamingResponse:
    def __init__(self, directories: DirectoriesResource) -> None:
        self._directories = directories

        self.create = to_streamed_response_wrapper(
            directories.create,
        )
        self.update = to_streamed_response_wrapper(
            directories.update,
        )
        self.list = to_streamed_response_wrapper(
            directories.list,
        )
        self.delete = to_streamed_response_wrapper(
            directories.delete,
        )
        self.get = to_streamed_response_wrapper(
            directories.get,
        )
        self.get_tree = to_streamed_response_wrapper(
            directories.get_tree,
        )


class AsyncDirectoriesResourceWithStreamingResponse:
    def __init__(self, directories: AsyncDirectoriesResource) -> None:
        self._directories = directories

        self.create = async_to_streamed_response_wrapper(
            directories.create,
        )
        self.update = async_to_streamed_response_wrapper(
            directories.update,
        )
        self.list = async_to_streamed_response_wrapper(
            directories.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            directories.delete,
        )
        self.get = async_to_streamed_response_wrapper(
            directories.get,
        )
        self.get_tree = async_to_streamed_response_wrapper(
            directories.get_tree,
        )
