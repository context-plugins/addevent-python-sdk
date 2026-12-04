<!-- Generated file — do not edit; regenerated with the SDK. -->

# Calendars — operations

Accessor: `client.calendars` · Source: `addevent/apis/calendars.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calendars.create_calendar

- **Route**: `POST /calendars`
- **Auth**: `bearer_auth`
- **Signature**: `def create_calendar(body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Calendar`
- **Returns (raw)**: `ApiResult[Calendar, CreateCalendarErrorBody]`
- **Error**: `CreateCalendarErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CalendarInput` | `addevent/models/calendar_input.py` |
| `CalendarInputDict` | `addevent/models/calendar_input.py` |
| `Calendar` | `addevent/models/calendar.py` |
| `CreateCalendarErrorBody` | `addevent/errors/create_calendar_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

### client.calendars.delete_calendar

- **Route**: `DELETE /calendars/{calendar_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_calendar(calendar_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calendar_id`
- **Params**: `calendar_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCalendarErrorBody]`
- **Error**: `DeleteCalendarErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCalendarErrorBody` | `addevent/errors/delete_calendar_error.py` |

### client.calendars.retrieve_calendar

- **Route**: `GET /calendars/{calendar_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def retrieve_calendar(calendar_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calendar_id`
- **Params**: `calendar_id` — path
- **Returns (parsed)**: `Calendar`
- **Returns (raw)**: `ApiResult[Calendar, RetrieveCalendarErrorBody]`
- **Error**: `RetrieveCalendarErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `Calendar` | `addevent/models/calendar.py` |
| `RetrieveCalendarErrorBody` | `addevent/errors/retrieve_calendar_error.py` |

### client.calendars.search_calendars

- **Route**: `GET /calendars`
- **Auth**: `bearer_auth`
- **Signature**: `def search_calendars(*, calendar_ids: list[str] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `calendar_ids` — query (comma-separated) · `page` — query · `page_size` — query · `sort_by` — query · `sort_order` — query
- **Returns (parsed)**: `CalendarSearch200`
- **Returns (raw)**: `ApiResult[CalendarSearch200, SearchCalendarsErrorBody]`
- **Error**: `SearchCalendarsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersSearchCalendars400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByCalendarAndEventCalendarsApiOrStr` | `addevent/models/enums/sort_by_calendar_and_event_calendars_api.py` |
| `SortOrderOrStr` | `addevent/models/enums/sort_order.py` |
| `CalendarSearch200` | `addevent/models/calendar_search200.py` |
| `SearchCalendarsErrorBody` | `addevent/errors/search_calendars_error.py` |
| `InvalidQueryParametersSearchCalendars400` | `addevent/models/invalid_query_parameters_search_calendars400.py` |

### client.calendars.update_calendar

- **Route**: `PATCH /calendars/{calendar_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def update_calendar(calendar_id: str, body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `calendar_id`, `body`
- **Params**: `calendar_id` — path · `body` — JSON body
- **Returns (parsed)**: `Calendar`
- **Returns (raw)**: `ApiResult[Calendar, UpdateCalendarErrorBody]`
- **Error**: `UpdateCalendarErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `CalendarInput` | `addevent/models/calendar_input.py` |
| `CalendarInputDict` | `addevent/models/calendar_input.py` |
| `Calendar` | `addevent/models/calendar.py` |
| `UpdateCalendarErrorBody` | `addevent/errors/update_calendar_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

