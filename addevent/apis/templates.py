from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.list_calendar_templates_error import ListCalendarTemplatesErrorBody, list_calendar_templates_error_mapper
from ..errors.list_event_templates_error import ListEventTemplatesErrorBody, list_event_templates_error_mapper
from ..models.enums.type import Type, TypeOrStr
from ..models.enums.type_list_event_templates import TypeListEventTemplates, TypeListEventTemplatesOrStr
from ..models.rsvp_form import RsvpForm
from ..models.template import Template
from ..server.server import Server


class Templates:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TemplatesWithRawResponse(client, server, auth)

    def list_calendar_templates(
        self, *, type_: TypeOrStr | None = Type.CALENDAR_LANDING, request_options: RequestOptionsOrDict | None = None
    ) -> list[Template]:
        """Returns a list of your calendar landing page *or* embeddable calendar templates. The templates are returned
        sorted by creation date, with the most recent templates appearing first.

        Args:
            type_: The type of calendar template to return. Allowed values are ``calendar-landing`` or
                ``embeddable-calendar``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersModel400 | RawError``."""
        return unwrap(self._with_raw_response.list_calendar_templates(type_=type_, request_options=request_options))

    def list_event_templates(
        self,
        *,
        type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[Template]:
        """Returns a list of your event landing page templates. The templates are returned sorted by creation date, with
        the most recent templates appearing first.

        Args:
            type_: The type of event template to return. The only allowed value is ``event-landing``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersModel400 | RawError``."""
        return unwrap(self._with_raw_response.list_event_templates(type_=type_, request_options=request_options))

    def list_rsvp_forms(self, *, request_options: RequestOptionsOrDict | None = None) -> list[RsvpForm]:
        """Returns a list of your RSVP forms. The RSVP forms are returned sorted by creation date, with the most recent
        forms appearing first.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rsvp_forms(request_options=request_options))

    @property
    def with_raw_response(self) -> TemplatesWithRawResponse:
        return self._with_raw_response


class AsyncTemplates:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTemplatesWithRawResponse(client, server, auth)

    async def list_calendar_templates(
        self,
        *,
        type_: TypeOrStr | None = Type.CALENDAR_LANDING,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[Template]:
        """Returns a list of your calendar landing page *or* embeddable calendar templates. The templates are returned
        sorted by creation date, with the most recent templates appearing first.

        Args:
            type_: The type of calendar template to return. Allowed values are ``calendar-landing`` or
                ``embeddable-calendar``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersModel400 | RawError``."""
        return unwrap(
            await self._with_raw_response.list_calendar_templates(type_=type_, request_options=request_options)
        )

    async def list_event_templates(
        self,
        *,
        type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[Template]:
        """Returns a list of your event landing page templates. The templates are returned sorted by creation date, with
        the most recent templates appearing first.

        Args:
            type_: The type of event template to return. The only allowed value is ``event-landing``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: Bad request ``error`` is ``InvalidQueryParametersModel400 | RawError``."""
        return unwrap(await self._with_raw_response.list_event_templates(type_=type_, request_options=request_options))

    async def list_rsvp_forms(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> list[RsvpForm]:
        """Returns a list of your RSVP forms. The RSVP forms are returned sorted by creation date, with the most recent
        forms appearing first.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ok

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rsvp_forms(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTemplatesWithRawResponse:
        return self._with_raw_response


class TemplatesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_calendar_templates(
        self, *, type_: TypeOrStr | None = Type.CALENDAR_LANDING, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Template], ListCalendarTemplatesErrorBody]:
        """Returns a list of your calendar landing page *or* embeddable calendar templates. The templates are returned
        sorted by creation date, with the most recent templates appearing first.

        Args:
            type_: The type of calendar template to return. Allowed values are ``calendar-landing`` or
                ``embeddable-calendar``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/templates"),
            query_params=[param[TypeOrStr | None]("type", type_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[list[Template]],
            error_mapper=list_calendar_templates_error_mapper,
            request_options=request_options,
        )

    def list_event_templates(
        self,
        *,
        type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[Template], ListEventTemplatesErrorBody]:
        """Returns a list of your event landing page templates. The templates are returned sorted by creation date, with
        the most recent templates appearing first.

        Args:
            type_: The type of event template to return. The only allowed value is ``event-landing``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/templates"),
            query_params=[param[TypeListEventTemplatesOrStr | None]("type", type_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[list[Template]],
            error_mapper=list_event_templates_error_mapper,
            request_options=request_options,
        )

    def list_rsvp_forms(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[RsvpForm], RawError]:
        """Returns a list of your RSVP forms. The RSVP forms are returned sorted by creation date, with the most recent
        forms appearing first.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/rsvp-forms"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[list[RsvpForm]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTemplatesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_calendar_templates(
        self,
        *,
        type_: TypeOrStr | None = Type.CALENDAR_LANDING,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[Template], ListCalendarTemplatesErrorBody]:
        """Returns a list of your calendar landing page *or* embeddable calendar templates. The templates are returned
        sorted by creation date, with the most recent templates appearing first.

        Args:
            type_: The type of calendar template to return. Allowed values are ``calendar-landing`` or
                ``embeddable-calendar``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/calendars/templates"),
            query_params=[param[TypeOrStr | None]("type", type_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[list[Template]],
            error_mapper=list_calendar_templates_error_mapper,
            request_options=request_options,
        )

    async def list_event_templates(
        self,
        *,
        type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[Template], ListEventTemplatesErrorBody]:
        """Returns a list of your event landing page templates. The templates are returned sorted by creation date, with
        the most recent templates appearing first.

        Args:
            type_: The type of event template to return. The only allowed value is ``event-landing``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/templates"),
            query_params=[param[TypeListEventTemplatesOrStr | None]("type", type_)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[list[Template]],
            error_mapper=list_event_templates_error_mapper,
            request_options=request_options,
        )

    async def list_rsvp_forms(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[RsvpForm], RawError]:
        """Returns a list of your RSVP forms. The RSVP forms are returned sorted by creation date, with the most recent
        forms appearing first.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/events/rsvp-forms"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[list[RsvpForm]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
