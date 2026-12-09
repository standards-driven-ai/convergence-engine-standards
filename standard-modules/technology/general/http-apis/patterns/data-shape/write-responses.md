---
pattern_uuid: d2e4cc3b-c39f-430e-a3f7-9882ff8f7a59
pattern_slug: write-responses
title: "Write Responses"
record_schema_version: 1
scope: http-apis
standing: active
pattern_type: data-shape
related_records:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# Write Responses

## Applies To

What a `POST`, `PATCH`, `PUT` or `DELETE` returns inside `pattern:response-envelope`. The service writes it; the client that made the write reads it. Which form a client asks for follows from what it does next: one that keeps editing needs the lean form; one that renders the updated resource at once is offered the full form, the lean form staying the default; a resource never updated after creation takes the write-once form. The entity tag a later change must send follows `guideline:restful-endpoint-structure` § Concurrency.

## Shape

### Lean (the default)

`data` holds only the identifier of the resource written. A resource guarded by entity tags also returns its new entity tag in the `ETag` header, so the client can send its next change without reading the resource again.

### Full

Requested with the query parameter `include=full-response`. `data` holds the whole updated resource, and the `ETag` header carries its new entity tag as in the lean form. Without the parameter the lean form is returned.

### Write-once

For a `POST` that creates a resource no one updates afterwards. `data` holds the identifier of the created resource, plus whatever values the server generated that the client will use; no entity tag is returned. Answers `201` with a `Location` header.

### Statuses

| Status | When |
| --- | --- |
| `200` | A `PATCH` or `PUT` |
| `201` | Any `POST` that creates, with `Location` (and `ETag` when the new resource is guarded by entity tags) |
| `204` | A `DELETE`, or an update that deliberately returns no body |
| `412` | The `If-Match` sent names an entity tag other than the resource's current one |
| `428` | A change to a resource guarded by entity tags arrived without `If-Match` |

## Example

In JSON:

A lean response to `PATCH /v1/members/{member_uuid}/holds/{hold_uuid}`, with the header `ETag: "7"`:

```json
{
  "success": true,
  "data": {"hold_uuid": "4b7d2e1a-9c3f-4e8b-a1d6-0f5e2c7b9a34"}
}
```

## Conformance Question

> Is the response lean unless `include=full-response` was sent, full when it was, or, for a resource never updated after creation, the identifier and server-generated fields with `201` and `Location`; and does every write to a resource guarded by entity tags return its new `ETag`?
