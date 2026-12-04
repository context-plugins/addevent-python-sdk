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
from ..errors.create_calendar_error import CreateCalendarErrorBody, create_calendar_error_mapper
from ..errors.delete_calendar_error import DeleteCalendarErrorBody, delete_calendar_error_mapper
from ..errors.retrieve_calendar_error import RetrieveCalendarErrorBody, retrieve_calendar_error_mapper
from ..errors.search_calendars_error import SearchCalendarsErrorBody, search_calendars_error_mapper
from ..errors.update_calendar_error import UpdateCalendarErrorBody, update_calendar_error_mapper
from ..models.calendar import Calendar
from ..models.calendar_input import CalendarInput, CalendarInputDict
from ..models.calendar_search200 import CalendarSearch200
from ..models.enums.sort_by_calendar_and_event_calendars_api import (
    SortByCalendarAndEventCalendarsApi,
    SortByCalendarAndEventCalendarsApiOrStr,
)
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..server.server import Server


class Calendars:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CalendarsWithRawResponse(client, server, auth)

    def create_calendar(
        self, body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Calendar:
        """Creates a new calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.create_calendar(body, request_options=request_options))

    def delete_calendar(self, calendar_id: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Permenantly deletes a calendar. It cannot be undone.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_calendar(calendar_id, request_options=request_options))

    def retrieve_calendar(self, calendar_id: str, *, request_options: RequestOptionsOrDict | None = None) -> Calendar:
        """Retrieves a calendar object.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_calendar(calendar_id, request_options=request_options))

    def search_calendars(
        self,
        *,
        calendar_ids: list[str] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CalendarSearch200:
        """Search for calendars you've previously created. Returns a search result object that contains a ``calendar``
        property that contains an array of up to ``page_size`` calendars. If no calendars match the query, the resulting
        array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar property to sort by. Allowed values are ``created``, or ``title``. If ``sort_order``
                is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchCalendars400 | RawError``."""
        return unwrap(
            self._with_raw_response.search_calendars(
                calendar_ids=calendar_ids,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def update_calendar(
        self,
        calendar_id: str,
        body: CalendarInput | CalendarInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Calendar:
        """Updates a calendar by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the calendar creation call.

        Args:
            calendar_id: Unique identifier for the calendar.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.update_calendar(calendar_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> CalendarsWithRawResponse:
        return self._with_raw_response


class AsyncCalendars:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCalendarsWithRawResponse(client, server, auth)

    async def create_calendar(
        self, body: CalendarInput | CalendarInputDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Calendar:
        """Creates a new calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(await self._with_raw_response.create_calendar(body, request_options=request_options))

    async def delete_calendar(
        self, calendar_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Permenantly deletes a calendar. It cannot be undone.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_calendar(calendar_id, request_options=request_options))

    async def retrieve_calendar(
        self, calendar_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Calendar:
        """Retrieves a calendar object.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.retrieve_calendar(calendar_id, request_options=request_options))

    async def search_calendars(
        self,
        *,
        calendar_ids: list[str] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CalendarSearch200:
        """Search for calendars you've previously created. Returns a search result object that contains a ``calendar``
        property that contains an array of up to ``page_size`` calendars. If no calendars match the query, the resulting
        array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar property to sort by. Allowed values are ``created``, or ``title``. If ``sort_order``
                is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchCalendars400 | RawError``."""
        return unwrap(
            await self._with_raw_response.search_calendars(
                calendar_ids=calendar_ids,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def update_calendar(
        self,
        calendar_id: str,
        body: CalendarInput | CalendarInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Calendar:
        """Updates a calendar by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the calendar creation call.

        Args:
            calendar_id: Unique identifier for the calendar.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(await self._with_raw_response.update_calendar(calendar_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCalendarsWithRawResponse:
        return self._with_raw_response


class CalendarsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_calendar(
        self, body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Calendar, CreateCalendarErrorBody]:
        """Creates a new calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/calendars"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarInput | CalendarInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Calendar],
            error_mapper=create_calendar_error_mapper,
            request_options=request_options,
        )

    def delete_calendar(
        self, calendar_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCalendarErrorBody]:
        """Permenantly deletes a calendar. It cannot be undone.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=delete_calendar_error_mapper,
            request_options=request_options,
        )

    def retrieve_calendar(
        self, calendar_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Calendar, RetrieveCalendarErrorBody]:
        """Retrieves a calendar object.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Calendar],
            error_mapper=retrieve_calendar_error_mapper,
            request_options=request_options,
        )

    def search_calendars(
        self,
        *,
        calendar_ids: list[str] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarSearch200, SearchCalendarsErrorBody]:
        """Search for calendars you've previously created. Returns a search result object that contains a ``calendar``
        property that contains an array of up to ``page_size`` calendars. If no calendars match the query, the resulting
        array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar property to sort by. Allowed values are ``created``, or ``title``. If ``sort_order``
                is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventCalendarsApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[CalendarSearch200],
            error_mapper=search_calendars_error_mapper,
            request_options=request_options,
        )

    def update_calendar(
        self,
        calendar_id: str,
        body: CalendarInput | CalendarInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Calendar, UpdateCalendarErrorBody]:
        """Updates a calendar by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the calendar creation call.

        Args:
            calendar_id: Unique identifier for the calendar.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarInput | CalendarInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Calendar],
            error_mapper=update_calendar_error_mapper,
            request_options=request_options,
        )


class AsyncCalendarsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_calendar(
        self, body: CalendarInput | CalendarInputDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Calendar, CreateCalendarErrorBody]:
        """Creates a new calendar.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/calendars"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarInput | CalendarInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Calendar],
            error_mapper=create_calendar_error_mapper,
            request_options=request_options,
        )

    async def delete_calendar(
        self, calendar_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCalendarErrorBody]:
        """Permenantly deletes a calendar. It cannot be undone.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=delete_calendar_error_mapper,
            request_options=request_options,
        )

    async def retrieve_calendar(
        self, calendar_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Calendar, RetrieveCalendarErrorBody]:
        """Retrieves a calendar object.

        Args:
            calendar_id: Unique identifier for the calendar.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Calendar],
            error_mapper=retrieve_calendar_error_mapper,
            request_options=request_options,
        )

    async def search_calendars(
        self,
        *,
        calendar_ids: list[str] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CalendarSearch200, SearchCalendarsErrorBody]:
        """Search for calendars you've previously created. Returns a search result object that contains a ``calendar``
        property that contains an array of up to ``page_size`` calendars. If no calendars match the query, the resulting
        array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The calendar property to sort by. Allowed values are ``created``, or ``title``. If ``sort_order``
                is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventCalendarsApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[CalendarSearch200],
            error_mapper=search_calendars_error_mapper,
            request_options=request_options,
        )

    async def update_calendar(
        self,
        calendar_id: str,
        body: CalendarInput | CalendarInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Calendar, UpdateCalendarErrorBody]:
        """Updates a calendar by setting the values of the parameters passed. Any parameters not provided will be left
        unchanged. This request accepts mostly the same properties as the calendar creation call.

        Args:
            calendar_id: Unique identifier for the calendar.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/calendars/{calendar_id}"),
            path_params=[param[str]("calendar_id", calendar_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CalendarInput | CalendarInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Calendar],
            error_mapper=update_calendar_error_mapper,
            request_options=request_options,
        )
