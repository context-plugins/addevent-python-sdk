<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `addevent/apis/events.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.create_event

- **Route**: `POST /events`
- **Auth**: `bearer_auth`
- **Signature**: `def create_event(body: EventInput | EventInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Event`
- **Returns (raw)**: `ApiResult[Event, CreateEventErrorBody]`
- **Error**: `CreateEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventInput` | `addevent/models/event_input.py` |
| `EventInputDict` | `addevent/models/event_input.py` |
| `Event` | `addevent/models/event.py` |
| `CreateEventErrorBody` | `addevent/errors/create_event_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

### client.events.delete_event

- **Route**: `DELETE /events/{event_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventErrorBody]`
- **Error**: `DeleteEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteEventErrorBody` | `addevent/errors/delete_event_error.py` |

### client.events.retrieve_event

- **Route**: `GET /events/{event_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def retrieve_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`
- **Params**: `event_id` — path
- **Returns (parsed)**: `Event`
- **Returns (raw)**: `ApiResult[Event, RetrieveEventErrorBody]`
- **Error**: `RetrieveEventErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `Event` | `addevent/models/event.py` |
| `RetrieveEventErrorBody` | `addevent/errors/retrieve_event_error.py` |

### client.events.search_events

- **Route**: `GET /events`
- **Auth**: `bearer_auth`
- **Signature**: `def search_events(*, calendar_ids: list[str] | None = None, event_ids: list[str] | None = None, datetime_min: str | None = None, datetime_max: str | None = None, search: str | None = None, custom_data_key: str | None = None, custom_data_value: str | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `calendar_ids` — query (comma-separated) · `event_ids` — query (comma-separated) · `datetime_min` — query · `datetime_max` — query · `search` — query · `custom_data_key` — query · `custom_data_value` — query · `page` — query · `page_size` — query · `sort_by` — query · `sort_order` — query
- **Returns (parsed)**: `EventSearch200`
- **Returns (raw)**: `ApiResult[EventSearch200, SearchEventsErrorBody]`
- **Error**: `SearchEventsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersSearchEvents400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortByCalendarAndEventEventsApiOrStr` | `addevent/models/enums/sort_by_calendar_and_event_events_api.py` |
| `SortOrderOrStr` | `addevent/models/enums/sort_order.py` |
| `EventSearch200` | `addevent/models/event_search200.py` |
| `SearchEventsErrorBody` | `addevent/errors/search_events_error.py` |
| `InvalidQueryParametersSearchEvents400` | `addevent/models/invalid_query_parameters_search_events400.py` |

### client.events.update_event

- **Route**: `PATCH /events/{event_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def update_event(event_id: str, body: EventInputUpdate | EventInputUpdateDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `body`
- **Params**: `event_id` — path · `body` — JSON body
- **Returns (parsed)**: `Event`
- **Returns (raw)**: `ApiResult[Event, UpdateEventErrorBody]`
- **Error**: `UpdateEventErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `EventInputUpdate` | `addevent/models/event_input_update.py` |
| `EventInputUpdateDict` | `addevent/models/event_input_update.py` |
| `Event` | `addevent/models/event.py` |
| `UpdateEventErrorBody` | `addevent/errors/update_event_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

