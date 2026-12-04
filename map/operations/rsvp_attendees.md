<!-- Generated file — do not edit; regenerated with the SDK. -->

# RsvpAttendees — operations

Accessor: `client.rsvp_attendees` · Source: `addevent/apis/rsvp_attendees.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rsvp_attendees.create_rsvp_attendee

- **Route**: `POST /events/{event_id}/rsvps`
- **Auth**: `bearer_auth`
- **Signature**: `def create_rsvp_attendee(event_id: str, body: AttendeeInput | AttendeeInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_id`, `body`
- **Params**: `event_id` — path · `body` — JSON body
- **Returns (parsed)**: `Attendee`
- **Returns (raw)**: `ApiResult[Attendee, CreateRsvpAttendeeErrorBody]`
- **Error**: `CreateRsvpAttendeeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttendeeInput` | `addevent/models/attendee_input.py` |
| `AttendeeInputDict` | `addevent/models/attendee_input.py` |
| `Attendee` | `addevent/models/attendee.py` |
| `CreateRsvpAttendeeErrorBody` | `addevent/errors/create_rsvp_attendee_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

### client.rsvp_attendees.delete_rsvp_attendee

- **Route**: `DELETE /rsvps/{attendee_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_rsvp_attendee(attendee_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attendee_id`
- **Params**: `attendee_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRsvpAttendeeErrorBody]`
- **Error**: `DeleteRsvpAttendeeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRsvpAttendeeErrorBody` | `addevent/errors/delete_rsvp_attendee_error.py` |

### client.rsvp_attendees.retrieve_rsvp_attendee

- **Route**: `GET /rsvps/{attendee_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def retrieve_rsvp_attendee(attendee_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attendee_id`
- **Params**: `attendee_id` — path
- **Returns (parsed)**: `Attendee`
- **Returns (raw)**: `ApiResult[Attendee, RetrieveRsvpAttendeeErrorBody]`
- **Error**: `RetrieveRsvpAttendeeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `Attendee` | `addevent/models/attendee.py` |
| `RetrieveRsvpAttendeeErrorBody` | `addevent/errors/retrieve_rsvp_attendee_error.py` |

### client.rsvp_attendees.search_rsvp_attendees

- **Route**: `GET /rsvps`
- **Auth**: `bearer_auth`
- **Signature**: `def search_rsvp_attendees(*, calendar_ids: list[str] | None = None, event_ids: list[str] | None = None, attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `calendar_ids` — query (comma-separated) · `event_ids` — query (comma-separated) · `attending` — query · `page` — query · `page_size` — query · `sort_by` — query · `sort_order` — query
- **Returns (parsed)**: `AttendeeSearch200`
- **Returns (raw)**: `ApiResult[AttendeeSearch200, SearchRsvpAttendeesErrorBody]`
- **Error**: `SearchRsvpAttendeesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersSearchRsvpAttendees400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `AttendingSearchRsvpAttendeesOrStr` | `addevent/models/enums/attending_search_rsvp_attendees.py` |
| `SortByCalendarAndEventRsvpAttendeesApiOrStr` | `addevent/models/enums/sort_by_calendar_and_event_rsvp_attendees_api.py` |
| `SortOrderOrStr` | `addevent/models/enums/sort_order.py` |
| `AttendeeSearch200` | `addevent/models/attendee_search200.py` |
| `SearchRsvpAttendeesErrorBody` | `addevent/errors/search_rsvp_attendees_error.py` |
| `InvalidQueryParametersSearchRsvpAttendees400` | `addevent/models/invalid_query_parameters_search_rsvp_attendees400.py` |

### client.rsvp_attendees.update_rsvp_attendee

- **Route**: `PATCH /rsvps/{attendee_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def update_rsvp_attendee(attendee_id: str, body: AttendeeInput | AttendeeInputDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `attendee_id`, `body`
- **Params**: `attendee_id` — path · `body` — JSON body
- **Returns (parsed)**: `Attendee`
- **Returns (raw)**: `ApiResult[Attendee, UpdateRsvpAttendeeErrorBody]`
- **Error**: `UpdateRsvpAttendeeErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestBodyModel400` [400] · `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `AttendeeInput` | `addevent/models/attendee_input.py` |
| `AttendeeInputDict` | `addevent/models/attendee_input.py` |
| `Attendee` | `addevent/models/attendee.py` |
| `UpdateRsvpAttendeeErrorBody` | `addevent/errors/update_rsvp_attendee_error.py` |
| `InvalidRequestBodyModel400` | `addevent/models/invalid_request_body_model400.py` |

