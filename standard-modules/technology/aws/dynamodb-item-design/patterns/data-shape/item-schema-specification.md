---
pattern_uuid: 33fc3ea0-878a-4098-ab17-8f13d3ab2ab3
pattern_slug: item-schema-specification
title: "Item Schema Specification"
record_schema_version: 2
scope: dynamodb-item-design
standing: active
pattern_type: data-shape
governed_by:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
---

# Item Schema Specification

## Applies To

The document that specifies one DynamoDB item shape, that is one sort-key pattern. The designer of the schema writes it; implementers, reviewers and the tools that build keys read it. There is one specification per sort-key pattern. Its front matter alone must give a reader the complete schema; the body explains it.

## Shape

### Front Matter

Every parameter is required unless marked optional.

| Parameter | Holds |
| --- | --- |
| `table` | The table the items live in |
| `partition_key_pattern` | The partition-key pattern, variables in angle brackets |
| `sort_key_pattern` | The sort-key pattern, variables in angle brackets |
| `sort_key_shape` | The shape it takes from `pattern:sort-key-shapes`: a value of `registry:sort-key-shapes` |
| `fields` | Each field: `name`; `type`, one of `STRING`, `INTEGER`, `NUMERIC`, `BOOLEAN`, `TIMESTAMP`, `DATE`, `RECORD`; an optional `description`; and, for a `RECORD`, its nested `fields` in the same form |
| `variable_elements` | Optional. The variable elements of the keys |

### Body, in Order

1. **Title:** the sort-key prefix in upper snake case.
2. **Purpose:** what an item represents, who writes it and who reads it.
3. **Sort-key pattern.**
4. **Item schema:** a block with one line per field, `field: TYPE (description)`. The standard fields every item carries are referenced, not listed.
5. **Variable elements:** present only when the front matter declares them; for each, what it identifies and where its value comes from.
6. **Access patterns:** each named, with its partition key, its sort key as an exact value or a prefix, and what it returns.
7. **Design rationale:** each choice as a bold question followed by why it was made.

## Example

```markdown
---
table: library-holds
partition_key_pattern: "BRANCH#<branch_uuid>"
sort_key_pattern: "HOLD#<hold_uuid>"
sort_key_shape: collection-of-independent-items
fields:
  - {name: hold_uuid, type: STRING}
  - {name: book_uuid, type: STRING}
  - {name: member_uuid, type: STRING}
  - {name: placed_at, type: TIMESTAMP}
  - {name: pickup, type: RECORD, fields: [{name: shelf_code, type: STRING}, {name: ready_on, type: DATE}]}
variable_elements: [branch_uuid, hold_uuid]
---

# HOLD

## Purpose
One member's hold on one book at a branch. Written by the holds service; read by the holds service and the branch desk.

## Sort-Key Pattern
`HOLD#<hold_uuid>`

## Item Schema
    hold_uuid: STRING (the hold)
    book_uuid: STRING (the book held)
    member_uuid: STRING (the member who placed it)
    placed_at: TIMESTAMP (when it was placed)
    pickup: RECORD (where and from when it can be collected)
    Standard fields: per the standard item fields.

## Variable Elements
- `branch_uuid`: the branch holding the copy; from the request path.
- `hold_uuid`: the hold; minted when the hold is placed.

## Access Patterns
- List a branch's holds: `BRANCH#<branch_uuid>`, prefix `HOLD#`; returns every hold at the branch.
- Get one hold: `BRANCH#<branch_uuid>`, exact `HOLD#<hold_uuid>`; returns the hold.

## Design Rationale
**Why one item per hold?** Holds are independent and their number per branch is not bounded.

```

## Conformance Question

> Does the specification cover exactly one sort-key pattern, give every required front-matter parameter, and hold the body sections that apply in the order this pattern lists?
