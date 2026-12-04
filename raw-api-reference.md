# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AddeventClient](addevent/client.py)

## CalendarSubscribers

> Source: [CalendarSubscribers](addevent/apis/calendar_subscribers.py)

<details>
<summary><code>def delete_calendar_subscriber(subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCalendarSubscriberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permenantly deletes a calendar subscriber. It cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendar_subscribers.with_raw_response.delete_calendar_subscriber("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCalendarSubscriberErrorBody
```

**Async**

```python
result = await async_client.calendar_subscribers.with_raw_response.delete_calendar_subscriber("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCalendarSubscriberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscriber_id</code> | <code>str</code> | Unique identifier for the calendar subscriber. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;None, [DeleteCalendarSubscriberErrorBody](addevent/errors/delete_calendar_subscriber_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCalendarSubscriberErrorBody](addevent/errors/delete_calendar_subscriber_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_calendar_subscriber(subscriber_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Subscriber, RetrieveCalendarSubscriberErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a calendar subscriber object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendar_subscribers.with_raw_response.retrieve_calendar_subscriber("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Subscriber
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveCalendarSubscriberErrorBody
```

**Async**

```python
result = await async_client.calendar_subscribers.with_raw_response.retrieve_calendar_subscriber("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Subscriber
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveCalendarSubscriberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscriber_id</code> | <code>str</code> | Unique identifier for the calendar subscriber. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Subscriber](addevent/models/subscriber.py), [RetrieveCalendarSubscriberErrorBody](addevent/errors/retrieve_calendar_subscriber_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Subscriber](addevent/models/subscriber.py)</code> -- Ok

**On `Failure`**: `error` is <code>[RetrieveCalendarSubscriberErrorBody](addevent/errors/retrieve_calendar_subscriber_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_calendar_subscribers(*, calendar_ids: list[str] | None = None, status: list[StatusOrStr] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByOrStr | None = SortBy.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SubscriberSearch200, SearchCalendarSubscribersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for calendar subscribers that have been previously created. Returns a search result object that contains a `subscribers` property that contains an array of up to `page_size` calendar subscribers. If no calendar subscribers match the query, the resulting array will be empty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendar_subscribers.with_raw_response.search_calendar_subscribers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriberSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCalendarSubscribersErrorBody
```

**Async**

```python
result = await async_client.calendar_subscribers.with_raw_response.search_calendar_subscribers()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SubscriberSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCalendarSubscribersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of calendar IDs. Limits search results to those specific calendars.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>list&#91;[StatusOrStr](addevent/models/enums/status.py)&#93; \| None</code> | Only return subscribers with a specific status. Allowed values are:<br><br>* `active`: The calendar subscriber's feed has synced in the last 30 days.<br>* `inactive`: The calendar subscriber's feed has not synced in the last 30 days.<br>* `blocked`: The calendar subscriber has been blocked by the calendar owner. The calendar subscriber's feed will not show any events.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number of the search results. The first page of results is `page=1`.<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | A limit on the number of objects to be returned. `page_size` must be between 1 and 20, and the default is 10.<br>**Default**: <code>10</code> |
| <code>sort_by</code> | <code>[SortByOrStr](addevent/models/enums/sort_by.py) \| None</code> | The calendar subscriber property to sort by. Allowed values are `created`, `synced`, or `calendar_id`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortBy.CREATED</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](addevent/models/enums/sort_order.py) \| None</code> | The order of the returned search results, sorted by the property specified in `sort_by`. Allowed values are `asc` or `desc`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[SubscriberSearch200](addevent/models/subscriber_search200.py), [SearchCalendarSubscribersErrorBody](addevent/errors/search_calendar_subscribers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SubscriberSearch200](addevent/models/subscriber_search200.py)</code> -- Ok

**On `Failure`**: `error` is <code>[SearchCalendarSubscribersErrorBody](addevent/errors/search_calendar_subscribers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersSearchCalendarSubscribers400](addevent/models/invalid_query_parameters_search_calendar_subscribers400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Calendars

> Source: [Calendars](addevent/apis/calendars.py)

<details>
<summary><code>def create_calendar(body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Calendar, CreateCalendarErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new calendar.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendars.with_raw_response.create_calendar(CalendarInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCalendarErrorBody
```

**Async**

```python
result = await async_client.calendars.with_raw_response.create_calendar(CalendarInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCalendarErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CalendarInput](addevent/models/calendar_input.py) \| [CalendarInputDict](addevent/models/calendar_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Calendar](addevent/models/calendar.py), [CreateCalendarErrorBody](addevent/errors/create_calendar_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Calendar](addevent/models/calendar.py)</code> -- Ok

**On `Failure`**: `error` is <code>[CreateCalendarErrorBody](addevent/errors/create_calendar_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_calendar(calendar_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCalendarErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permenantly deletes a calendar. It cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendars.with_raw_response.delete_calendar("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCalendarErrorBody
```

**Async**

```python
result = await async_client.calendars.with_raw_response.delete_calendar("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCalendarErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_id</code> | <code>str</code> | Unique identifier for the calendar. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;None, [DeleteCalendarErrorBody](addevent/errors/delete_calendar_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCalendarErrorBody](addevent/errors/delete_calendar_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_calendar(calendar_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Calendar, RetrieveCalendarErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a calendar object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendars.with_raw_response.retrieve_calendar("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveCalendarErrorBody
```

**Async**

```python
result = await async_client.calendars.with_raw_response.retrieve_calendar("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveCalendarErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_id</code> | <code>str</code> | Unique identifier for the calendar. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Calendar](addevent/models/calendar.py), [RetrieveCalendarErrorBody](addevent/errors/retrieve_calendar_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Calendar](addevent/models/calendar.py)</code> -- Ok

**On `Failure`**: `error` is <code>[RetrieveCalendarErrorBody](addevent/errors/retrieve_calendar_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_calendars(*, calendar_ids: list[str] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventCalendarsApiOrStr | None = SortByCalendarAndEventCalendarsApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CalendarSearch200, SearchCalendarsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for calendars you've previously created. Returns a search result object that contains a `calendar` property that contains an array of up to `page_size` calendars. If no calendars match the query, the resulting array will be empty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendars.with_raw_response.search_calendars()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalendarSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCalendarsErrorBody
```

**Async**

```python
result = await async_client.calendars.with_raw_response.search_calendars()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CalendarSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchCalendarsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of calendar IDs. Limits search results to those specific calendars.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number of the search results. The first page of results is `page=1`.<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | A limit on the number of objects to be returned. `page_size` must be between 1 and 20, and the default is 10.<br>**Default**: <code>10</code> |
| <code>sort_by</code> | <code>[SortByCalendarAndEventCalendarsApiOrStr](addevent/models/enums/sort_by_calendar_and_event_calendars_api.py) \| None</code> | The calendar property to sort by. Allowed values are `created`, or `title`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortByCalendarAndEventCalendarsApi.CREATED</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](addevent/models/enums/sort_order.py) \| None</code> | The order of the returned search results, sorted by the property specified in `sort_by`. Allowed values are `asc` or `desc`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[CalendarSearch200](addevent/models/calendar_search200.py), [SearchCalendarsErrorBody](addevent/errors/search_calendars_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CalendarSearch200](addevent/models/calendar_search200.py)</code> -- Ok

**On `Failure`**: `error` is <code>[SearchCalendarsErrorBody](addevent/errors/search_calendars_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersSearchCalendars400](addevent/models/invalid_query_parameters_search_calendars400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_calendar(calendar_id: str, body: CalendarInput | CalendarInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Calendar, UpdateCalendarErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a calendar by setting the values of the parameters passed. Any parameters not provided will be left unchanged. This request accepts mostly the same properties as the calendar creation call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.calendars.with_raw_response.update_calendar("some example string", CalendarInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCalendarErrorBody
```

**Async**

```python
result = await async_client.calendars.with_raw_response.update_calendar("some example string", CalendarInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Calendar
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCalendarErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_id</code> | <code>str</code> | Unique identifier for the calendar. |
| <code>body</code> | <code>[CalendarInput](addevent/models/calendar_input.py) \| [CalendarInputDict](addevent/models/calendar_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Calendar](addevent/models/calendar.py), [UpdateCalendarErrorBody](addevent/errors/update_calendar_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Calendar](addevent/models/calendar.py)</code> -- Ok

**On `Failure`**: `error` is <code>[UpdateCalendarErrorBody](addevent/errors/update_calendar_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Events

> Source: [Events](addevent/apis/events.py)

<details>
<summary><code>def create_event(body: EventInput | EventInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Event, CreateEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new event on an existing calendar.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.create_event(
    EventInput(
        title="Event name",
        datetime_start="2024-06-01 10:00",
        datetime_end="2024-06-01 11:00",
        timezone="America/Los_Angeles",
        recurring_rule="FREQ=DAILY;COUNT=2",
        landing_page_template_id="default",
        rsvp_form_id="default",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.create_event(
    EventInput(
        title="Event name",
        datetime_start="2024-06-01 10:00",
        datetime_end="2024-06-01 11:00",
        timezone="America/Los_Angeles",
        recurring_rule="FREQ=DAILY;COUNT=2",
        landing_page_template_id="default",
        rsvp_form_id="default",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[EventInput](addevent/models/event_input.py) \| [EventInputDict](addevent/models/event_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Event](addevent/models/event.py), [CreateEventErrorBody](addevent/errors/create_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Event](addevent/models/event.py)</code> -- Ok

**On `Failure`**: `error` is <code>[CreateEventErrorBody](addevent/errors/create_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permenantly deletes an event. It cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.delete_event("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.delete_event("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | Unique identifier for the event. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;None, [DeleteEventErrorBody](addevent/errors/delete_event_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventErrorBody](addevent/errors/delete_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_event(event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Event, RetrieveEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an event object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.retrieve_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.retrieve_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | Unique identifier for the event. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Event](addevent/models/event.py), [RetrieveEventErrorBody](addevent/errors/retrieve_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Event](addevent/models/event.py)</code> -- Ok

**On `Failure`**: `error` is <code>[RetrieveEventErrorBody](addevent/errors/retrieve_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_events(*, calendar_ids: list[str] | None = None, event_ids: list[str] | None = None, datetime_min: str | None = None, datetime_max: str | None = None, search: str | None = None, custom_data_key: str | None = None, custom_data_value: str | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventEventsApiOrStr | None = SortByCalendarAndEventEventsApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventSearch200, SearchEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for events you've previously created. Returns a search result object that contains an `events` property that contains an array of up to `page_size` events. If no events match the query, the resulting array will be empty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.search_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchEventsErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.search_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of calendar IDs. Limits search results to those specific calendars.<br>**Default**: <code>None</code> |
| <code>event_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of event IDs. Limits search results to those specific events.<br>**Default**: <code>None</code> |
| <code>datetime_min</code> | <code>str \| None</code> | Limits search results to events that *end after* this time, i.e. `datetime_end >= datetime_min`. Timezones are not considered when doing this comparison, it simply compares the naive datetimes. If `datetime_min` is provided, then the default sorting is changed to `datetime_start, asc`.<br><br>Accepts datetimes in the following formats:<br><br>* `YYYY-MM-DD hh:mm:ss` e.g. 2023-11-28 10:00:00<br>* `YYYY-MM-DD hh:mm` e.g. 2023-11-28 10:00<br>* `YYYY-MM-DD` e.g. 2023-11-28<br>**Default**: <code>None</code> |
| <code>datetime_max</code> | <code>str \| None</code> | Limits search results to events that *start before* this time, i.e. `datetime_start =< datetime_max`. Timezones are not considered when doing this comparison, it simply compares the naive datetimes. If `datetime_max` is provided, then the default sorting is changed to `datetime_start, asc`.<br><br>Accepts datetimes in the following formats:<br><br>* `YYYY-MM-DD hh:mm:ss` e.g. 2023-11-28 10:00:00<br>* `YYYY-MM-DD hh:mm` e.g. 2023-11-28 10:00<br>* `YYYY-MM-DD` e.g. 2023-11-28<br>**Default**: <code>None</code> |
| <code>search</code> | <code>str \| None</code> | Search term that searches across an event's `title`, `internal_name`, `description`, and `location`. Searches are case-insensitive.<br>**Default**: <code>None</code> |
| <code>custom_data_key</code> | <code>str \| None</code> | Limits search results to objects with a given key-value pair in the `custom_data` field. If `custom_data_key` is provided, then `custom_data_value` must also be provided.<br>**Default**: <code>None</code> |
| <code>custom_data_value</code> | <code>str \| None</code> | Limits search results to objects with a given key-value pair in the `custom_data` field. If `custom_data_value` is provided, then `custom_data_key` must also be provided.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number of the search results. The first page of results is `page=1`.<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | A limit on the number of objects to be returned. `page_size` must be between 1 and 20, and the default is 10.<br>**Default**: <code>10</code> |
| <code>sort_by</code> | <code>[SortByCalendarAndEventEventsApiOrStr](addevent/models/enums/sort_by_calendar_and_event_events_api.py) \| None</code> | The event property to sort by. Allowed values are `created`, `title`, `calendar_id`, or `datetime_start`. If `sort_order` is provided, then `sort_by` must also be provided. The default sorting is `created, desc` *unless* `datetime_start` or `datetime_end` is provided, in which case the default sorting is `datetime_start, asc`.<br>**Default**: <code>SortByCalendarAndEventEventsApi.CREATED</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](addevent/models/enums/sort_order.py) \| None</code> | The order of the returned search results, sorted by the property specified in `sort_by`. Allowed values are `asc` or `desc`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[EventSearch200](addevent/models/event_search200.py), [SearchEventsErrorBody](addevent/errors/search_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EventSearch200](addevent/models/event_search200.py)</code> -- Ok

**On `Failure`**: `error` is <code>[SearchEventsErrorBody](addevent/errors/search_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersSearchEvents400](addevent/models/invalid_query_parameters_search_events400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_event(event_id: str, body: EventInputUpdate | EventInputUpdateDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Event, UpdateEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an event by setting the values of the parameters passed. Any parameters not provided will be left unchanged. This request accepts mostly the same properties as the event creation call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.update_event(
    "some example string",
    EventInputUpdate(
        title="Event name",
        datetime_start="2024-06-01 10:00",
        datetime_end="2024-06-01 11:00",
        timezone="America/Los_Angeles",
        recurring_rule="FREQ=DAILY;COUNT=2",
        landing_page_template_id="default",
        rsvp_form_id="default",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.update_event(
    "some example string",
    EventInputUpdate(
        title="Event name",
        datetime_start="2024-06-01 10:00",
        datetime_end="2024-06-01 11:00",
        timezone="America/Los_Angeles",
        recurring_rule="FREQ=DAILY;COUNT=2",
        landing_page_template_id="default",
        rsvp_form_id="default",
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Event
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | Unique identifier for the event. |
| <code>body</code> | <code>[EventInputUpdate](addevent/models/event_input_update.py) \| [EventInputUpdateDict](addevent/models/event_input_update.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Event](addevent/models/event.py), [UpdateEventErrorBody](addevent/errors/update_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Event](addevent/models/event.py)</code> -- Ok

**On `Failure`**: `error` is <code>[UpdateEventErrorBody](addevent/errors/update_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RsvpAttendees

> Source: [RsvpAttendees](addevent/apis/rsvp_attendees.py)

<details>
<summary><code>def create_rsvp_attendee(event_id: str, body: AttendeeInput | AttendeeInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Attendee, CreateRsvpAttendeeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new RSVP attendee on an existing event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rsvp_attendees.with_raw_response.create_rsvp_attendee("some example string", AttendeeInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRsvpAttendeeErrorBody
```

**Async**

```python
result = await async_client.rsvp_attendees.with_raw_response.create_rsvp_attendee(
    "some example string", AttendeeInput()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRsvpAttendeeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_id</code> | <code>str</code> | Unique identifier for the event. |
| <code>body</code> | <code>[AttendeeInput](addevent/models/attendee_input.py) \| [AttendeeInputDict](addevent/models/attendee_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Attendee](addevent/models/attendee.py), [CreateRsvpAttendeeErrorBody](addevent/errors/create_rsvp_attendee_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Attendee](addevent/models/attendee.py)</code> -- Ok

**On `Failure`**: `error` is <code>[CreateRsvpAttendeeErrorBody](addevent/errors/create_rsvp_attendee_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rsvp_attendee(attendee_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRsvpAttendeeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permenantly deletes an RSVP attendee. It cannot be undone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rsvp_attendees.with_raw_response.delete_rsvp_attendee("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRsvpAttendeeErrorBody
```

**Async**

```python
result = await async_client.rsvp_attendees.with_raw_response.delete_rsvp_attendee("some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRsvpAttendeeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attendee_id</code> | <code>str</code> | Unique identifier for the RSVP attendee. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;None, [DeleteRsvpAttendeeErrorBody](addevent/errors/delete_rsvp_attendee_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRsvpAttendeeErrorBody](addevent/errors/delete_rsvp_attendee_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retrieve_rsvp_attendee(attendee_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Attendee, RetrieveRsvpAttendeeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves an RSVP attendee object.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rsvp_attendees.with_raw_response.retrieve_rsvp_attendee("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveRsvpAttendeeErrorBody
```

**Async**

```python
result = await async_client.rsvp_attendees.with_raw_response.retrieve_rsvp_attendee("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetrieveRsvpAttendeeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attendee_id</code> | <code>str</code> | Unique identifier for the RSVP attendee. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Attendee](addevent/models/attendee.py), [RetrieveRsvpAttendeeErrorBody](addevent/errors/retrieve_rsvp_attendee_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Attendee](addevent/models/attendee.py)</code> -- Ok

**On `Failure`**: `error` is <code>[RetrieveRsvpAttendeeErrorBody](addevent/errors/retrieve_rsvp_attendee_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_rsvp_attendees(*, calendar_ids: list[str] | None = None, event_ids: list[str] | None = None, attending: list[AttendingSearchRsvpAttendeesOrStr] | None = None, page: int | None = 1, page_size: int | None = 10, sort_by: SortByCalendarAndEventRsvpAttendeesApiOrStr | None = SortByCalendarAndEventRsvpAttendeesApi.CREATED, sort_order: SortOrderOrStr | None = SortOrder.DESC, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AttendeeSearch200, SearchRsvpAttendeesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search for RSVP attendees that have been previously created. Returns a search result object that contains an `rsvps` property that contains an array of up to `page_size` RSVP attendees. If no RSVP attendees match the query, the resulting array will be empty.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rsvp_attendees.with_raw_response.search_rsvp_attendees()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AttendeeSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRsvpAttendeesErrorBody
```

**Async**

```python
result = await async_client.rsvp_attendees.with_raw_response.search_rsvp_attendees()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AttendeeSearch200
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchRsvpAttendeesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>calendar_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of calendar IDs. Limits search results to those specific calendars.<br>**Default**: <code>None</code> |
| <code>event_ids</code> | <code>list&#91;str&#93; \| None</code> | Comma-separated list of event IDs. Limits search results to those specific events.<br>**Default**: <code>None</code> |
| <code>attending</code> | <code>list&#91;[AttendingSearchRsvpAttendeesOrStr](addevent/models/enums/attending_search_rsvp_attendees.py)&#93; \| None</code> | Only return attendees that RSVP'd with a specific response. Allowed values are `going`, `maybe`, `not-going`.<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | Page number of the search results. The first page of results is `page=1`.<br>**Default**: <code>1</code> |
| <code>page_size</code> | <code>int \| None</code> | A limit on the number of objects to be returned. `page_size` must be between 1 and 20, and the default is 10.<br>**Default**: <code>10</code> |
| <code>sort_by</code> | <code>[SortByCalendarAndEventRsvpAttendeesApiOrStr](addevent/models/enums/sort_by_calendar_and_event_rsvp_attendees_api.py) \| None</code> | The RSVP attendee property to sort by. Allowed values are `created`, `email`, `event_id`, or `attending`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortByCalendarAndEventRsvpAttendeesApi.CREATED</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](addevent/models/enums/sort_order.py) \| None</code> | The order of the returned search results, sorted by the property specified in `sort_by`. Allowed values are `asc` or `desc`. If `sort_order` is provided, then `sort_by` must also be provided.<br>**Default**: <code>SortOrder.DESC</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[AttendeeSearch200](addevent/models/attendee_search200.py), [SearchRsvpAttendeesErrorBody](addevent/errors/search_rsvp_attendees_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AttendeeSearch200](addevent/models/attendee_search200.py)</code> -- Ok

**On `Failure`**: `error` is <code>[SearchRsvpAttendeesErrorBody](addevent/errors/search_rsvp_attendees_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersSearchRsvpAttendees400](addevent/models/invalid_query_parameters_search_rsvp_attendees400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rsvp_attendee(attendee_id: str, body: AttendeeInput | AttendeeInputDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Attendee, UpdateRsvpAttendeeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an RSVP attendee by setting the values of the parameters passed. Any parameters not provided will be left unchanged. This request accepts mostly the same properties as the RSVP attendee creation call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rsvp_attendees.with_raw_response.update_rsvp_attendee("some example string", AttendeeInput())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRsvpAttendeeErrorBody
```

**Async**

```python
result = await async_client.rsvp_attendees.with_raw_response.update_rsvp_attendee(
    "some example string", AttendeeInput()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Attendee
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRsvpAttendeeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>attendee_id</code> | <code>str</code> | Unique identifier for the RSVP attendee. |
| <code>body</code> | <code>[AttendeeInput](addevent/models/attendee_input.py) \| [AttendeeInputDict](addevent/models/attendee_input.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;[Attendee](addevent/models/attendee.py), [UpdateRsvpAttendeeErrorBody](addevent/errors/update_rsvp_attendee_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Attendee](addevent/models/attendee.py)</code> -- Ok

**On `Failure`**: `error` is <code>[UpdateRsvpAttendeeErrorBody](addevent/errors/update_rsvp_attendee_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestBodyModel400](addevent/models/invalid_request_body_model400.py)</code> |
| 404 | <code>[RawError](addevent/core/results.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Templates

> Source: [Templates](addevent/apis/templates.py)

<details>
<summary><code>def list_calendar_templates(*, type_: TypeOrStr | None = Type.CALENDAR_LANDING, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Template], ListCalendarTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of your calendar landing page *or* embeddable calendar templates. The templates are returned sorted by creation date, with the most recent templates appearing first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_calendar_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Template]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCalendarTemplatesErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_calendar_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Template]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCalendarTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>[TypeOrStr](addevent/models/enums/type.py) \| None</code> | The type of calendar template to return. Allowed values are `calendar-landing` or `embeddable-calendar`.<br>**Default**: <code>Type.CALENDAR_LANDING</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;list&#91;[Template](addevent/models/template.py)&#93;, [ListCalendarTemplatesErrorBody](addevent/errors/list_calendar_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Template](addevent/models/template.py)&#93;</code> -- Ok

**On `Failure`**: `error` is <code>[ListCalendarTemplatesErrorBody](addevent/errors/list_calendar_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersModel400](addevent/models/invalid_query_parameters_model400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_templates(*, type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Template], ListEventTemplatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of your event landing page templates. The templates are returned sorted by creation date, with the most recent templates appearing first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_event_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Template]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventTemplatesErrorBody
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_event_templates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Template]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>[TypeListEventTemplatesOrStr](addevent/models/enums/type_list_event_templates.py) \| None</code> | The type of event template to return. The only allowed value is `event-landing`.<br>**Default**: <code>TypeListEventTemplates.EVENT_LANDING</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;list&#91;[Template](addevent/models/template.py)&#93;, [ListEventTemplatesErrorBody](addevent/errors/list_event_templates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Template](addevent/models/template.py)&#93;</code> -- Ok

**On `Failure`**: `error` is <code>[ListEventTemplatesErrorBody](addevent/errors/list_event_templates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidQueryParametersModel400](addevent/models/invalid_query_parameters_model400.py)</code> |
| anything unmapped | <code>[RawError](addevent/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rsvp_forms(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[RsvpForm], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of your RSVP forms. The RSVP forms are returned sorted by creation date, with the most recent forms appearing first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.templates.with_raw_response.list_rsvp_forms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[RsvpForm]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.templates.with_raw_response.list_rsvp_forms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[RsvpForm]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;list&#91;[RsvpForm](addevent/models/rsvp_form.py)&#93;, [RawError](addevent/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[RsvpForm](addevent/models/rsvp_form.py)&#93;</code> -- Ok

**On `Failure`**: `error` is <code>[RawError](addevent/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Timezones

> Source: [Timezones](addevent/apis/timezones.py)

<details>
<summary><code>def list_timezones(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Timezone], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of timezones that are supported by AddEvent. The timezones are returned sorted by their offset from UTC, from negative offsets to positive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.timezones.with_raw_response.list_timezones()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Timezone]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.timezones.with_raw_response.list_timezones()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Timezone]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](addevent/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](addevent/core/results.py)&#91;list&#91;[Timezone](addevent/models/timezone.py)&#93;, [RawError](addevent/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Timezone](addevent/models/timezone.py)&#93;</code> -- Ok

**On `Failure`**: `error` is <code>[RawError](addevent/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

