<!-- Generated file — do not edit; regenerated with the SDK. -->

# Templates — operations

Accessor: `client.templates` · Source: `addevent/apis/templates.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.templates.list_calendar_templates

- **Route**: `GET /calendars/templates`
- **Auth**: `bearer_auth`
- **Signature**: `def list_calendar_templates(*, type_: TypeOrStr | None = Type.CALENDAR_LANDING, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type`
- **Returns (parsed)**: `list[Template]`
- **Returns (raw)**: `ApiResult[list[Template], ListCalendarTemplatesErrorBody]`
- **Error**: `ListCalendarTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersModel400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `addevent/models/enums/type.py` |
| `Template` | `addevent/models/template.py` |
| `ListCalendarTemplatesErrorBody` | `addevent/errors/list_calendar_templates_error.py` |
| `InvalidQueryParametersModel400` | `addevent/models/invalid_query_parameters_model400.py` |

### client.templates.list_event_templates

- **Route**: `GET /events/templates`
- **Auth**: `bearer_auth`
- **Signature**: `def list_event_templates(*, type_: TypeListEventTemplatesOrStr | None = TypeListEventTemplates.EVENT_LANDING, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type`
- **Returns (parsed)**: `list[Template]`
- **Returns (raw)**: `ApiResult[list[Template], ListEventTemplatesErrorBody]`
- **Error**: `ListEventTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidQueryParametersModel400` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TypeListEventTemplatesOrStr` | `addevent/models/enums/type_list_event_templates.py` |
| `Template` | `addevent/models/template.py` |
| `ListEventTemplatesErrorBody` | `addevent/errors/list_event_templates_error.py` |
| `InvalidQueryParametersModel400` | `addevent/models/invalid_query_parameters_model400.py` |

### client.templates.list_rsvp_forms

- **Route**: `GET /events/rsvp-forms`
- **Auth**: `bearer_auth`
- **Signature**: `def list_rsvp_forms(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[RsvpForm]`
- **Returns (raw)**: `ApiResult[list[RsvpForm], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `RsvpForm` | `addevent/models/rsvp_form.py` |

