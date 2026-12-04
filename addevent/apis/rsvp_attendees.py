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
from ..errors.create_rsvp_attendee_error import CreateRsvpAttendeeErrorBody, create_rsvp_attendee_error_mapper
from ..errors.delete_rsvp_attendee_error import DeleteRsvpAttendeeErrorBody, delete_rsvp_attendee_error_mapper
from ..errors.retrieve_rsvp_attendee_error import RetrieveRsvpAttendeeErrorBody, retrieve_rsvp_attendee_error_mapper
from ..errors.search_rsvp_attendees_error import SearchRsvpAttendeesErrorBody, search_rsvp_attendees_error_mapper
from ..errors.update_rsvp_attendee_error import UpdateRsvpAttendeeErrorBody, update_rsvp_attendee_error_mapper
from ..models.attendee import Attendee
from ..models.attendee_input import AttendeeInput, AttendeeInputDict
from ..models.attendee_search200 import AttendeeSearch200
from ..models.enums.attending_search_rsvp_attendees import AttendingSearchRsvpAttendeesOrStr
from ..models.enums.sort_by_calendar_and_event_rsvp_attendees_api import (
    SortByCalendarAndEventRsvpAttendeesApi,
    SortByCalendarAndEventRsvpAttendeesApiOrStr,
)
from ..models.enums.sort_order import SortOrder, SortOrderOrStr
from ..server.server import Server


