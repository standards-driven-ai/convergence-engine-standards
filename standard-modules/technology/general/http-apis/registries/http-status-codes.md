---
registry_uuid: 8f800b1d-5a39-4f32-926c-6236fbdcbd4f
registry_slug: http-status-codes
title: "HTTP Status Codes"
record_schema_version: 1
standing: active
governed_by:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# HTTP Status Codes

The only status codes an HTTP API response may carry, each with its one meaning, for everyone who designs, implements or calls an endpoint, extending `software-design-convergence-engine:guideline:data-contracts-and-validation` § HTTP contracts: answering `200` for everything is forbidden, and the status always agrees with the envelope's `success` (`pattern:response-envelope`).

| Value | Meaning |
| --- | --- |
| `200` | A successful `GET`, `PATCH` or `PUT`. Also correct for a write whose response confirms every synchronous effect landed (a store write and an event emitted) |
| `201` | A successful `POST` that creates a resource, whether or not the resource can be updated later; carries a `Location` header with the new resource's URL |
| `202` | The write was validated at once, but its downstream effects are queued and their completion cannot be seen in this response; the body carries a status (`QUEUED`, `PROCESSING`) and a correlation identifier |
| `204` | A successful `DELETE`, or an update that returns no body; also the success response to a delivery from an external party that expects no body |
| `400` | The request cannot be parsed: a body that does not parse in the payload format the endpoint declares, or is not its media type. Never for a request that parses but breaks a rule, which is `422` |
| `401` | Authentication is required |
| `403` | The caller is authenticated but not allowed this operation, including a transition none of the caller's permission grants permits |
| `404` | The addressed resource does not exist or the caller cannot reach it; never for a known resource in the wrong state, never for a refused transition |
| `409` | The request conflicts with the target resource's current state, whether or not time or other work can clear the conflict: some state the resource can be in would accept it (`http-apis#conflict-or-invalid`); typed `CONFLICT_ERROR` |
| `412` | The `If-Match` sent names an entity tag other than the resource's current one: the caller read a version that has since changed (`guideline:restful-endpoint-structure` § Concurrency) |
| `422` | The request is understood but invalid in itself, whatever state the resource is in: every validation failure, reported field by field, and a transition to a state that is unknown or that no state leads to; typed `VALIDATION_ERROR` |
| `428` | A change to a resource guarded by entity tags arrived without `If-Match` |
| `429` | The rate limit is exceeded; carries `Retry-After`, and, once rate limiting is introduced, headers for the limit, the remainder and the reset |
| `500` | An unexpected server error; typed `INTERNAL_ERROR` |
| `503` | A temporary outage; typed `SERVICE_UNAVAILABLE` |
