---
decision_uuid: f3d91794-0f72-4a02-a595-801c7f394520
decision_slug: 2027-01-01-general-rules-of-persisted-state-live-in-their-own-module
title: "The general rules of persisted state live in a module of their own, which the store and event modules cite"
record_schema_version: 1
scope: persisted-state
decided_on: 2027-01-01
concerns: [standards-packages]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: fb608904-f9a9-49f9-814c-553fc22161a9, record_title: "Fail Loud, Never Silent Loss"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T20:42:37Z"}
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
related_paths: [standard-modules/technology/general/persisted-state/guidelines/keeping-persisted-state.md]
---

# The general rules of persisted state live in a module of their own, which the store and event modules cite

## Challenge Statement

`decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns` § Challenge Statement names race-free writes, absence over sentinels and schema versions as general rules of persisted state, and leaves them to a general home. No standard in this repository held them in general. Each was stated only where one module needed it: race-free writes and absence for a DynamoDB item's nested records in `guideline:designing-item-schemas` (the `dynamodb-item-design` module), and schema versions for an event's payload in `pattern:event-payload-floor` (the `events-and-messaging` module). A record kept in another store, or a file a tool generates, was bound by none of them, and no standard could cite them outside DynamoDB items and events.

## Decision

- **A new module, `persisted-state`,** in `technology/general/`, holds the rules in `guideline:keeping-persisted-state`: `persisted-state#race-free-writes`, `persisted-state#absence-over-sentinels`, `persisted-state#schema-version-carried` and `persisted-state#unknown-schema-version-rejected`.
- **The store and event modules cite them.** `dynamodb-item-design` and `events-and-messaging` require `persisted-state`, and their statements cite the general one and keep only what DynamoDB or an event transport adds. Their identifiers are kept, except `dynamodb-item-design`'s absent-substructure statement, which added nothing to the general one and is retired in its favour.
- **A schema version is carried by stored data and messages.** `persisted-state#schema-version-carried` binds a stored record or item and a message payload. A machine-read file the kernel governs follows the kernel's shape rule (`decision:2026-12-08-a-shape-changes-by-new-key-names-and-kernel-migrations`), which for now puts no format integer in such files and leaves the long-term question unruled; this module does not rule it.

## Rationale

The rules are facts about persisting anything, not about one store, so they are stated once where every store and format can cite them (`principle:single-home-per-fact`). A reader that meets an unknown shape and guesses, or a stand-in value read as real data, loses work without a sign (`principle:fail-loud-never-silent-loss`). They are rules a design follows, with statements a review cites, not values, so they are a guideline's statements rather than principles (`guideline:principles` § A Principle and Its Home: a principle holds no procedure). The kernel owns the shape of the files it governs, so the schema-version rule stops at them rather than ruling what the kernel has left to itself.

**When to revisit:** if a store or format turns out to need one of these rules broken, which would be a named exception in that store's module; or if a second general module about persisted state is proposed, when the two are weighed together.

## Options Considered

### A module of its own, `persisted-state` (chosen)

**Advantages**

- Any store's or format's module can require and cite the rules, and a project that persists anything can select them alone.
- The rules are written as statements with identifiers, which a review can cite finding by finding.

**Disadvantages**

- One more module to select, version and keep; `dynamodb-item-design` and `events-and-messaging` each gain a requirement.

### Principles in `design-principles`

**Advantages**

- No new module; every technology module already requires `design-principles`.

**Disadvantages**

- A principle states a value and holds no procedure, while these rules say how a write is made and a reader behaves; stating them as principles would either lose the rule or break the form.
- Principles carry no statement identifiers, so a finding could not cite the exact rule.

### Keep each rule where one module needs it

**Advantages**

- Nothing moves or is added.

**Disadvantages**

- Every other store and every generated format stays bound by none of them, the gap the DynamoDB Decision names.

## Consequences

- `backlog:persisted-state-rules` is resolved and removed.
- The race-free-writes statement of `guideline:designing-item-schemas`, and the identity-in-payload and unknown-schema-version statements of `pattern:event-payload-floor`, cite the general statements. The guideline's absent-substructure statement added nothing to `persisted-state#absence-over-sentinels` and is retired in its favour (`dynamodb-item-design`'s `retired_statements`).
- A later module for another store or format requires `persisted-state` and cites it rather than restating the rules.
- The module and its guideline are `draft` until this Decision is ratified.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