class RsvpAttendees:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RsvpAttendeesWithRawResponse(client, server, auth)

    def create_rsvp_attendee(
        self,
        event_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Attendee:
        """Creates a new RSVP attendee on an existing event.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.create_rsvp_attendee(event_id, body, request_options=request_options))

    def delete_rsvp_attendee(self, attendee_id: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Permenantly deletes an RSVP attendee. It cannot be undone.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rsvp_attendee(attendee_id, request_options=request_options))

    def retrieve_rsvp_attendee(
        self, attendee_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Attendee:
        """Retrieves an RSVP attendee object.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retrieve_rsvp_attendee(attendee_id, request_options=request_options))

    def search_rsvp_attendees(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AttendeeSearch200:
        """Search for RSVP attendees that have been previously created. Returns a search result object that contains an
        ``rsvps`` property that contains an array of up to ``page_size`` RSVP attendees. If no RSVP attendees match the
        query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            attending: Only return attendees that RSVP'd with a specific response. Allowed values are ``going``,
                ``maybe``, ``not-going``.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The RSVP attendee property to sort by. Allowed values are ``created``, ``email``, ``event_id``, or
                ``attending``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchRsvpAttendees400 | RawError``."""
        return unwrap(
            self._with_raw_response.search_rsvp_attendees(
                calendar_ids=calendar_ids,
                event_ids=event_ids,
                attending=attending,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    def update_rsvp_attendee(
        self,
        attendee_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Attendee:
        """Updates an RSVP attendee by setting the values of the parameters passed. Any parameters not provided will be
        left unchanged. This request accepts mostly the same properties as the RSVP attendee creation call.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(self._with_raw_response.update_rsvp_attendee(attendee_id, body, request_options=request_options))

    @property
    def with_raw_response(self) -> RsvpAttendeesWithRawResponse:
        return self._with_raw_response


class AsyncRsvpAttendees:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRsvpAttendeesWithRawResponse(client, server, auth)

    async def create_rsvp_attendee(
        self,
        event_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Attendee:
        """Creates a new RSVP attendee on an existing event.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(
            await self._with_raw_response.create_rsvp_attendee(event_id, body, request_options=request_options)
        )

    async def delete_rsvp_attendee(
        self, attendee_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Permenantly deletes an RSVP attendee. It cannot be undone.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Deleted successfully

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rsvp_attendee(attendee_id, request_options=request_options))

    async def retrieve_rsvp_attendee(
        self, attendee_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Attendee:
        """Retrieves an RSVP attendee object.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Not found ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.retrieve_rsvp_attendee(attendee_id, request_options=request_options)
        )

    async def search_rsvp_attendees(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AttendeeSearch200:
        """Search for RSVP attendees that have been previously created. Returns a search result object that contains an
        ``rsvps`` property that contains an array of up to ``page_size`` RSVP attendees. If no RSVP attendees match the
        query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            attending: Only return attendees that RSVP'd with a specific response. Allowed values are ``going``,
                ``maybe``, ``not-going``.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The RSVP attendee property to sort by. Allowed values are ``created``, ``email``, ``event_id``, or
                ``attending``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersSearchRsvpAttendees400 | RawError``."""
        return unwrap(
            await self._with_raw_response.search_rsvp_attendees(
                calendar_ids=calendar_ids,
                event_ids=event_ids,
                attending=attending,
                page=page,
                page_size=page_size,
                sort_by=sort_by,
                sort_order=sort_order,
                request_options=request_options,
            ),
        )

    async def update_rsvp_attendee(
        self,
        attendee_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Attendee:
        """Updates an RSVP attendee by setting the values of the parameters passed. Any parameters not provided will be
        left unchanged. This request accepts mostly the same properties as the RSVP attendee creation call.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request Not found ``error`` is ``InvalidRequestBodyModel400 | RawError``."""
        return unwrap(
            await self._with_raw_response.update_rsvp_attendee(attendee_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRsvpAttendeesWithRawResponse:
        return self._with_raw_response


class RsvpAttendeesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rsvp_attendee(
        self,
        event_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Attendee, CreateRsvpAttendeeErrorBody]:
        """Creates a new RSVP attendee on an existing event.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/rsvps"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttendeeInput | AttendeeInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Attendee],
            error_mapper=create_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    def delete_rsvp_attendee(
        self, attendee_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRsvpAttendeeErrorBody]:
        """Permenantly deletes an RSVP attendee. It cannot be undone.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=delete_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    def retrieve_rsvp_attendee(
        self, attendee_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Attendee, RetrieveRsvpAttendeeErrorBody]:
        """Retrieves an RSVP attendee object.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Attendee],
            error_mapper=retrieve_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    def search_rsvp_attendees(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AttendeeSearch200, SearchRsvpAttendeesErrorBody]:
        """Search for RSVP attendees that have been previously created. Returns a search result object that contains an
        ``rsvps`` property that contains an array of up to ``page_size`` RSVP attendees. If no RSVP attendees match the
        query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            attending: Only return attendees that RSVP'd with a specific response. Allowed values are ``going``,
                ``maybe``, ``not-going``.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The RSVP attendee property to sort by. Allowed values are ``created``, ``email``, ``event_id``, or
                ``attending``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rsvps"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[str] | None]("event_ids", event_ids, style="csv"),
                param[list[AttendingSearchRsvpAttendeesOrStr] | None]("attending", attending),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventRsvpAttendeesApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[AttendeeSearch200],
            error_mapper=search_rsvp_attendees_error_mapper,
            request_options=request_options,
        )

    def update_rsvp_attendee(
        self,
        attendee_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Attendee, UpdateRsvpAttendeeErrorBody]:
        """Updates an RSVP attendee by setting the values of the parameters passed. Any parameters not provided will be
        left unchanged. This request accepts mostly the same properties as the RSVP attendee creation call.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttendeeInput | AttendeeInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Attendee],
            error_mapper=update_rsvp_attendee_error_mapper,
            request_options=request_options,
        )


class AsyncRsvpAttendeesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rsvp_attendee(
        self,
        event_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Attendee, CreateRsvpAttendeeErrorBody]:
        """Creates a new RSVP attendee on an existing event.

        Args:
            event_id: Unique identifier for the event.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/events/{event_id}/rsvps"),
            path_params=[param[str]("event_id", event_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttendeeInput | AttendeeInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Attendee],
            error_mapper=create_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    async def delete_rsvp_attendee(
        self, attendee_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRsvpAttendeeErrorBody]:
        """Permenantly deletes an RSVP attendee. It cannot be undone.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=delete_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    async def retrieve_rsvp_attendee(
        self, attendee_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Attendee, RetrieveRsvpAttendeeErrorBody]:
        """Retrieves an RSVP attendee object.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Attendee],
            error_mapper=retrieve_rsvp_attendee_error_mapper,
            request_options=request_options,
        )

    async def search_rsvp_attendees(
        self,
        *,
        calendar_ids: list[str] | None = None,
        event_ids: list[str] | None = None,
        attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None,
        page: int | None = 1,
        page_size: int | None = 10,
        sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED,
        sort_order: SortOrderOrStr | None = SortOrder.DESC,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AttendeeSearch200, SearchRsvpAttendeesErrorBody]:
        """Search for RSVP attendees that have been previously created. Returns a search result object that contains an
        ``rsvps`` property that contains an array of up to ``page_size`` RSVP attendees. If no RSVP attendees match the
        query, the resulting array will be empty.

        Args:
            calendar_ids: Comma-separated list of calendar IDs. Limits search results to those specific calendars.
            event_ids: Comma-separated list of event IDs. Limits search results to those specific events.
            attending: Only return attendees that RSVP'd with a specific response. Allowed values are ``going``,
                ``maybe``, ``not-going``.
            page: Page number of the search results. The first page of results is ``page=1``.
            page_size: A limit on the number of objects to be returned. ``page_size`` must be between 1 and 20, and the
                default is 10.
            sort_by: The RSVP attendee property to sort by. Allowed values are ``created``, ``email``, ``event_id``, or
                ``attending``. If ``sort_order`` is provided, then ``sort_by`` must also be provided.
            sort_order: The order of the returned search results, sorted by the property specified in ``sort_by``.
                Allowed values are ``asc`` or ``desc``. If ``sort_order`` is provided, then ``sort_by`` must also be
                provided.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/rsvps"),
            query_params=[
                param[list[str] | None]("calendar_ids", calendar_ids, style="csv"),
                param[list[str] | None]("event_ids", event_ids, style="csv"),
                param[list[AttendingSearchRsvpAttendeesOrStr] | None]("attending", attending),
                param[int | None]("page", page),
                param[int | None]("page_size", page_size),
                param[SortByCalendarAndEventRsvpAttendeesApiOrStr | None]("sort_by", sort_by),
                param[SortOrderOrStr | None]("sort_order", sort_order),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[AttendeeSearch200],
            error_mapper=search_rsvp_attendees_error_mapper,
            request_options=request_options,
        )

    async def update_rsvp_attendee(
        self,
        attendee_id: str,
        body: AttendeeInput | AttendeeInputDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Attendee, UpdateRsvpAttendeeErrorBody]:
        """Updates an RSVP attendee by setting the values of the parameters passed. Any parameters not provided will be
        left unchanged. This request accepts mostly the same properties as the RSVP attendee creation call.

        Args:
            attendee_id: Unique identifier for the RSVP attendee.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/rsvps/{attendee_id}"),
            path_params=[param[str]("attendee_id", attendee_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AttendeeInput | AttendeeInputDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Attendee],
            error_mapper=update_rsvp_attendee_error_mapper,
            request_options=request_options,
        )
