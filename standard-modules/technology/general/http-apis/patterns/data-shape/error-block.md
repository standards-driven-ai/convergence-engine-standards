---
pattern_uuid: d438acdb-3315-47ae-a2d0-1619d5c1ad63
pattern_slug: error-block
title: "The Error Block"
record_schema_version: 1
scope: http-apis
standing: active
pattern_type: data-shape
related_records:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
  - {record_kind: decision, record_uuid: c1737023-31c7-4da1-aefb-0586b66b0dce, record_title: "Validation keeps its fixed order and reports every failure it can determine in one response"}
---

# The Error Block

## Applies To

The `error` object inside `pattern:response-envelope`, written by the service whenever a RESTful request fails and read by clients to branch on the kind of failure and to show messages per field. It is the only error shape: no endpoint or service has a variant of its own. It gives the exact form of the "one documented error envelope" in `software-design-convergence-engine:guideline:data-contracts-and-validation` § HTTP contracts. Surfaces outside RESTful endpoints (failure events, dead-letter payloads, logs) are not bound by it and may borrow it.

## Shape

| Field | Holds | Present |
| --- | --- | --- |
| `type` | The category of failure, a value of `registry:error-types` in `UPPER_SNAKE_CASE` | Always |
| `message` | A description for diagnosing the failure, never shown to people using the product | Always |
| `details` | An array of entries, one per issue | For validation errors and any error that gains from detail per issue; may be left out for others, such as not found or authentication |

Each entry of `details`:

| Field | Holds |
| --- | --- |
| `field` | The path of the request field in `snake_case`; for a failure of stored state, the stored field |
| `code` | The rule that failed, in `UPPER_SNAKE_CASE`: a value of `registry:error-detail-codes`, or one of the API's own state-refusal codes (`http-apis#state-refusal-codes-per-api`) |
| `message` | A description for diagnosing the failure |

- `http-apis#all-issues-at-once` Every failure validation can determine is reported in the one response, one entry per issue, never one at a time across retries. Checks still run in the fixed order of `principle:one-order-of-validation`; a check that depends on an earlier one passing is skipped for that field when the earlier one fails, so a field carries the entry of its first failing check and no entry built on a value already refused.

## Example

In JSON:

```json
{
  "success": false,
  "error": {
    "type": "VALIDATION_ERROR",
    "message": "Two fields failed validation",
    "details": [
      {"field": "renewal_days", "code": "POSITIVE_NUMBER_REQUIRED", "message": "renewal_days must be greater than zero"},
      {"field": "email", "code": "INVALID_FORMAT", "message": "email is not a well-formed address"}
    ]
  }
}
```

## Conformance Question

> Does the error carry a `type` from the error types and a `message`, does every `details` entry carry a `snake_case` `field`, a `code` from the detail codes or the API's own state-refusal codes, and a `message`, and are all the failures validation could determine reported together?
