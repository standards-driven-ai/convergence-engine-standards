---
decision_uuid: c1737023-31c7-4da1-aefb-0586b66b0dce
decision_slug: 2026-12-08-validation-reports-every-failure-it-can-determine
title: "Validation keeps its fixed order and reports every failure it can determine in one response"
record_schema_version: 1
scope: design-principles
decided_on: 2026-12-08
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: de34d767-ac4d-4794-9bf1-627edc50bdeb, record_title: "One Order of Validation"}
  - {record_kind: principle, record_uuid: 90aed28f-0b42-4471-8404-6da27fc0116d, record_title: "Validate Once at the Boundary"}
  - {record_kind: principle, record_uuid: 50217f3e-3904-4e53-bccf-0bcf7d29ef47, record_title: "Reject, Don't Coerce"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_paths: [standard-modules/technology/general/design-principles/principles/one-order-of-validation.md, standard-modules/technology/general/http-apis/patterns/data-shape/error-block.md]
---

# Validation keeps its fixed order and reports every failure it can determine in one response

## Challenge Statement

`principle:one-order-of-validation` said input is checked in a fixed order (presence, type, format, domain, cross-field, then business rules) and rejected at its first failure. Read literally, a request with three bad fields is refused three times before it succeeds: the client learns of one fault, fixes it, sends again and learns of the next. A form that shows every problem beside its field at once cannot be built on that, and the error block of the `http-apis` module carries one entry per issue precisely so that every problem can be shown together (`pattern:error-block`). The principle and the error block contradicted each other, and every service that validates input would have to pick one.

## Decision

- **The order stays fixed; the stop is removed.** Checks still run in the order presence, type, format, domain, cross-field, then business rules. Validation no longer stops at the first failure: it reports, in one rejection, every failure it is able to determine.
- **A dependent check is skipped, not run on a refused value.** A check that depends on an earlier one passing (a format check on a value that is absent, a cross-field check on a field whose type failed) is skipped for that value when the earlier one fails. A field therefore carries the failure of its first failing check, and never a failure built on a value already refused.
- **Where it is stated:** `principle:one-order-of-validation` carries the rule; `pattern:error-block` in the `http-apis` module gives its HTTP form.

## Rationale

The fixed order exists for two reasons: every implementation reaches the same verdict for the same input, and no check runs on a value an earlier check would have refused. Neither reason needs validation to stop at the first failure. Both are kept by running the order to its end for each value, stopping only the chain of checks that depend on a failed one. What changes is what the sender learns: all of it at once, rather than one fault per round trip.

Determinism survives because the set of failures reported is fixed by the input and the order: the same input skips the same dependent checks and reports the same entries. Business rules usually depend on every field being valid; they run only once the checks they depend on have passed, so a request with a bad field is not also told about a business rule it might or might not break.

**When to revisit:** if a validation step is expensive enough (a call to another service, a large lookup) that running it after an earlier failure costs more than the extra round trip saves; or if clients come to rely on the order of entries in `details`, which this ruling does not fix.

## Options Considered

### Fixed order, every determinable failure reported, dependent checks skipped (chosen)

**Advantages**

- A sender corrects every problem in one pass; an interface shows every problem beside its field.
- The same input still meets the same verdict, so tests and clients can rely on it.
- No check runs on a value an earlier check refused.

**Disadvantages**

- Each validator must know which of its checks depend on which, to skip the right ones.
- Independent checks after a failure still run, which costs a little more work on a request that will be refused.

### Fixed order, stop at the first failure

**Advantages**

- The simplest validator: return on the first fault.

**Disadvantages**

- One fault per round trip; forms cannot show every problem together.
- Contradicts the error block's one entry per issue.

### Run every check regardless of order

**Advantages**

- The most failures reported.

**Disadvantages**

- Checks run on values already refused, producing entries that are noise or misleading (a format failure for a value that is absent).
- The order no longer decides anything, so implementations may disagree.

## Consequences

- `principle:one-order-of-validation` is restated to match, and `pattern:error-block` states the HTTP form.
- Any standard elsewhere that restates "stop at the first failure" falls out of step with the principle and is updated by the repository that owns it.
- Validators gain a test for each dependency they skip, and a test that independent failures are reported together.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
