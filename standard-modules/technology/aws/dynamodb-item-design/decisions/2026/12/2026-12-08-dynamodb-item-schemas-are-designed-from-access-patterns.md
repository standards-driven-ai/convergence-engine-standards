---
decision_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea
decision_slug: 2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns
title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"
record_schema_version: 1
scope: dynamodb-item-design
decided_on: 2026-12-08
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_records:
  - {record_kind: decision, record_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368, record_title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one"}
related_paths: [standard-modules/technology/aws/dynamodb-item-design]
---

# DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes

## Challenge Statement

A service that owns a DynamoDB table must choose its keys, decide what one item holds, and keep every item under the store's 400 KB limit. Race-free writes, absence over sentinels and schema versions are general rules of persisted state, but they say nothing about keys or item shape. Without a shared discipline, two designers given the same entities produce different keys; a uniqueness rule is checked by a query followed by a write, which races; a list that grows without bound is packed into one item until it reaches the limit and loses writes; and nothing records a schema in a form a reviewer or an implementer can check.

## Decision

- **The `dynamodb-item-design` module holds the discipline,** tied to the `aws` ecosystem (`decision:2026-12-08-aws-is-registered-as-an-ecosystem`): `guideline:designing-item-schemas`, `pattern:item-schema-specification`, `pattern:sort-key-shapes` and `guardrail:unbounded-collections-inside-one-item`.
- **Selecting the module puts `datastore-dynamodb` in force** (`decision:2026-12-09-facets-make-technology-standards-composable`). How a paged read carries its position is a conditional part for each paging style, `paging-style-cursor` and `paging-style-limit-offset`; both are supported.
- **Keys come from access patterns, not from the list of entities,** and every sort-key pattern takes a shape from one catalogue (`dynamodb-item-design#access-first`, `dynamodb-item-design#from-the-catalogue`). A need no shape meets adds a shape to the catalogue.
- **Criteria are ranked by the kernel's trade-off tiers:** fixed guarantees (the size limit, one shape per sort-key pattern, structured fields, uniqueness by lock item) are never broken, and structured fields admit one exception, a verbatim copy of a message received from elsewhere, kept only for replay or audit and never read by its contents (`dynamodb-item-design#structured-fields-only`); firm qualities hold in the order given unless a recorded Decision sets one aside; flexible refinements yield first.
- **A value unique within a scope is claimed by its own lock item,** keyed by a UUID version 5 computed over a namespace minted for the uniqueness rule from the scope's UUID and the normalized value, and written in one transaction with the owning item on the condition that the lock is absent (`pattern:sort-key-shapes` § Unique Value Within a Scope). A lock that guards one entity's claim keeps the shapes it already had.
- **Each item shape is specified once,** in the form of `pattern:item-schema-specification`. The specification defines the item and nothing beyond it: where its data travels after it is written is no part of the item's definition.
- **An item more than one writer may change carries the version its conditional writes check,** from which its HTTP entity tag is derived, so HTTP's `ETag`/`If-Match` can guard it (`dynamodb-item-design#standard-fields`).

## Rationale

DynamoDB serves a read efficiently only through its keys, so a key chosen from the entity list rather than from how the data is read forces scans or a second index later. Naming the access patterns first, and choosing from a fixed catalogue of shapes, makes two designers converge and lets a reviewer compare a schema with a known shape instead of judging a new one. The catalogue is one home for the trade-offs between shapes, so they are weighed once rather than per table.

The fixed guarantees are the failures that cost a redesign and a backfill: an item that reaches the size limit loses writes, a uniqueness check by query races, and a serialized string cannot be queried or validated by any reader. Ranking the remaining qualities stops designers from trading them differently each time. The guardrail exists because the most common breach, a collection that grows inside one item, is easy to miss in review and costly to undo.

A lock per entity cannot say that a name is unique within a library system; the lock has to be keyed by the value itself. Putting the raw value in the key would carry its length and characters into the key and show it to anyone who reads keys, and the value may be personal data, such as an email address. A UUID version 5 of the scope and the normalized value is deterministic, so every writer derives the same lock, fixed in length, and a UUID like every other identifier in a key (`dynamodb-item-design#consistent-identifier-formats`); a namespace per rule keeps two rules over the same values apart. Its hash is SHA-1, but a collision would have to be crafted, and it could only refuse a value, never admit a duplicate. Normalizing before deriving the key is what makes values the rule treats as one collide.

The specification stops at the item because what a store's data feeds downstream changes for other reasons and on another owner's schedule than the item's shape; a destination written into the item's definition would tie the two together and force a placeholder wherever there is none. The version field is the one entity tags are derived from, so the store holds the value the HTTP layer exposes and no second token exists.

**When to revisit:** when a need arises that no catalogue shape meets and adding one proves contentious; when one table shared across services is put forward; when DynamoDB's limits change.

A verbatim received copy is excepted because its worth is that it is exactly what arrived: parsing it into fields would rewrite it, and nothing reads inside it, so no query or validation is lost. Allowing it only where a consumer's own record names it would leave each consumer to argue the exception again; stating it once with the rule keeps one home.

## Options Considered

### Access-first design from a catalogue of shapes, ranked by trade-off tiers (chosen)

**Advantages**

- Two designers converge on the same keys for the same access patterns.
- The costly failures are fixed guarantees, checked in review by a guardrail.
- One specification form per item shape, readable by implementers, reviewers and tools.

**Disadvantages**

- A designer must name every access pattern before choosing a key.
- A new kind of access means a change to the catalogue, which is slower than inventing a key in place.

### Keys designed per table, from the entities

**Advantages**

- No catalogue to learn.

**Disadvantages**

- Keys follow the entity list rather than the reads, and designs diverge between tables and designers.

### Leave item design to each implementation

**Advantages**

- No standard to maintain.

**Disadvantages**

- The size limit, racing uniqueness checks and unbounded collections are found in production rather than in review.

## Consequences

- Every new item shape is written as an item schema specification and reviewed with the guardrail.
- Lock items, not queries, enforce uniqueness across items. A uniqueness rule's lock item schema records its namespace and its normalization, and changing either is a migration that derives every lock again.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
