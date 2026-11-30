# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ...types import transparenzregister_set_credentials_v1_params
from .extract import (
    ExtractResource,
    AsyncExtractResource,
    ExtractResourceWithRawResponse,
    AsyncExtractResourceWithRawResponse,
    ExtractResourceWithStreamingResponse,
    AsyncExtractResourceWithStreamingResponse,
)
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
from ..._base_client import make_request_options
from ...types.transparenzregister_list_credentials_v1_response import TransparenzregisterListCredentialsV1Response

__all__ = ["TransparenzregisterResource", "AsyncTransparenzregisterResource"]


class TransparenzregisterResource(SyncAPIResource):
    @cached_property
    def extract(self) -> ExtractResource:
        return ExtractResource(self._client)

    @cached_property
    def with_raw_response(self) -> TransparenzregisterResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/oregister/openregister-python#accessing-raw-response-data-eg-headers
        """
        return TransparenzregisterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TransparenzregisterResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/oregister/openregister-python#with_streaming_response
        """
        return TransparenzregisterResourceWithStreamingResponse(self)

    def delete_credentials_v1(
        self,
        name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Permanently delete a stored Transparenzregister credential set.

        The freed slot
        counts toward the account's credential limit again. Completed extracts stay
        retrievable. Polling an extract that is still processing under this name returns
        `409` until credentials are stored under the same name again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/v1/transparenzregister/credentials/{name}", name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def list_credentials_v1(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TransparenzregisterListCredentialsV1Response:
        """
        List the Transparenzregister credential sets stored for this account, ordered by
        name. Passwords are never returned.
        """
        return self._get(
            "/v1/transparenzregister/credentials",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TransparenzregisterListCredentialsV1Response,
        )

    def set_credentials_v1(
        self,
        *,
        password: str,
        username: str,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Store username and password credentials for accessing the Transparenzregister
        API. These credentials will be used for subsequent requests to retrieve company
        documents. Credential names are user-scoped; the reserved name `sandbox` cannot
        be used. Credentials are validated against Transparenzregister before they are
        persisted.

        Args:
          password: Password for Transparenzregister API access.

          username: Username for Transparenzregister API access. Example: "compliance@example.com"

          name: Name to identify this set of credentials. Allows storing multiple
              Transparenzregister credentials per user (e.g., for different accounts or
              clients). Defaults to 'default' if not provided. Cannot be `sandbox` because
              that name is reserved for test-mode extracts. Letters, digits, `_` and `-` only,
              at most 64 characters. Example: "client_a"

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            "/v1/transparenzregister/credentials",
            body=maybe_transform(
                {
                    "password": password,
                    "username": username,
                    "name": name,
                },
                transparenzregister_set_credentials_v1_params.TransparenzregisterSetCredentialsV1Params,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncTransparenzregisterResource(AsyncAPIResource):
    @cached_property
    def extract(self) -> AsyncExtractResource:
        return AsyncExtractResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncTransparenzregisterResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/oregister/openregister-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTransparenzregisterResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTransparenzregisterResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/oregister/openregister-python#with_streaming_response
        """
        return AsyncTransparenzregisterResourceWithStreamingResponse(self)

    async def delete_credentials_v1(
        self,
        name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Permanently delete a stored Transparenzregister credential set.

        The freed slot
        counts toward the account's credential limit again. Completed extracts stay
        retrievable. Polling an extract that is still processing under this name returns
        `409` until credentials are stored under the same name again.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not name:
            raise ValueError(f"Expected a non-empty value for `name` but received {name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/v1/transparenzregister/credentials/{name}", name=name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def list_credentials_v1(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TransparenzregisterListCredentialsV1Response:
        """
        List the Transparenzregister credential sets stored for this account, ordered by
        name. Passwords are never returned.
        """
        return await self._get(
            "/v1/transparenzregister/credentials",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TransparenzregisterListCredentialsV1Response,
        )

    async def set_credentials_v1(
        self,
        *,
        password: str,
        username: str,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Store username and password credentials for accessing the Transparenzregister
        API. These credentials will be used for subsequent requests to retrieve company
        documents. Credential names are user-scoped; the reserved name `sandbox` cannot
        be used. Credentials are validated against Transparenzregister before they are
        persisted.

        Args:
          password: Password for Transparenzregister API access.

          username: Username for Transparenzregister API access. Example: "compliance@example.com"

          name: Name to identify this set of credentials. Allows storing multiple
              Transparenzregister credentials per user (e.g., for different accounts or
              clients). Defaults to 'default' if not provided. Cannot be `sandbox` because
              that name is reserved for test-mode extracts. Letters, digits, `_` and `-` only,
              at most 64 characters. Example: "client_a"

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            "/v1/transparenzregister/credentials",
            body=await async_maybe_transform(
                {
                    "password": password,
                    "username": username,
                    "name": name,
                },
                transparenzregister_set_credentials_v1_params.TransparenzregisterSetCredentialsV1Params,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class TransparenzregisterResourceWithRawResponse:
    def __init__(self, transparenzregister: TransparenzregisterResource) -> None:
        self._transparenzregister = transparenzregister

        self.delete_credentials_v1 = to_raw_response_wrapper(
            transparenzregister.delete_credentials_v1,
        )
        self.list_credentials_v1 = to_raw_response_wrapper(
            transparenzregister.list_credentials_v1,
        )
        self.set_credentials_v1 = to_raw_response_wrapper(
            transparenzregister.set_credentials_v1,
        )

    @cached_property
    def extract(self) -> ExtractResourceWithRawResponse:
        return ExtractResourceWithRawResponse(self._transparenzregister.extract)


class AsyncTransparenzregisterResourceWithRawResponse:
    def __init__(self, transparenzregister: AsyncTransparenzregisterResource) -> None:
        self._transparenzregister = transparenzregister

        self.delete_credentials_v1 = async_to_raw_response_wrapper(
            transparenzregister.delete_credentials_v1,
        )
        self.list_credentials_v1 = async_to_raw_response_wrapper(
            transparenzregister.list_credentials_v1,
        )
        self.set_credentials_v1 = async_to_raw_response_wrapper(
            transparenzregister.set_credentials_v1,
        )

    @cached_property
    def extract(self) -> AsyncExtractResourceWithRawResponse:
        return AsyncExtractResourceWithRawResponse(self._transparenzregister.extract)


class TransparenzregisterResourceWithStreamingResponse:
    def __init__(self, transparenzregister: TransparenzregisterResource) -> None:
        self._transparenzregister = transparenzregister

        self.delete_credentials_v1 = to_streamed_response_wrapper(
            transparenzregister.delete_credentials_v1,
        )
        self.list_credentials_v1 = to_streamed_response_wrapper(
            transparenzregister.list_credentials_v1,
        )
        self.set_credentials_v1 = to_streamed_response_wrapper(
            transparenzregister.set_credentials_v1,
        )

    @cached_property
    def extract(self) -> ExtractResourceWithStreamingResponse:
        return ExtractResourceWithStreamingResponse(self._transparenzregister.extract)


class AsyncTransparenzregisterResourceWithStreamingResponse:
    def __init__(self, transparenzregister: AsyncTransparenzregisterResource) -> None:
        self._transparenzregister = transparenzregister

        self.delete_credentials_v1 = async_to_streamed_response_wrapper(
            transparenzregister.delete_credentials_v1,
        )
        self.list_credentials_v1 = async_to_streamed_response_wrapper(
            transparenzregister.list_credentials_v1,
        )
        self.set_credentials_v1 = async_to_streamed_response_wrapper(
            transparenzregister.set_credentials_v1,
        )

    @cached_property
    def extract(self) -> AsyncExtractResourceWithStreamingResponse:
        return AsyncExtractResourceWithStreamingResponse(self._transparenzregister.extract)
