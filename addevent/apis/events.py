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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_event_error import CreateEventErrorBody, create_event_error_mapper
from ..errors.delete_event_error import DeleteEventErrorBody, delete_event_error_mapper
from ..errors.retrieve_event_error import RetrieveEventErrorBody, retrieve_event_error_mapper
from ..errors.search_events_error import SearchEventsErrorBody, search_events_error_mapper
from ..errors.update_event_error import UpdateEventErrorBody, update_event_error_mapper
from ..models.enums.sort_by_calendar_and_event_events_api import (
    SortByCalendarAndEventEventsApi,
    SortByCalendarAndEventEventsApiOrStr,
)
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..models.event import Event
from ..models.event_input import EventInput, EventInputDict
from ..models.event_input_update import EventInputUpdate, EventInputUpdateDict
from ..models.event_search200 import EventSearch200
from ..server.server import Server


class Events:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventsWithRawResponse(client, server, auth)

    def create_event(
        self, body: EventInput | EventInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Event:
        """Creates a new event on an existing calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.create_event(body, request_options=request_options))

    def delete_event(self, event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Permenantly deletes an event. It cannot be undone.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_event(event_id, request_options=request_options))

    def retrieve_event(self, event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Event:
        """Retrieves an event object.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_event(event_id, request_options=request_options))

    def search_events(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        datetime_min: str | None = None,
        datetime_max: str | None = None,
        search: str | None = None,
        custom_data_key: str | None = None,
        custom_data_value: str | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventSearch200:
        """Search for events you've previously created. Returns a search result object that contains an ``events``
        property that contains an array of up to ``page_size`` events. If no events match the query, the resulting array
        will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            datetime_min: Limits search results to events that *end after* this time, i.e. ``datetime_end >=
                datetime_min``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_min`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            datetime_max: Limits search results to events that *start before* this time, i.e. ``datetime_start =<
                datetime_max``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_max`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            search: Search term that searches across an event's ``title``, ``internal_name``, ``description``, and
                ``location``. Searches are case-insensitive.
            custom_data_key: Limits search results to objects with a given key-value pair in the ``custom_data`` field.
                If ``custom_data_key`` is provided, then ``custom_data_value`` must also be provided.
            custom_data_value: Limits search results to objects with a given key-value pair in the ``custom_data``
                field. If ``custom_data_value`` is provided, then ``custom_data_key`` must also be provided.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The event property to sort by. Allowed values are ``created``, ``title``, ``calendar_id``, or
                ``datetime_start``. If ``sort_order`` is provided, then ``sort_by`` must also be provided. The default
                sorting is ``created, desc`` *unless* ``datetime_start`` or ``datetime_end`` is provided, in which case
                the default sorting is ``datetime_start, asc``.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchEvents400 | RawError``."""
        return unwrap(
            self._with_raw_response.search_events(
                calendar_ids=calendar_ids,
                event_ids=event_ids,
                datetime_min=datetime_min,
                datetime_max=datetime_max,
                search=search,
                custom_data_key=custom_data_key,
                custom_data_value=custom_data_value,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def update_event(
        self,
        event_id: str,
        body: EventInputUpdate | EventInputUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Event:
        """Updates an event by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the event creation call.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.update_event(event_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> EventsWithRawResponse:
        return self._with_raw_response


class AsyncEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventsWithRawResponse(client, server, auth)

    async def create_event(
        self, body: EventInput | EventInputDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Event:
        """Creates a new event on an existing calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(await self._with_raw_response.create_event(body, request_options=request_options))

    async def delete_event(self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Permenantly deletes an event. It cannot be undone.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_event(event_id, request_options=request_options))

    async def retrieve_event(self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Event:
        """Retrieves an event object.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_event(event_id, request_options=request_options))

    async def search_events(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        datetime_min: str | None = None,
        datetime_max: str | None = None,
        search: str | None = None,
        custom_data_key: str | None = None,
        custom_data_value: str | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> EventSearch200:
        """Search for events you've previously created. Returns a search result object that contains an ``events``
        property that contains an array of up to ``page_size`` events. If no events match the query, the resulting array
        will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            datetime_min: Limits search results to events that *end after* this time, i.e. ``datetime_end >=
                datetime_min``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_min`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            datetime_max: Limits search results to events that *start before* this time, i.e. ``datetime_start =<
                datetime_max``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_max`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            search: Search term that searches across an event's ``title``, ``internal_name``, ``description``, and
                ``location``. Searches are case-insensitive.
            custom_data_key: Limits search results to objects with a given key-value pair in the ``custom_data`` field.
                If ``custom_data_key`` is provided, then ``custom_data_value`` must also be provided.
            custom_data_value: Limits search results to objects with a given key-value pair in the ``custom_data``
                field. If ``custom_data_value`` is provided, then ``custom_data_key`` must also be provided.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The event property to sort by. Allowed values are ``created``, ``title``, ``calendar_id``, or
                ``datetime_start``. If ``sort_order`` is provided, then ``sort_by`` must also be provided. The default
                sorting is ``created, desc`` *unless* ``datetime_start`` or ``datetime_end`` is provided, in which case
                the default sorting is ``datetime_start, asc``.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchEvents400 | RawError``."""
        return unwrap(
            await self._with_raw_response.search_events(
                calendar_ids=calendar_ids,
                event_ids=event_ids,
                datetime_min=datetime_min,
                datetime_max=datetime_max,
                search=search,
                custom_data_key=custom_data_key,
                custom_data_value=custom_data_value,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def update_event(
        self,
        event_id: str,
        body: EventInputUpdate | EventInputUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Event:
        """Updates an event by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the event creation call.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(await self._with_raw_response.update_event(event_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventsWithRawResponse:
        return self._with_raw_response


class EventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event(
        self, body: EventInput | EventInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Event, CreateEventErrorBody]:
        """Creates a new event on an existing calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventInput | EventInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Event],
            error_mapper=create_event_error_mapper,
            request_options=request_options,
        )

    def delete_event(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEventErrorBody]:
        """Permenantly deletes an event. It cannot be undone.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    def retrieve_event(
        self, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Event, RetrieveEventErrorBody]:
        """Retrieves an event object.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Event],
            error_mapper=retrieve_event_error_mapper,
            request_options=request_options,
        )

    def search_events(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        datetime_min: str | None = None,
        datetime_max: str | None = None,
        search: str | None = None,
        custom_data_key: str | None = None,
        custom_data_value: str | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventSearch200, SearchEventsErrorBody]:
        """Search for events you've previously created. Returns a search result object that contains an ``events``
        property that contains an array of up to ``page_size`` events. If no events match the query, the resulting array
        will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            datetime_min: Limits search results to events that *end after* this time, i.e. ``datetime_end >=
                datetime_min``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_min`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            datetime_max: Limits search results to events that *start before* this time, i.e. ``datetime_start =<
                datetime_max``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_max`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            search: Search term that searches across an event's ``title``, ``internal_name``, ``description``, and
                ``location``. Searches are case-insensitive.
            custom_data_key: Limits search results to objects with a given key-value pair in the ``custom_data`` field.
                If ``custom_data_key`` is provided, then ``custom_data_value`` must also be provided.
            custom_data_value: Limits search results to objects with a given key-value pair in the ``custom_data``
                field. If ``custom_data_value`` is provided, then ``custom_data_key`` must also be provided.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The event property to sort by. Allowed values are ``created``, ``title``, ``calendar_id``, or
                ``datetime_start``. If ``sort_order`` is provided, then ``sort_by`` must also be provided. The default
                sorting is ``created, desc`` *unless* ``datetime_start`` or ``datetime_end`` is provided, in which case
                the default sorting is ``datetime_start, asc``.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[str] | None]("event_ids", event_ids, style="csv"),
                param[str | None]("datetime_min", datetime_min),
                param[str | None]("datetime_max", datetime_max),
                param[str | None]("search", search),
                param[str | None]("custom_data_key", custom_data_key),
                param[str | None]("custom_data_value", custom_data_value),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventEventsApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[EventSearch200],
            error_mapper=search_events_error_mapper,
            request_options=request_options,
        )

    def update_event(
        self,
        event_id: str,
        body: EventInputUpdate | EventInputUpdateDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Event, UpdateEventErrorBody]:
        """Updates an event by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the event creation call.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventInputUpdate | EventInputUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Event],
            error_mapper=update_event_error_mapper,
            request_options=request_options,
        )


class AsyncEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event(
        self, body: EventInput | EventInputDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Event, CreateEventErrorBody]:
        """Creates a new event on an existing calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventInput | EventInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Event],
            error_mapper=create_event_error_mapper,
            request_options=request_options,
        )

    async def delete_event(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteEventErrorBody]:
        """Permenantly deletes an event. It cannot be undone.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=delete_event_error_mapper,
            request_options=request_options,
        )

    async def retrieve_event(
        self, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Event, RetrieveEventErrorBody]:
        """Retrieves an event object.

        Args:
            event_id: Unique identifier for the event.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Event],
            error_mapper=retrieve_event_error_mapper,
            request_options=request_options,
        )

    async def search_events(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        datetime_min: str | None = None,
        datetime_max: str | None = None,
        search: str | None = None,
        custom_data_key: str | None = None,
        custom_data_value: str | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[EventSearch200, SearchEventsErrorBody]:
        """Search for events you've previously created. Returns a search result object that contains an ``events``
        property that contains an array of up to ``page_size`` events. If no events match the query, the resulting array
        will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            datetime_min: Limits search results to events that *end after* this time, i.e. ``datetime_end >=
                datetime_min``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_min`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            datetime_max: Limits search results to events that *start before* this time, i.e. ``datetime_start =<
                datetime_max``. Timezones are not considered when doing this comparison, it simply compares the naive
                datetimes. If ``datetime_max`` is provided, then the default sorting is changed to ``datetime_start,
                asc``. Accepts datetimes in the following formats: * ``YYYY-MM-DD hh:mm:ss`` e.g. 2023-11-28 10:00:00 *
                ``YYYY-MM-DD hh:mm`` e.g. 2023-11-28 10:00 * ``YYYY-MM-DD`` e.g. 2023-11-28
            search: Search term that searches across an event's ``title``, ``internal_name``, ``description``, and
                ``location``. Searches are case-insensitive.
            custom_data_key: Limits search results to objects with a given key-value pair in the ``custom_data`` field.
                If ``custom_data_key`` is provided, then ``custom_data_value`` must also be provided.
            custom_data_value: Limits search results to objects with a given key-value pair in the ``custom_data``
                field. If ``custom_data_value`` is provided, then ``custom_data_key`` must also be provided.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The event property to sort by. Allowed values are ``created``, ``title``, ``calendar_id``, or
                ``datetime_start``. If ``sort_order`` is provided, then ``sort_by`` must also be provided. The default
                sorting is ``created, desc`` *unless* ``datetime_start`` or ``datetime_end`` is provided, in which case
                the default sorting is ``datetime_start, asc``.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[str] | None]("event_ids", event_ids, style="csv"),
                param[str | None]("datetime_min", datetime_min),
                param[str | None]("datetime_max", datetime_max),
                param[str | None]("search", search),
                param[str | None]("custom_data_key", custom_data_key),
                param[str | None]("custom_data_value", custom_data_value),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventEventsApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[EventSearch200],
            error_mapper=search_events_error_mapper,
            request_options=request_options,
        )

    async def update_event(
        self,
        event_id: str,
        body: EventInputUpdate | EventInputUpdateDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Event, UpdateEventErrorBody]:
        """Updates an event by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the event creation call.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/events/{event_id}"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventInputUpdate | EventInputUpdateDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Event],
            error_mapper=update_event_error_mapper,
            request_options=request_options,
        )
