---
guideline_uuid: f05f62a5-8b31-4813-a8cd-54e327a17bf8
guideline_slug: restful-endpoint-structure
title: "RESTful Endpoint Structure"
record_schema_version: 1
standing: active
principles:
  - {record_kind: principle, record_uuid: 90aed28f-0b42-4471-8404-6da27fc0116d, record_title: "Validate Once at the Boundary"}
  - {record_kind: principle, record_uuid: 8aa48de5-81ac-4da0-a342-8498551f0420, record_title: "Fail Closed"}
  - {record_kind: principle, record_uuid: 9318b612-7fdc-409d-9afa-cb1dcb66a28e, record_title: "Typed Errors, Translated at the Edge"}
related_records:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# RESTful Endpoint Structure

The structure every RESTful endpoint of a service takes: its path, its method, its body, its authentication and its version. It extends `software-design-convergence-engine:guideline:data-contracts-and-validation` § HTTP contracts, which already requires resource-oriented paths and verbs, `422` for validation failures and `ETag`/`If-Match` for updates to shared resources; this record adds only what that section leaves open. Read it before adding or changing an endpoint. Status codes are `registry:http-status-codes`, the body wrapper `pattern:response-envelope`, failures `pattern:error-block` with `registry:error-types` and `registry:error-detail-codes`, write results `pattern:write-responses`, and the names in a path `pattern:path-segment-names`. Why: `decision:2026-12-08-http-endpoints-share-one-structure-envelope-and-error-vocabulary`.

Each statement carries a permanent identifier, written `http-apis#{words}`, never renamed or reused. Every statement here holds whatever the payload format, the front door or the platform that runs the handlers; a statement that holds only under one of those conditions is in this module's conditional part for that facet (`registry:facets`).

## What It Covers

- `http-apis#endpoint-scope` These rules hold for every endpoint a client reaches through the service's API, whatever front door receives the request. They do not hold for calls one SDK makes to another, for messages on an event bus, for queue payloads or for streams.
- `http-apis#raw-content-endpoints` An endpoint that answers with a file's own content (an image, a document) or a redirect still follows the rules for its path, method, status and authentication; only the rules for the envelope are lifted.
- `http-apis#signed-transfer-endpoints` Where a browser moves an object directly to or from object storage, the endpoint that hands out the signed URL follows this guideline and the transfer itself does not.

## Resources, Not Actions

- `http-apis#nouns-in-paths` A path names a thing and the method names what is done to it. A collection is plural (`/member/holds`); a resource that exists exactly once under its parent is singular (`/member/profile`). A path never carries a verb (`/getHolds`, `/createRenewal`).
- `http-apis#five-methods` Five methods are used, each with one fixed meaning:

| Method | Meaning | Idempotent | Safe |
| --- | --- | --- | --- |
| `GET` | Read | yes | yes |
| `POST` | Create | no | no |
| `PATCH` | Change some fields | yes | no |
| `PUT` | Replace the whole resource | yes | no |
| `DELETE` | Remove | yes | no |

- `http-apis#operation-becomes-resource` Work that none of the five methods expresses is modelled as a resource of its own: a collection of search results read with `GET`, a collection of runs created with `POST`.

## Work That Is Not Create, Read, Update or Delete

- `http-apis#no-verb-suffix` No path ends in a verb under a resource (`/holds/{hold_uuid}/cancel`, `/notices/resend`).
- `http-apis#three-non-crud-shapes` Such work takes one of three shapes:
  1. **A change of status** is a `PATCH` of the resource whose body carries the new status, sent with `If-Match` naming the entity tag the caller read (`http-apis#if-match-on-every-change`). The server checks the caller's permission grants, checks the move against the resource's allowed transitions, writes conditionally and then runs the side effects. A refused transition answers as `http-apis#conflict-or-invalid` sorts it, with a detail code of `registry:error-detail-codes` or one of the API's own state-refusal codes (`registry:error-detail-codes` § State Refusals Each API Defines).
  2. **An action** is a `POST` to a collection named by the action as a noun (`POST /holds/{hold_uuid}/cancellations`). Sending a notice again is a new notice resource whose body says which kind it is.
  3. **A result computed from inputs the caller supplies** is a `POST` to a calculation resource (`POST /branches/{branch_uuid}/fine-calculations`). The `POST` creates a short-lived resource, accepts large structured inputs, and leaves room to keep named scenarios later. A read that returns stored data as it is stays a `GET`; a read computed from values the caller overrides is a calculation and takes `POST`.
- `http-apis#put-for-bounded-slots` When a resource holds slots keyed by a small closed set of values, `PUT /{resource}/{slot_key}` assigns or replaces one slot; a `POST` is wrong there, since a second one would fail or duplicate. A collection with no bound on its keys takes `POST` to the collection, then `PATCH` and `DELETE` by item. Whether the set of keys is bounded decides between the two.

## Hierarchy and Granularity

