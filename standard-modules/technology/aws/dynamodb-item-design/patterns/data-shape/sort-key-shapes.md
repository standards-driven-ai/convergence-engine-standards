---
pattern_uuid: 01688536-0561-4f96-b19a-86812441d202
pattern_slug: sort-key-shapes
title: "Sort-Key Shape Catalogue"
record_schema_version: 1
scope: dynamodb-item-design
standing: active
pattern_type: data-shape
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
---

# Sort-Key Shape Catalogue

## Applies To

The shapes a DynamoDB item schema's keys take. A designer picks one of them for each new item schema (`guideline:designing-item-schemas`, `dynamodb-item-design#from-the-catalogue`); an implementer and a reviewer read the chosen shape to know how its items are written, read and paged. A need none of these shapes meets is added here as a new shape, never invented for one table. Upper-case words are literal segments; `<…>` marks a variable element, which is also stored as its own field.

## Shape

A shape's value, which an item schema specification names in `sort_key_shape`, is its heading in lower kebab case: `single-static-item`, `collection-of-independent-items`, `parent-and-child`, `multi-level-time-hierarchy`, `parallel-independent-collections`, `discovery-without-known-partition-keys`, `generic-lock-across-entity-types`, `lock-bound-to-one-entity-type`, `unique-value-within-a-scope`, `append-only-event-log`, `at-a-glance-overview-item`.

### 1. Single Static Item

- Key: `{CATEGORY}#{SUBCATEGORY}`, for example `MEMBER#PROFILE`.
- Use for: one item per entity, always loaded whole, updated seldom.
- Read by: exact get only.

### 2. Collection of Independent Items

- Key: `{ENTITY_TYPE}#<entity_uuid>`, for example `HOLD#<hold_uuid>`.
- Use for: a bounded set of items that live independently.
- Read by: prefix query to list, exact get for one, batch get for several known keys.
- Paging: clean.

### 3. Parent and Child

- Key: `{PARENT}#<parent_uuid>#{CHILD}#<child_uuid>`, for example `SHELF#<shelf_uuid>#BOOK#<book_uuid>`.
- Use for: children read under their parent.
- Paging: clean within one parent; across all parents the children cluster by parent, which pages poorly.

### 4. Multi-Level Time Hierarchy

- Key: `{ENTITY}#<entity_uuid>#{LEVEL}#{GRANULARITY}#YEAR#<year>#MONTH#<month>`.
- Use for: time series kept at several levels or granularities.
- Read by: prefix query at any level of the hierarchy.
- Each period's data is bounded. Paging is chronological.

### 5. Parallel Independent Collections

- Keys: separate top-level prefixes for related data about the same entity, keyed by the same variable, for example `BOOK_RECORD#<book_uuid>` and `BOOK_CIRCULATION#<book_uuid>`.
- Use for: related data with different update rates or access patterns that a list view shows side by side.
- Read by: parallel queries with equal limits, whose pages line up one for one; the application zips the results by the shared variable.
- Paging: clean for each collection.

### 6. Discovery Without Known Partition Keys

- Keys: individual bounded items in shape 2.
- Use for: browsing, search and filtering on several attributes beyond what secondary indexes serve.
- Read by: a search index fed from the table returns keys only; a batch get then fetches the bodies from the table, which stays the one source of each item. Latency has two stages.

### 7. Lock Items

Chosen by the reach of the lock.

#### 7a. Generic Lock Across Entity Types

- Partition key: `<ENTITY_CLASS>_LOCK#<scope_uuid>`, on a partition of its own. Sort key: `<VARIANT>_LOCK`.
- Put with the condition `attribute_not_exists(PK) AND attribute_not_exists(SK)` in one `TransactWriteItems` call together with the items the lock protects. If the condition fails, the lock is already held and the transaction writes nothing.
- Deleted when the work is cancelled; on success, kept or deleted as the entity's rules say.

#### 7b. Lock Bound to One Entity Type

- Lock fields sit on the entity's primary item.
- Claimed by a conditional `UpdateItem` whose condition admits every legitimate way to claim, for example `status = available OR (status = reserved AND expires_at < now)`.
- Released or cleaned up by a conditional update that matches the stored expiry, so a stale clean-up fails without harm.

#### 7c. Unique Value Within a Scope

