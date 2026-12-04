from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_calendar_subscriber_error import (
    DeleteCalendarSubscriberErrorBody,
    delete_calendar_subscriber_error_mapper,
)
from ..errors.retrieve_calendar_subscriber_error import (
    RetrieveCalendarSubscriberErrorBody,
    retrieve_calendar_subscriber_error_mapper,
)
from ..errors.search_calendar_subscribers_error import (
    SearchCalendarSubscribersErrorBody,
    search_calendar_subscribers_error_mapper,
)
from ..models.enums.sort_by import SortBy, SortByOrStr
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..models.enums.status import StatusOrStr
from ..models.subscriber import Subscriber
from ..models.subscriber_search200 import SubscriberSearch200
from ..server.server import Server


class CalendarSubscribers:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalendarSubscribersWithRawResponse(client, server, auth)

    def delete_calendar_subscriber(
        self, subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Permenantly deletes a calendar subscriber. It cannot be undone.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_calendar_subscriber(subscriber_id, request_options=request_options)
        )

    def retrieve_calendar_subscriber(
        self, subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Subscriber:
        """Retrieves a calendar subscriber object.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.retrieve_calendar_subscriber(subscriber_id, request_options=request_options)
        )

    def search_calendar_subscribers(
        self,
        *,
        calendar_ids: list[str] | None = None,
        status: list[StatusOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByOrStr | None = SortBy.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SubscriberSearch200:
        """Search for calendar subscribers that have been previously created. Returns a search result object that
        contains a ``subscribers`` property that contains an array of up to ``page_size`` calendar subscribers. If no
        calendar subscribers match the query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            status: Only return subscribers with a specific status. Allowed values are: * ``active``: The calendar
                subscriber's feed has synced in the last 30 days. * ``inactive``: The calendar subscriber's feed has not
                synced in the last 30 days. * ``blocked``: The calendar subscriber has been blocked by the calendar
                owner. The calendar subscriber's feed will not show any events.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar subscriber property to sort by. Allowed values are ``created``, ``synced``, or
                ``calendar_id``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchCalendarSubscribers400 | RawError``."""
        return unwrap(
            self._with_raw_response.search_calendar_subscribers(
                calendar_ids=calendar_ids,
                status=status,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CalendarSubscribersWithRawResponse:
        return self._with_raw_response


class AsyncCalendarSubscribers:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalendarSubscribersWithRawResponse(client, server, auth)

    async def delete_calendar_subscriber(
        self, subscriber_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Permenantly deletes a calendar subscriber. It cannot be undone.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_calendar_subscriber(subscriber_id, request_options=request_options)
        )

    async def retrieve_calendar_subscriber(
        self, subscriber_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Subscriber:
        """Retrieves a calendar subscriber object.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_calendar_subscriber(subscriber_id, request_options=request_options)
        )

    async def search_calendar_subscribers(
        self,
        *,
        calendar_ids: list[str] | None = None,
        status: list[StatusOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByOrStr | None = SortBy.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SubscriberSearch200:
        """Search for calendar subscribers that have been previously created. Returns a search result object that
        contains a ``subscribers`` property that contains an array of up to ``page_size`` calendar subscribers. If no
        calendar subscribers match the query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            status: Only return subscribers with a specific status. Allowed values are: * ``active``: The calendar
                subscriber's feed has synced in the last 30 days. * ``inactive``: The calendar subscriber's feed has not
                synced in the last 30 days. * ``blocked``: The calendar subscriber has been blocked by the calendar
                owner. The calendar subscriber's feed will not show any events.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar subscriber property to sort by. Allowed values are ``created``, ``synced``, or
                ``calendar_id``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchCalendarSubscribers400 | RawError``."""
        return unwrap(
            await self._with_raw_response.search_calendar_subscribers(
                calendar_ids=calendar_ids,
                status=status,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCalendarSubscribersWithRawResponse:
        return self._with_raw_response


class CalendarSubscribersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_calendar_subscriber(
        self, subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCalendarSubscriberErrorBody]:
        """Permenantly deletes a calendar subscriber. It cannot be undone.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/subscribers/{subscriber_id}"),
            path_params=[param[str]("subscriber_id", subscriber_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=delete_calendar_subscriber_error_mapper,
            request_options=request_options,
        )

    def retrieve_calendar_subscriber(
        self, subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Subscriber, RetrieveCalendarSubscriberErrorBody]:
        """Retrieves a calendar subscriber object.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscribers/{subscriber_id}"),
            path_params=[param[str]("subscriber_id", subscriber_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Subscriber],
            error_mapper=retrieve_calendar_subscriber_error_mapper,
            request_options=request_options,
        )

    def search_calendar_subscribers(
        self,
        *,
        calendar_ids: list[str] | None = None,
        status: list[StatusOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByOrStr | None = SortBy.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriberSearch200, SearchCalendarSubscribersErrorBody]:
        """Search for calendar subscribers that have been previously created. Returns a search result object that
        contains a ``subscribers`` property that contains an array of up to ``page_size`` calendar subscribers. If no
        calendar subscribers match the query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            status: Only return subscribers with a specific status. Allowed values are: * ``active``: The calendar
                subscriber's feed has synced in the last 30 days. * ``inactive``: The calendar subscriber's feed has not
                synced in the last 30 days. * ``blocked``: The calendar subscriber has been blocked by the calendar
                owner. The calendar subscriber's feed will not show any events.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar subscriber property to sort by. Allowed values are ``created``, ``synced``, or
                ``calendar_id``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscribers"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[StatusOrStr] | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SubscriberSearch200],
            error_mapper=search_calendar_subscribers_error_mapper,
            request_options=request_options,
        )


class AsyncCalendarSubscribersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_calendar_subscriber(
        self, subscriber_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCalendarSubscriberErrorBody]:
        """Permenantly deletes a calendar subscriber. It cannot be undone.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/subscribers/{subscriber_id}"),
            path_params=[param[str]("subscriber_id", subscriber_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=delete_calendar_subscriber_error_mapper,
            request_options=request_options,
        )

    async def retrieve_calendar_subscriber(
        self, subscriber_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Subscriber, RetrieveCalendarSubscriberErrorBody]:
        """Retrieves a calendar subscriber object.

        Args:
            subscriber_id: Unique identifier for the calendar subscriber.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscribers/{subscriber_id}"),
            path_params=[param[str]("subscriber_id", subscriber_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Subscriber],
            error_mapper=retrieve_calendar_subscriber_error_mapper,
            request_options=request_options,
        )

    async def search_calendar_subscribers(
        self,
        *,
        calendar_ids: list[str] | None = None,
        status: list[StatusOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByOrStr | None = SortBy.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SubscriberSearch200, SearchCalendarSubscribersErrorBody]:
        """Search for calendar subscribers that have been previously created. Returns a search result object that
        contains a ``subscribers`` property that contains an array of up to ``page_size`` calendar subscribers. If no
        calendar subscribers match the query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            status: Only return subscribers with a specific status. Allowed values are: * ``active``: The calendar
                subscriber's feed has synced in the last 30 days. * ``inactive``: The calendar subscriber's feed has not
                synced in the last 30 days. * ``blocked``: The calendar subscriber has been blocked by the calendar
                owner. The calendar subscriber's feed will not show any events.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar subscriber property to sort by. Allowed values are ``created``, ``synced``, or
                ``calendar_id``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/subscribers"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[StatusOrStr] | None]("status", status),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SubscriberSearch200],
            error_mapper=search_calendar_subscribers_error_mapper,
            request_options=request_options,
        )