- `http-apis#hierarchy-is-ownership` Each level of a path is a real parent owning its children, and each level narrows the scope. Two or three levels are usual; a fourth is acceptable for a time segment.
- `http-apis#one-tree-per-domain` A service that exposes several distinct domains gives each its own URL tree. Which audiences reach which tree is decided by authorization, never by the shape of the URL.
- `http-apis#no-omnibus-endpoints` An endpoint serves a use case, never "everything", and is never built for one page of one interface: a reason given as "this screen needs it" is restated in terms of the domain before it is accepted.
- `http-apis#responses-follow-stored-facets` When one entity is stored as several record schemas, its responses keep those boundaries: one endpoint per stored facet. A client widens a response by whole facets, through the facet's own endpoint, never by picking single fields across schemas.
- `http-apis#facet-scoped-writes` An entity with several editable facets takes one `PATCH` per facet; the entity's own `PATCH` changes only its primary facet. Saving everything in one action is a convenience for a client SDK helper, not for the API. One `PATCH` across facets is acceptable only while authorization, status guards, rules for computed fields and the events emitted are the same for every facet and are expected to stay so; it is split as soon as any of them differs or is expected to.
- `http-apis#time-segmented-series` A time series is served by period (`/branches/{branch_uuid}/circulation-reports/annual`, `/branches/{branch_uuid}/circulation-reports/monthly/{year}`), never in one response.

## Path and Query Parameters

- `http-apis#path-versus-query` A path parameter says which resource is addressed; a query parameter changes how that same resource is shown. Filtering, sorting and paging are always query parameters. The test: if changing the value addresses a different resource, it belongs in the path.

## Concurrency

- `http-apis#entity-tag-on-read` A `GET` of a resource that can be changed by more than one writer returns its current entity tag in the `ETag` header, derived from the version its conditional writes check.
- `http-apis#if-match-on-every-change` A `PATCH`, `PUT` or `DELETE` of such a resource carries `If-Match` with the entity tag the caller read. The server writes only if that tag is still current, as one conditional write, never as a read followed by a check. A stale tag answers `412` and a missing one `428` (`registry:http-status-codes`), each with `PRECONDITION_ERROR` (`registry:error-types`).
- `http-apis#no-version-in-body` The concurrency token travels only in `ETag` and `If-Match`, never in a path, a query parameter or a body field.

## Bodies

- `http-apis#snake-case-fields` Body field names are `snake_case` and are the same names the response and the store use, through the whole stack (`naming-rules#one-name-system-wide`).
- `http-apis#body-per-method` A `PATCH` carries only the fields that change; a field left out is unchanged. A `POST` carries every required field. A `PUT` carries the whole replacement, and any optional field of a full-replace `PUT` is also nullable, so a caller can leave it out or clear it.

## Authentication

- `http-apis#authenticated-by-default` Every endpoint requires authentication unless it is documented as unauthenticated. Endpoint documentation labels each endpoint **Authenticated** or **Unauthenticated**, never "public" or "required".
- `http-apis#caller-scopes-data` The caller's identity or permission grant supplies the base partition of every query. An endpoint never returns data scoped to anyone but the caller, or a tenant the caller may act for.
- `http-apis#unauthenticated-endpoints-listed` An unauthenticated endpoint is listed in the service's endpoint documentation with the reason it needs no authentication.

## Rejections and Retries

- `http-apis#conflict-or-invalid` A request that conflicts with the target resource's current state answers `409`, whether or not time or other work can clear the conflict: a registration that has closed for good answers `409` as much as a status that moved a moment ago. A request invalid in itself, whatever state the resource is in, answers `422`. The test: if some state the resource can be in would accept the same request, the refusal is `409`; if none would, it is `422`. A refused transition never answers `404`.
- `http-apis#authoritative-versus-transient` A service calling another service's transition tells an authoritative refusal (a `4xx` with a detail code, from `registry:error-detail-codes` or from the called API's own state-refusal codes: never retried, and the caller may roll back its own state) from a transient failure (a `5xx` or a timeout: may be retried). Treating the two alike doubles effects on retry.
- `http-apis#unknown-detail-code` A client that meets a detail code it does not know shows a generic message for the error's `type`, never the raw code, and logs the code.

## Browser Origins

- `http-apis#allowed-origin-only` A response grants a browser origin only when the request's origin is on the allowlist for the environment, and then grants exactly that origin; any other origin, or none, gets no grant. The allowlist and the rest of the rule are `software-design-convergence-engine:guideline:browser-origin-allowlist`; how a front door meets it is in this module's conditional part for that front door's facet (`registry:facets`).

## Versioning

- `http-apis#version-from-v1` Every path carries a version from the first release (`/v1/…`). A breaking change (a removed field, a changed type, changed behaviour) takes a new version, and the old and new versions run side by side until clients have moved. An additive change takes no new version.

## The Request Lifecycle

- `http-apis#handler-sequence` The handler parses the request, checks it against the schema declared for the endpoint, answers with the error envelope if that check fails, does the work, and wraps the result in the envelope with the status that fits.
