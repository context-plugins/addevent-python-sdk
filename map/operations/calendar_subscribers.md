<!-- Generated file — do not edit; regenerated with the SDK. -->

# CalendarSubscribers — operations

Accessor: `client.calendar_subscribers` · Source: `addevent/apis/calendar_subscribers.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calendar_subscribers.delete_calendar_subscriber

- **Route**: `DELETE /subscribers/{subscriber_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def delete_calendar_subscriber(subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscriber_id`
- **Params**: `subscriber_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCalendarSubscriberErrorBody]`
- **Error**: `DeleteCalendarSubscriberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCalendarSubscriberErrorBody` | `addevent/errors/delete_calendar_subscriber_error.py` |

### client.calendar_subscribers.retrieve_calendar_subscriber

- **Route**: `GET /subscribers/{subscriber_id}`
- **Auth**: `bearer_auth`
- **Signature**: `def retrieve_calendar_subscriber(subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscriber_id`
- **Params**: `subscriber_id` — path
- **Returns (parsed)**: `Subscriber`
- **Returns (raw)**: `ApiResult[Subscriber, RetrieveCalendarSubscriberErrorBody]`
- **Error**: `RetrieveCalendarSubscriberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `Subscriber` | `addevent/models/subscriber.py` |
| `RetrieveCalendarSubscriberErrorBody` | `addevent/errors/retrieve_calendar_subscriber_error.py` |

### client.calendar_subscribers.search_calendar_subscribers

- **Route**: `GET /subscribers`
- **Auth**: `bearer_auth`
- **Signature**: `def search_calendar_subscribers(*, calendar_ids: list[str] | None = None, status: list[StatusOrStr] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByOrStr | None = SortBy.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `calendar_ids` — query (comma-separated) · `status` — query · `page` — query · `page_size` — query · `sort_by` — query · `sort_order` — query
- **Returns (parsed)**: `SubscriberSearch200`
- **Returns (raw)**: `ApiResult[SubscriberSearch200, SearchCalendarSubscribersErrorBody]`
- **Error**: `SearchCalendarSubscribersErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersSearchCalendarSubscribers400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOrStr` | `addevent/models/enums/status.py` |
| `SortByOrStr` | `addevent/models/enums/sort_by.py` |
| `SortOrderOrStr` | `addevent/models/enums/sort_order.py` |
| `SubscriberSearch200` | `addevent/models/subscriber_search200.py` |
| `SearchCalendarSubscribersErrorBody` | `addevent/errors/search_calendar_subscribers_error.py` |
| `InvalidQueryParametersSearchCalendarSubscribers400` | `addevent/models/invalid_query_parameters_search_calendar_subscribers400.py` |

