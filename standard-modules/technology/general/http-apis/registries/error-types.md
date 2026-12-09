---
registry_uuid: 13914814-6e17-4658-a1ae-6f9c0ca83b5b
registry_slug: error-types
title: "Error Types"
record_schema_version: 1
standing: active
governed_by:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# Error Types

The categories an error block's `type` takes (`pattern:error-block`), written in `UPPER_SNAKE_CASE` exactly as they travel, so that every client branches the same way against every service; the set grows only by a category that none of these fits.

| Value | Meaning |
| --- | --- |
| `VALIDATION_ERROR` | The request is invalid in itself, whatever state the resource is in: its body or parameters break a validation rule, or it asks for a thing or a state the domain does not know or that no state leads to (`http-apis#conflict-or-invalid`); usually carries `details`; answers `422`, or `400` when the request cannot be parsed at all |
| `AUTHENTICATION_ERROR` | No valid credentials; answers `401` |
| `AUTHORIZATION_ERROR` | Authenticated but not allowed this operation; answers `403` |
| `RESOURCE_NOT_FOUND` | The resource does not exist or the caller cannot reach it; answers `404` |
| `CONFLICT_ERROR` | The request conflicts with the target resource's current state, whether or not time or other work can clear it: a status that moved, a transition the current state does not allow, a required stored field not set, an item already deleted, a value already held where it must be unique, or a condition of the domain named by one of the API's own state-refusal codes (`http-apis#conflict-or-invalid`); answers `409` |
| `PRECONDITION_ERROR` | A change to a resource guarded by entity tags sent an `If-Match` that is no longer current (answers `412`) or sent none (answers `428`) |
| `RATE_LIMIT_EXCEEDED` | Too many requests; answers `429` with `Retry-After` |
| `SERVICE_UNAVAILABLE` | The service cannot handle the request for now (an outage, maintenance, a dependency it cannot reach), and the same request may succeed later; answers `503`, with `Retry-After` where the service can tell when |
| `INTERNAL_ERROR` | The service failed in a way it did not expect; answers `500`. Its `message` says no more than that, it carries no `details`, and the cause goes only to the service's logs |
