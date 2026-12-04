<!-- Generated file — do not edit; regenerated with the SDK. -->

# Timezones — operations

Accessor: `client.timezones` · Source: `addevent/apis/timezones.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.timezones.list_timezones

- **Route**: `GET /timezones`
- **Signature**: `def list_timezones(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Timezone]`
- **Returns (raw)**: `ApiResult[list[Timezone], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Timezone` | `addevent/models/timezone.py` |

