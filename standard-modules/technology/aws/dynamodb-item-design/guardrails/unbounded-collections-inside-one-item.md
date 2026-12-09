---
guardrail_uuid: a12f20b9-0dc7-4945-846c-6b0a88e0f4af
guardrail_slug: unbounded-collections-inside-one-item
title: "Unbounded Collections Inside One Item"
record_schema_version: 1
standing: active
review_pass: checklist
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
---

# Unbounded Collections Inside One Item

Does any DynamoDB item schema the change adds or alters hold, inside a single item, a collection whose size is not bounded by construction?

## Checklist

- List every repeated or list-typed field in each item schema the change adds or alters (`guideline:designing-item-schemas`).
- For each, confirm its largest size is bounded by construction (a closed set of slots, or a grain per item that the key enforces) and that its elements are always read together (`dynamodb-item-design#unknown-size-is-one-item-each`, `dynamodb-item-design#bounded-repeated-records`).
- Confirm no collection is stored as a serialized string (`dynamodb-item-design#structured-fields-only`).

## Findings

Per `pattern:review-findings`. A field that fails the bound check, or any collection stored as a serialized string, is `violation`.
