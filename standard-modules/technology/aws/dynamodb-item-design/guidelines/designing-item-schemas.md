---
guideline_uuid: 3dace6fb-e360-44c3-9f9c-48693a2cb849
guideline_slug: designing-item-schemas
title: "Designing DynamoDB Item Schemas"
record_schema_version: 2
standing: active
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
governed_by:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
  - {record_kind: decision, record_uuid: b48d6828-2db4-4a4d-a965-05679d90b916, record_title: "DynamoDB item design gives the rules it relied on a home of their own"}
---

# Designing DynamoDB Item Schemas

How a DynamoDB item schema is designed, or materially revised, and how to choose between two designs that both work. Read it before adding a sort-key pattern, changing what an item holds, or splitting or combining item shapes. Writes are race-free by construction (`dynamodb-item-design#race-free-writes`). Each schema is written down as `pattern:item-schema-specification`. Why: `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns`.

Each statement carries a permanent identifier, written `dynamodb-item-design#{words}`.

## Where It Applies

- `dynamodb-item-design#scope` These rules govern every table a service designs and owns. They do not govern tables a third party manages, sandboxes, local caches, raw event sinks, items whose shape an outside system dictates, or transient state such as sessions and rate counters.
- `dynamodb-item-design#shapes-share-a-table` Several item shapes may share one table; each is told apart by its own sort-key pattern.

## Design From the Access Patterns

- `dynamodb-item-design#access-first` Keys are chosen from how the data is read, not from the list of entities. Name each access pattern first, then pick the key that serves the primary one. The usual forms: a single item under a static key; a collection read by prefix and drilled into by exact key (`HOLD#<hold_uuid>`); a hierarchy with several variable elements; a time series whose time parts sit in the key and are ranged by prefix.
- `dynamodb-item-design#from-the-catalogue` A schema takes its sort-key shape from `pattern:sort-key-shapes`. A need no shape there meets is met by adding a shape to the catalogue, never by inventing one for a single table: designers weigh the shapes against each other, so they stay in one place.
- `dynamodb-item-design#batch-get-for-known-keys` A batch get serves several entities whose keys are already known; ranges and filters are queries.

## The Trade-Off Tiers

Criteria are sorted by the kernel's `registry:trade-off-tiers`: a fixed guarantee is never broken, a firm quality holds unless a recorded Decision sets it aside and the qualities rank in the order given, and a flexible refinement yields first.

### Fixed Guarantees

- `dynamodb-item-design#under-the-size-limit` Every item stays under DynamoDB's 400 KB item limit under every circumstance, expected or not. Reaching the limit loses writes and forces a redesign and a backfill. Data that could grow past it is spread across several items by a variable element in the sort key.
- `dynamodb-item-design#one-pattern-one-shape` One sort-key pattern holds exactly one item shape. A pattern that holds two shapes leaves every reader of an item guessing which shape it has.
- `dynamodb-item-design#structured-fields-only` Every field is structured. Nested data is a nested record or a repeated record, never a serialized string such as JSON: no reader can query or validate inside a string, and its contents escape the schema. The one exception is a verbatim copy of a message received from elsewhere, kept only for replay or audit and never queried or read by its contents.
- `dynamodb-item-design#standard-fields` Every item carries the standard fields: its keys, the standard timestamps, and, on an item more than one writer may change, the version its conditional writes check and its entity tag is derived from (an HTTP entity tag, where the item is served over HTTP).
- `dynamodb-item-design#one-concept-one-name` `naming-rules#one-name-system-wide` holds across every item shape of the table, and field names are spelled out (`naming-rules#spell-out`).
- `dynamodb-item-design#key-matches-primary-access` The sort-key pattern serves the item's primary access pattern.
- `dynamodb-item-design#race-free-writes` A write that depends on what is stored is race-free by construction (`persisted-state#race-free-writes`): in DynamoDB its check travels with it as a conditional write or a transaction, never as a read followed by a write. A conditional write sees only the item it writes, so a check that spans items is made by an item written in the same transaction. This module relies on the general rule because DynamoDB offers no lock a client can hold across a read and a later write: a value read first can be changed by another writer before the write lands, and only a condition evaluated as part of the write is decided against what is stored at that moment.
- `dynamodb-item-design#uniqueness-by-lock-item` A value that must be unique across items is claimed by a lock item written in the same transaction as the items it protects, with a condition that the lock does not already exist (`pattern:sort-key-shapes` § Lock Items). A value unique within a scope, such as a name, is locked under a key derived from the scope and the normalized value (`pattern:sort-key-shapes` § Unique Value Within a Scope). A query followed by a write is never a uniqueness check.