- Use for: a value that must be unique within a scope, such as a branch's name within its library system or a member's email address within the service; one lock item per value held.
- Partition key: `<VALUE_KIND>_LOCK#<value_lock_uuid>`, on a partition of its own. Sort key: `<VALUE_KIND>_LOCK`. For example `BRANCH_NAME_LOCK#<branch_name_lock_uuid>` and `BRANCH_NAME_LOCK`.
- `value_lock_uuid` is a UUID version 5, a SHA-1 hash of a namespace and a name (IETF, "RFC 9562: Universally Unique IDentifiers (UUIDs)" § 5.5, https://www.rfc-editor.org/rfc/rfc9562.html), computed over the rule's namespace from `<scope_uuid>#<normalized_value>`, encoded as UTF-8, with the scope's UUID in lowercase canonical form; a value unique across the whole service takes the normalized value alone. The same scope and the same normalized value always give the same key, any other give another, and the key is a UUID like every other key element, whatever the value's length or characters, and never shows the value.
- The namespace is a UUID minted once for the uniqueness rule and never reused or changed. The normalization (for example Unicode NFC, case folding, and trimming and collapsing white space) is what makes two values the rule treats as one give one string. Both are written in the lock's item schema specification (`pattern:item-schema-specification`); changing either changes every key, so it is a migration that derives every lock again.
- Fields: the key's `value_lock_uuid` under its own name (`branch_name_lock_uuid`), `scope_uuid` under the scope's name (`library_system_uuid`), the normalized value under the value's name (`branch_name`), and the UUID of the item that holds the value (`branch_uuid`), so a lock can be traced to its owner and released by it.
- Written in one `TransactWriteItems` call together with the owning item: the lock is a `Put` with the condition `attribute_not_exists(PK)`, and the owning item's write carries its own condition. If the lock's condition fails, the value is taken in that scope and the transaction writes nothing: DynamoDB cancels the whole call and reports `ConditionalCheckFailed` as the lock's cancellation reason (AWS, "TransactWriteItems" (Amazon DynamoDB API Reference), https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html, read 2026-12-09).
- A change of the value is one transaction: delete the old lock, on the condition that it names this owner; put the new one, on the condition that it is absent; and update the owning item. A change that leaves the normalized value as it was writes no lock, since one transaction may not act twice on one item (AWS, "TransactWriteItems" (Amazon DynamoDB API Reference), https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html, read 2026-12-09). Removing the owner deletes its lock in the same transaction, unless the entity's rules keep the value reserved.

A conditional write sees only the item it writes, so uniqueness is enforced by these items; a query followed by a write races.

### 8. Append-Only Event Log

- Partition key: `<ENTITY>#<entity_uuid>`. Sort key: `EVENT#<occurred_at>#<event_uuid>`.
- Items are only appended. Current state lives on the entity's canonical item, never in the log.
- Each entry is told apart by structured fields: `event_name`, `event_source`, `actor_user_uuid`, `source_reference_uuid`, `external_event_ref`. Never a free-form details field, and never `*_before` or `*_after` snapshot fields, which go stale between read and write.
- An outside provider's identifier sits in `external_event_ref`, distinct from the generated `event_uuid`.
- No de-duplication at write time: duplicates share `external_event_ref` and readers of the log remove them; correctness rests on conditional writes to the canonical items.
- One chronological log by default. A prefix per provider only when chronological access per provider is needed and a search index cannot serve it more cheaply.

### 9. At-a-Glance Overview Item

- Key: an overview prefix, for example `HOLD_OVERVIEW#LIFECYCLE`.
- Holds the small, bounded fields every frequent read needs: status and sub-statuses, key dates, primary references. It is a snapshot for reading; the items that produce its values stay canonical.
- Only small bounded items sit under the overview prefix; unbounded collections are siblings, and the prefix is audited from time to time for growth.
- A canonical write and its overview update go in one `TransactWriteItems`.
- It denormalizes only real state: a write that produces no change updates nothing. It stores intrinsic state, never the vocabulary of a screen, which is derived when read.

## Example

A library's hold, using shapes 2, 7a and 8:

```text
PK                         SK
BRANCH#<branch_uuid>       HOLD#<hold_uuid>
HOLD_LOCK#<book_uuid>      COPY_LOCK
HOLD#<hold_uuid>           EVENT#2026-03-02T10:15:00Z#<event_uuid>
```

## Conformance Question

> Does every sort-key pattern of the schema follow exactly one shape of this catalogue, with its variable elements also stored as fields?
