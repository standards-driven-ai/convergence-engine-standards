---
pattern_uuid: aec721bc-cc8a-4a82-9b0c-ce19451bdea1
pattern_slug: event-name-cardinality
title: "An Event Name States Its Payload's Cardinality"
record_schema_version: 2
scope: events-and-messaging
standing: active
pattern_type: naming-format
governed_by:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
---

# An Event Name States Its Payload's Cardinality

## Applies To

The entity segment of an event name that reports a change in an entity's life. The publisher chooses the name and states its choice in the event's contract; consumers read the name to know whether the payload holds one object or an array. Events are named as domain facts in the past tense, one type per meaning (`events-and-messaging#facts-not-commands`, `events-and-messaging#one-type-per-meaning`); this record adds only what the entity segment says.

## Shape

The rule applies to names of the form `{domain}.{entity}.{action}`: lowercase, words joined by hyphens, segments joined by dots. That form is the one the rule is written against; this record does not make it the required grammar of every event name.

| Entity segment | Payload | Used when |
| --- | --- | --- |
| Singular (`library.hold.updated`) | Exactly one entity object | Every change that reaches the system one entity at a time |
| Plural (`library.holds.updated`) | An array of entity objects | Only when the intent reaches the system as one genuine batch: one write, one request or one command touching many entities |

- `events-and-messaging#plural-means-batch` When several entities change through write paths that each take one entity, the default is one singular event per entity. Nobody wraps a single entity in an array to fit a plural name, and an internal write that happens to touch several entities is no reason to batch their events.
- `events-and-messaging#entry-point-granularity` What counts is the granularity of the write path as its caller reaches it (does the entry point accept one entity or a set?), not the granularity of the store's transaction: an atomic write of several items behind an entry point that takes one entity is not a batch.
- `events-and-messaging#reconciliation-is-plural` A reconciliation event, whose payload is meant to be the complete and authoritative set of one family of entities, counts as a genuine batch and takes the plural.
- `events-and-messaging#choice-in-contract` The publisher states its choice in the event's contract.
- `events-and-messaging#renaming-a-segment-breaks` Renaming any segment of an event's name is breaking: publish the new name beside the old until consumers have moved, then deprecate the old.

## Example

```text
library.hold.created        one hold placed through the single-hold endpoint
library.holds.updated       a branch closure moves every hold at that branch in one command
```

## Conformance Question

> Is the entity segment plural exactly when the payload is an array produced by one genuine batch at the entry point, or by a reconciliation of a full set, and singular otherwise?
