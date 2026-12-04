from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    raw_error_response,
    unwrap,
)
from ..models.timezone import Timezone
from ..server.server import Server


class Timezones:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TimezonesWithRawResponse(client, server)

    def list_timezones(self, *, request_options: RequestOptionsOrDict | None = None) -> list[Timezone]:
        """Returns a list of timezones that are supported by AddEvent. The timezones are returned sorted by their offset
        from UTC, from negative offsets to positive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_timezones(request_options=request_options))

    @property
    def with_raw_response(self) -> TimezonesWithRawResponse:
        return self._with_raw_response


class AsyncTimezones:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTimezonesWithRawResponse(client, server)

    async def list_timezones(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> list[Timezone]:
        """Returns a list of timezones that are supported by AddEvent. The timezones are returned sorted by their offset
        from UTC, from negative offsets to positive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_timezones(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTimezonesWithRawResponse:
        return self._with_raw_response


class TimezonesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def list_timezones(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Timezone], RawError]:
        """Returns a list of timezones that are supported by AddEvent. The timezones are returned sorted by their offset
        from UTC, from negative offsets to positive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/timezones"),
            decoder=json_decoder[list[Timezone]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTimezonesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def list_timezones(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Timezone], RawError]:
        """Returns a list of timezones that are supported by AddEvent. The timezones are returned sorted by their offset
        from UTC, from negative offsets to positive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/timezones"),
            decoder=async_json_decoder[list[Timezone]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
