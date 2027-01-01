---
decision_uuid: 53681541-d3e9-4820-a6c7-5140348ec05e
decision_slug: 2027-01-01-sort-key-shapes-race-free-writes-and-one-type-per-meaning-are-in-force
title: "The sort-key shape registry, race-free writes and one type per meaning are in force"
record_schema_version: 1
scope: repository
decided_on: 2027-01-01
concerns: [standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T01:54:54Z"}
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
related_paths: [standard-modules/technology/aws/dynamodb-item-design/registries/sort-key-shapes.md, standard-modules/technology/aws/dynamodb-item-design/guidelines/designing-item-schemas.md, standard-modules/technology/general/events-and-messaging/patterns/data-shape/event-payload-floor.md]
---

# The sort-key shape registry, race-free writes and one type per meaning are in force

## Challenge Statement

The post-launch review's second round found three things the technology modules used without a home:

- **The values of `sort_key_shape`.** An item schema specification names the sort-key shape it takes (`pattern:item-schema-specification`), but the values were listed in the patterns that used them, not in one registered set.
- **Race-free writes in DynamoDB.** The `dynamodb-item-design` guideline's introduction cited the uniqueness rule for race-free writes, and no statement of its own held them.
- **One event type per meaning.** `pattern:event-name-cardinality` asked for one type per meaning and cited `events-and-messaging#facts-not-commands`, which says something else.

Each now has a home: `registry:sort-key-shapes`, `dynamodb-item-design#race-free-writes` and `events-and-messaging#one-type-per-meaning`. They were made active under their modules' existing Decisions, `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns` and `decision:2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling`, neither of which names them.

## Decision

- **`registry:sort-key-shapes`** is in force: the values an item schema specification's `sort_key_shape` takes, one for each shape of `pattern:sort-key-shapes`, growing only by a shape added to that catalogue.
- **`dynamodb-item-design#race-free-writes`** is in force: in DynamoDB, a write that depends on what is stored carries its check as a conditional write or a transaction, and a check that spans items is made by an item written in the same transaction.
- **`events-and-messaging#one-type-per-meaning`** is in force: an event type has one meaning, one kind of fact, never two told apart by a field of its payload.
- Each is governed by this Decision beside its module's own.

## Rationale

Each gives one home to something the modules already relied on. A value set kept in the patterns that use it drifts between them; a registry holds it once (`principle:vocabularies-are-closed-registered-sets`, `principle:single-home-per-fact`). A statement cited for a rule it does not state leaves the rule unstated; each rule now has the statement its citations mean. None changes what the modules' Decisions ruled, so they are backed here rather than by reopening those Decisions.

**When to revisit:** if a sort-key shape is added without its registry value, or a module Decision is reopened and comes to name one of these itself.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `registry:sort-key-shapes`, `guideline:designing-item-schemas` and `pattern:event-payload-floor` name this Decision in `governed_by`.
- A new sort-key shape adds its value to the registry in the same change.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
