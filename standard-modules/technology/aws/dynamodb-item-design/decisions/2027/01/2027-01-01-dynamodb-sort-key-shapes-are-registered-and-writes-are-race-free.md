---
decision_uuid: b48d6828-2db4-4a4d-a965-05679d90b916
decision_slug: 2027-01-01-dynamodb-sort-key-shapes-are-registered-and-writes-are-race-free
title: "DynamoDB sort-key shapes are a registered set, and writes are race-free by construction"
record_schema_version: 1
scope: dynamodb-item-design
decided_on: 2027-01-01
concerns: [standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T20:42:37Z"}
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
related_paths: [standard-modules/technology/aws/dynamodb-item-design/registries/sort-key-shapes.md, standard-modules/technology/aws/dynamodb-item-design/guidelines/designing-item-schemas.md]
---

# DynamoDB sort-key shapes are a registered set, and writes are race-free by construction

## Challenge Statement

Two things this module used had no home of their own:

- **The values of `sort_key_shape`.** An item schema specification names the sort-key shape it takes (`pattern:item-schema-specification`), but the values were listed in the patterns that used them, not in one registered set.
- **Race-free writes.** The guideline's introduction cited the uniqueness rule for race-free writes, and no statement of its own held them.

Each now has a home, `registry:sort-key-shapes` and `dynamodb-item-design#race-free-writes`. `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns`, the module's own Decision, names neither.

## Decision

- **`registry:sort-key-shapes`** is in force: the values an item schema specification's `sort_key_shape` takes, one for each shape of `pattern:sort-key-shapes`, growing only by a shape added to that catalogue.
- **`dynamodb-item-design#race-free-writes`** is in force: a write that depends on what is stored carries its check as a conditional write or a transaction, and a check that spans items is made by an item written in the same transaction.
- Each is governed by this Decision beside the module's own.

## Rationale

Each gives one home to something the module already relied on. A value set kept in the patterns that use it drifts between them; a registry holds it once (`principle:vocabularies-are-closed-registered-sets`, `principle:single-home-per-fact`). A statement cited for a rule it does not state leaves the rule unstated; race-free writes now have the statement their citations mean. Neither changes what the module's Decision ruled, so both are backed here rather than by reopening it.

**When to revisit:** if a sort-key shape is added without its registry value, or the module's Decision is reopened and comes to name either itself.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `registry:sort-key-shapes` and `guideline:designing-item-schemas` name this Decision in `governed_by`.
- A new sort-key shape adds its value to the registry in the same change.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
