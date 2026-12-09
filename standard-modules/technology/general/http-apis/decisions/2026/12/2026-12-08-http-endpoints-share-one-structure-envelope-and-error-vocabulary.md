---
decision_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb
decision_slug: 2026-12-08-http-endpoints-share-one-structure-envelope-and-error-vocabulary
title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"
record_schema_version: 1
scope: http-apis
decided_on: 2026-12-08
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 9318b612-7fdc-409d-9afa-cb1dcb66a28e, record_title: "Typed Errors, Translated at the Edge"}
  - {record_kind: principle, record_uuid: 4154ba71-8b0f-4a47-808c-8ad9b0760e95, record_title: "Follow the Precedent or Explain the Deviation"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_records:
  - {record_kind: decision, record_uuid: c1737023-31c7-4da1-aefb-0586b66b0dce, record_title: "Validation keeps its fixed order and reports every failure it can determine in one response"}
related_paths: [standard-modules/technology/general/http-apis]
---

# HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors

## Challenge Statement

A system of several services, each behind its own RESTful API, is read by clients that call all of them. Resource-oriented paths and verbs, `422` for validation failures, one error envelope and `ETag`/`If-Match` for updates to shared resources are common ground, but they leave open everything a second implementer would have to invent again: how work that is not create, read, update or delete is shaped, the envelope's fields, the error block's fields, which statuses may appear and what each means, what a write returns, how path segments are named, and when a path carries a version. Left open, each service answers these its own way, and every client grows one parser and one error branch per service.

## Decision

- **The `http-apis` module holds the shared contract standards:** `guideline:restful-endpoint-structure` (paths, methods, the three shapes of non-CRUD work, hierarchy, parameters, concurrency, bodies, authentication, rejections and versioning), `pattern:response-envelope`, `pattern:error-block`, `pattern:write-responses`, `pattern:path-segment-names`, and the closed vocabularies `registry:http-status-codes`, `registry:error-types` and `registry:error-detail-codes`.
- **Every path carries a version from the first release** (`/v1/…`) (`http-apis#version-from-v1`); a breaking change takes a new version that runs beside the old.
- **The core assumes no payload format, front door, host or paging style.** A statement that holds only under such a condition is a conditional part for that facet (`decision:2026-12-09-facets-make-technology-standards-composable`): the JSON statements for `payload-format-json`, the paging codes for `paging-style-cursor` and `paging-style-limit-offset`, and how gateway responses, preflight and an HTTP API's CORS configuration grant browser origins for `api-front-door-aws-api-gateway`, each vendor fact there cited to the vendor's documentation. Which origins a response grants is a core statement (`http-apis#allowed-origin-only`), so the front door's part has a statement to meet. The API Gateway statements are a part of this module rather than rules of a module about API Gateway because they say how that core statement is met at that front door; if a module governing API Gateway is admitted, they move to it. The rule that a front door invokes a Lambda alias is a rule about the Lambda service and is held by the `lambda-functions` module. The core holds for any format (JSON, or a binary format such as protocol buffers) and any platform.
- **Authorization is stated in permission grants:** the caller's identity or permission grant scopes every query, and a transition refused for want of a grant answers `AUTHORIZATION_GRANT_NOT_PERMITTED_FOR_TRANSITION`. An unauthenticated endpoint is listed with the reason it needs none.
- **Validation failures answer `422`;** `400` is kept for a request that cannot be parsed (`registry:http-status-codes`).
- **`409` is for a conflict with the target resource's current state, `422` for a request invalid in itself** (`http-apis#conflict-or-invalid`). Whether time or other work could clear the conflict does not matter: if some state the resource can be in would accept the request, the refusal is `409`. A transition the workflow has no path for from the current state, a terminal state included, is `409` `TRANSITION_NOT_ALLOWED_FROM_STATE`; a target state that is unknown or that no state leads to is `422` `INVALID_STATE_TRANSITION`; a value already held where it must be unique is `409` `NOT_UNIQUE`.
- **A refusal for a condition of the domain takes a specific code the API itself defines,** `{SUBJECT}_{CONDITION}` (`REGISTRATION_CLOSED`), listed in the API's contract and never in the shared registry (`registry:error-detail-codes` § State Refusals Each API Defines). The shared registry keeps only the codes every API shares.
- **An unexpected failure answers `500` typed `INTERNAL_ERROR`,** whose message carries no internal detail, **and a temporary outage answers `503` typed `SERVICE_UNAVAILABLE`.**
- **The error block reports every failure validation can determine,** in the fixed order (`http-apis#all-issues-at-once`; `decision:2026-12-08-validation-reports-every-failure-it-can-determine`).
- **Concurrency uses HTTP's `ETag`/`If-Match`:** a read of a resource more than one writer may change returns `ETag`; every change to it sends `If-Match`; a stale tag answers `412` and a missing one `428`, both typed `PRECONDITION_ERROR`; the token never travels in a body, a path or a query (`guideline:restful-endpoint-structure` § Concurrency). A write returns the new `ETag` (`pattern:write-responses`).

## Rationale

This module states the shapes every endpoint shares. Keeping the core free of a payload format and a host platform lets a service that speaks JSON at its edge and a binary format inside, or runs somewhere other than AWS, select the same module; the conditional parts add only what holds under their facet, never loosen the core. Each shape is written once so that every service gives the same answer, and so that a client reads every service with one envelope parser, branches on one closed set of error types, and shows one closed set of detail codes. A closed vocabulary also makes a new kind of failure a reviewed change rather than a string invented in one handler.

Versioning from the first release costs one path segment and removes a migration: when the first breaking change arrives, the clients already call `/v1/` and the new version sits beside it, with no unversioned path to retire. A new version is taken only for a breaking change; the first version is visible from the start.

The concurrency token uses HTTP's own mechanism: HTTP already defines entity tags and conditional requests, intermediaries and client libraries understand them, and the version stays out of every body, so a resource's fields are its own. Because a stale `If-Match` is a failed precondition rather than a conflict in the resource's own state, it takes its own status (`412`) and type, and `409` stays for conflicts with the resource's state. Requiring `If-Match` (`428`) stops a client that forgot the header from overwriting another's change unseen.

Drawing the line between `409` and `422` by whether time can clear a refusal asks the server to predict the future of the resource, and two designers predict differently: a registration that closes for good and one that may reopen would answer differently though the request and the state are the same. Asking instead whether any state of the resource would accept the request is decided from the workflow alone, and it keeps `422` meaning a request that is wrong whatever it meets. A caller reads `409` as "the resource is not in a state for this" and `422` as "this request will never work".

A domain refusal needs a code that names its condition, since a client must tell "registration closed" from "hold already collected" to say anything useful, and one generic code with the condition in prose cannot be branched on. Those conditions belong to each domain, so each API defines its own in its contract; a shared list would grow with every domain and couple every API's release to this module. `INTERNAL_ERROR` and `SERVICE_UNAVAILABLE` give the `500` and the `503` a type, so that every failure response carries one and a client's branch on `type` has no gap; the two are kept apart because a client may retry the second and should not expect the first to clear.

**When to revisit:** when a client is found that cannot send or read headers (some embedded clients or external senders), which would call for a body token on that surface; when list endpoints need paging, which adds a paging shape under `metadata`; when a second protocol (GraphQL, RPC) is adopted beside RESTful endpoints.

## Options Considered

### One module of shared shapes and closed vocabularies (chosen)

**Advantages**

- One parser and one error branch per client, whatever the service.
- Every shape has one home; a change reaches every service through the module's version.
- Uses HTTP's own `422`, entity tags and conditional requests, which intermediaries and client libraries already understand.

**Disadvantages**

- Fifteen statuses, nine error types and thirteen shared detail codes to learn before writing a first endpoint, and each API's own state-refusal codes beside them.
- Concurrency needs header handling in every client that edits.

### A concurrency version carried in the body

**Advantages**

- Visible in the body a client already parses; no header handling.

**Disadvantages**

- Ignores the entity tags and conditional requests HTTP already defines.
- Puts a field that is not the resource's own into every resource body and every store item it is read from.

### `400` for every invalid request, `422` only for field-level failures

**Advantages**

- Familiar from many public APIs.

**Disadvantages**

- Two statuses for one kind of failure, and a line between them each service would draw differently.

### `409` only for a conflict that time or other work can clear

**Advantages**

- Tells a caller whether waiting could help.

**Disadvantages**

- The server must predict whether a state will change, and two designers predict differently for the same refusal.
- A permanent state refusal answers `422` beside true validation failures, so a client cannot tell a wrong request from a resource in the wrong state.

### State refusals as one shared code, with the condition named in the entry

**Advantages**

- A closed list with no per-API codes.

**Disadvantages**

- A client cannot branch on the condition, only on the shared code, so every refusal shows the same message.

### API Gateway's REST and HTTP flavours as handling variants of one facet

Not chosen: one conditional part for `api-front-door-aws-api-gateway` holds both flavours' statements, each scoped by words to the APIs of its flavour.

**Advantages**

- A selection names its flavour once, and each flavour's text stands apart.

**Disadvantages**

- A selection chooses one handling variant per facet, while one project may run both flavours, one service on each; scoping words in one part bind each statement only to the APIs of its flavour.

### Each service defines its own envelope and errors

**Advantages**

- No coordination between services.

**Disadvantages**

- A parser and an error mapping per service in every client, and drift between services that nothing catches.

## Consequences

- Every new endpoint is written against the module; an existing one is brought into line when it next changes.
- The shared error vocabularies grow only by a reviewed change to their registries; an API's own state-refusal codes grow by a change to its contract.
- Paging by cursor and paging by limit and offset are both supported; an endpoint states which it uses, and `registry:error-detail-codes` gives the codes for each under its own condition. The paging shape under `metadata`, a related-data parameter and partial batch responses are not yet standardized; an endpoint that needs one states its shape in its own contract until the module gains it.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
