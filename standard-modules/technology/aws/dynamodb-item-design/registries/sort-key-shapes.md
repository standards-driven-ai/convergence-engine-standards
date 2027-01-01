---
registry_uuid: c2d567a7-f635-4939-b2a1-91fb10932d57
registry_slug: sort-key-shapes
title: "Sort-Key Shapes"
record_schema_version: 1
standing: active
governed_by:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
  - {record_kind: decision, record_uuid: b48d6828-2db4-4a4d-a965-05679d90b916, record_title: "DynamoDB sort-key shapes are a registered set, and writes are race-free by construction"}
---

# Sort-Key Shapes

The values an item schema specification's `sort_key_shape` takes (`pattern:item-schema-specification`), one for each shape of `pattern:sort-key-shapes`, which defines it under the section named; the set grows only by a shape added to that catalogue (`dynamodb-item-design#from-the-catalogue`). Why: `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns`.

| Value | Meaning |
| --- | --- |
| `single-static-item` | `pattern:sort-key-shapes` § 1. Single Static Item: one item per entity under a static key, loaded whole |
| `collection-of-independent-items` | `pattern:sort-key-shapes` § 2. Collection of Independent Items: a bounded set of items, each under its own identifier |
| `parent-and-child` | `pattern:sort-key-shapes` § 3. Parent and Child: children keyed under their parent |
| `multi-level-time-hierarchy` | `pattern:sort-key-shapes` § 4. Multi-Level Time Hierarchy: a time series kept at several levels or granularities |
| `parallel-independent-collections` | `pattern:sort-key-shapes` § 5. Parallel Independent Collections: separate top-level prefixes about one entity, keyed by the same variable |
| `discovery-without-known-partition-keys` | `pattern:sort-key-shapes` § 6. Discovery Without Known Partition Keys: bounded items found through a search index fed from the table |
| `generic-lock-across-entity-types` | `pattern:sort-key-shapes` § 7a. Generic Lock Across Entity Types: a lock item on a partition of its own |
| `lock-bound-to-one-entity-type` | `pattern:sort-key-shapes` § 7b. Lock Bound to One Entity Type: lock fields on the entity's primary item |
| `unique-value-within-a-scope` | `pattern:sort-key-shapes` § 7c. Unique Value Within a Scope: one lock item per value held, keyed by a UUID derived from the scope and the normalized value |
| `append-only-event-log` | `pattern:sort-key-shapes` § 8. Append-Only Event Log: entries only appended, ordered by when they occurred |
| `at-a-glance-overview-item` | `pattern:sort-key-shapes` § 9. At-a-Glance Overview Item: a bounded snapshot of what every frequent read needs |