### Firm Qualities, in Order

1. `dynamodb-item-design#catalogue-shape-for-primary-access` Choose the catalogue shape that serves the primary access pattern.
2. `dynamodb-item-design#separate-prefixes-for-paging` Where people page through results and one shared prefix would interleave item types across pages (results come back in lexicographic sort-key order), give each type its own top-level prefix keyed by the same variable. Query them in parallel with the same limit and zip the results by that variable.
3. `dynamodb-item-design#split-by-update-rate` Split a schema when parts of it change at rates about three times apart or more, when their primary access patterns differ, when paging over the combined form would interleave types, or when the parts are expected to evolve on their own. Data whose rates sit within about three times, or that is always rewritten together, may stay combined. A split by update rate also lets a cache keep the stable part longer.
4. `dynamodb-item-design#consistent-identifier-formats` Identifier formats inside sort keys are the same across shapes, so batch gets compose across them.
5. `dynamodb-item-design#unknown-size-is-one-item-each` A collection of unknown size is stored as one item per element, with a variable sort-key element; it never lives as a repeated field inside one item (`guardrail:unbounded-collections-inside-one-item`).
6. `dynamodb-item-design#one-kind-per-item` Each item holds one kind of data.
7. `dynamodb-item-design#descriptive-sort-keys` Sort keys are descriptive and hierarchical: the first segment names the schema, and generic segments such as `DETAILS`, `DATA` or `INFO`, and abbreviations, are not used.

### Flexible Refinements

- `dynamodb-item-design#nested-records-group` Fields always read and written together are grouped in a nested record named for the real domain thing they describe (`address`, `opening_hours`), as `naming-rules#group-under-parent` requires, and never merely because their names share a prefix.
- `dynamodb-item-design#bounded-repeated-records` A repeated nested record is used only when its size is bounded and its elements are always read together; otherwise its elements are spread across items.
- `dynamodb-item-design#time-in-key-and-field` Time components are explicit both in the sort key and as fields.
- `dynamodb-item-design#key-elements-as-fields` Every variable element of a key (an identifier, a year, a month) is also stored as its own field, time parts as integers, so no reader ever parses a key.
- `dynamodb-item-design#key-casing` Sort-key segments are upper case; fields are `snake_case`.

## Shaping What an Item Holds

A missing optional part of an entity follows `persisted-state#absence-over-sentinels`. In an item, the part's attribute, or its whole nested map, is left off the item, or a state field on the item says the part is missing. This module relies on the general rule because DynamoDB keeps no schema for an item's attributes: a reader, a filter or a condition expression learns that a part is missing only from the attribute's absence (`attribute_not_exists`), and a stored stand-in value passes every such test as real data.

- `dynamodb-item-design#conditional-sub-records` Variation in a few fields of one small record is carried by a sub-record present only for its discriminator value, never by one record padded with every variant's fields left null. Variation in the whole shape takes a distinct sort key per shape.
- `dynamodb-item-design#external-identifiers` An identifier from an outside system sits inside the record that already groups that provider's data. On a schema that concerns one provider only, it is a plain field; on a schema that spans providers, it is a top-level field naming it as the external event's identifier.
- `dynamodb-item-design#named-slots` A small fixed set of slots (the parties to an agreement, the seats at a table) is held as one item with one named record per slot, an absent record meaning the slot is unfilled. Move to one item per relation once there are more than roughly ten to fifteen slots, once a query asks for one slot alone, or once slots' lifecycles part.
- `dynamodb-item-design#integration-items-are-evidence` An item holding an outside integration's state is written only once that integration has actually run for the entity; no placeholder items. An integration still to come is reserved as a documented slot in the schema, with no items written.

## Weighing the Trade-Offs

| Concern | Weighs heavily when | Weighs little when |
| --- | --- | --- |
| How results paginate | Result sets of a hundred items or more; list views | Sets under about fifty; detail views |
| Separating by update rate | Rates far apart; high write volume | Rates close; low volume |
| Several parallel queries over one combined query | Access patterns differ and paging matters | One access pattern; no paging |
| Granular schemas | Boundaries are clear and the parts must evolve separately | The parts always change together |
| Batch get | Several entities with known keys | Ranges or filters |

A worked case: a branch's slowly changing details and its monthly circulation figures are two top-level prefixes, both keyed by the branch's UUID. The list view queries both with the same limit and zips the pages by branch; the detail view fetches the two items in one batch get.
