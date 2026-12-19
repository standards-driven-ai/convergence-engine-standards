---
registry_uuid: 5bc95bdb-e2cb-431c-bb2a-6a921b250092
registry_slug: error-detail-codes
title: "Error Detail Codes"
record_schema_version: 1
standing: active
governed_by:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# Error Detail Codes

The codes an error block's `details[].code` takes (`pattern:error-block`), each naming the rule that failed, never a field, an endpoint or a family of parameters (the entry's `field` already says which parameter, so there is no `INVALID_PAGINATION`), so the same rule yields the same code wherever it is enforced. The table holds the codes every API shares; a new shared code is added only for a rule none of these fits, never as a second code for a rule already listed, and the state rows hold for every resource with a workflow. Whether a refusal answers `409` or `422` follows `http-apis#conflict-or-invalid`.

| Value | Meaning |
| --- | --- |
| `REQUIRED` | A required input of the request is missing |
| `POSITIVE_NUMBER_REQUIRED` | A value that must be positive is zero, negative or not a number |
| `INVALID_FORMAT` | A value does not match its expected format (an email address, a UUID, an ISO 8601 time, a paging cursor), including malformed or non-integer numeric input |
| `MAX_LENGTH_EXCEEDED` | A string is longer than allowed |
| `OUT_OF_RANGE` | A number falls outside its documented inclusive bounds: a page size above its maximum, an index beyond a list's length |
| `NOT_UNIQUE` | A value collides where it must be unique. Colliding with a value already stored (a name another resource in the scope holds) conflicts with current state: `409`, `CONFLICT_ERROR`. Colliding within the request itself (two entries of one list that must differ): `422`, `VALIDATION_ERROR` |
| `INVALID_REFERENCE` | A referenced resource does not exist or the caller cannot reach it |
| `REQUIRED_FIELD_NOT_SET` | The operation needs a field that the stored resource does not hold; the entry's `field` names it; `409`, `CONFLICT_ERROR`. Not `REQUIRED`, which is missing request input |
| `ALREADY_DELETED` | The item is already soft-deleted; `409`, `CONFLICT_ERROR` |
| `AUTHORIZATION_GRANT_NOT_PERMITTED_FOR_TRANSITION` | The transition is otherwise valid, but none of the caller's permission grants permits it; `403`, `AUTHORIZATION_ERROR` |
| `STATUS_CHANGED` | The conditional write failed because the status moved between the read and the write; `409`, `CONFLICT_ERROR` |
| `TRANSITION_NOT_ALLOWED_FROM_STATE` | The target state is one the workflow can reach, but not from the resource's current state, leaving a terminal state included; `409`, `CONFLICT_ERROR` |
| `INVALID_STATE_TRANSITION` | The target state is unknown, or no state of the workflow leads to it, so the request fails whatever the resource's state; `422`, `VALIDATION_ERROR` |

An endpoint that pages states whether it pages by cursor or by limit and offset; the codes its paging input takes are in this registry's conditional part for that facet (`registry:facets`).

## State Refusals Each API Defines

- `http-apis#state-refusal-code-form` A request refused because a condition of the domain holds in the target resource's current state (registration has closed, the hold has been collected, the branch is suspended) answers `409`, `CONFLICT_ERROR`, with a detail code that names that condition: `{SUBJECT}_{CONDITION}` in `UPPER_SNAKE_CASE`, the subject the domain thing whose state refuses and the condition the state it is in (`REGISTRATION_CLOSED`, `HOLD_ALREADY_COLLECTED`, `BRANCH_SUSPENDED`). The entry's `field` names the stored field that holds the state, where one does.
- `http-apis#state-refusal-codes-per-api` These codes are defined by each API, not listed here: the API's contract lists every state-refusal code it can answer, with its meaning and the operations that answer it, and an operation answers no other. They name conditions of one domain, so a shared list would grow with every domain and tie every API's release to this module's.
- `http-apis#state-refusal-codes-distinct` An API's own code never takes the name of a shared code, never stands for a rule a shared code already names (a status that moved is `STATUS_CHANGED`, a transition the workflow has no path for from the current state is `TRANSITION_NOT_ALLOWED_FROM_STATE`), and never names a generic category (`STATE_ERROR`, `CONFLICT`). A client that does not know one shows the generic message for `CONFLICT_ERROR` (`http-apis#unknown-detail-code`).
