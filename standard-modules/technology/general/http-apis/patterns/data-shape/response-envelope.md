---
pattern_uuid: 2c25aa2b-8cb7-4994-89a6-63ed80aabb53
pattern_slug: response-envelope
title: "The Response Envelope"
record_schema_version: 1
scope: http-apis
standing: active
pattern_type: data-shape
related_records:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# The Response Envelope

## Applies To

The outermost object of every response body a RESTful endpoint returns, whatever its payload format: success or failure, a write, one resource or a collection. The service writes it and every client reads it with one parser. It completes the "one documented error envelope" of `software-design-convergence-engine:guideline:data-contracts-and-validation` § HTTP contracts with the success side. It does not wrap a file's own content or a redirect (`http-apis#raw-content-endpoints`), nor anything outside RESTful endpoints.

## Shape

| Field | Holds | Present |
| --- | --- | --- |
| `success` | A boolean: `true` when the request succeeded, `false` when it failed | Always |
| `data` | The result: an object for one resource, an array for a collection | Exactly when `success` is `true` |
| `error` | The failure, shaped by `pattern:error-block` | Exactly when `success` is `false` |
| `metadata` | Information about the response as a whole, each kind under its own key | Only when it has content |

- `http-apis#envelope-one-of` A response carries exactly one of `data` and `error`, matching `success`.
- `http-apis#status-agrees` The status and `success` agree: a `2xx` with `true`, a `4xx` or `5xx` with `false` (`registry:http-status-codes`).
- `http-apis#metadata-keys-stable` Each kind of metadata (paging, feature flags) takes its own stable key under `metadata` and never reveals anything sensitive.
- `http-apis#messages-for-diagnosis` Every `message` anywhere in the envelope is written for diagnosing the failure and is never shown to people using the product; clients translate the error's `type` and detail `code`s instead.

## Example

In JSON:

```json
{
  "success": true,
  "data": {
    "hold_uuid": "4b7d2e1a-9c3f-4e8b-a1d6-0f5e2c7b9a34",
    "hold_status": "ready"
  }
}
```

## Conformance Question

> Does the response carry a boolean `success`, exactly one of `data` and `error` matching it, and `metadata` only when it has content?
