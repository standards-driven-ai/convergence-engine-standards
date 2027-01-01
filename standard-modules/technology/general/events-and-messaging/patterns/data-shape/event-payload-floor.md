---
pattern_uuid: 0295ac4e-9e9d-48f8-805e-ed0a0cb2b3b7
pattern_slug: event-payload-floor
title: "The Event Payload Floor"
record_schema_version: 2
scope: events-and-messaging
standing: active
pattern_type: data-shape
governed_by:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
  - {record_kind: decision, record_uuid: 53681541-d3e9-4820-a6c7-5140348ec05e, record_title: "The sort-key shape registry, race-free writes and one type per meaning are in force"}
---

# The Event Payload Floor

## Applies To

The fields every published event's payload builds on, whatever the event type. The producer declares each event type's full payload in its contract, and that payload conforms to this floor; every consumer may rely on it. The floor is stated without a transport or a payload format; what holds only for one is in this module's conditional part for that facet (`registry:facets`). It names what every payload carries: a schema version, an event id, an occurrence time and the values the event fixes. The event's source and name follow their own patterns (`pattern:event-source-names`, `pattern:event-name-cardinality`).

## Shape

| Field | Holds | Present |
| --- | --- | --- |
| `event_uuid` | The event's identifier, minted once by the producer when the fact is recorded and carried unchanged by every delivery, redelivery and replay of that fact | Always |
| `schema_version` | The version of this event type's payload schema, an integer that the event's contract declares | Always |
| `occurred_at` | When the event happened at its source, as an ISO 8601 time with its offset | Always |
| `entity_uuid` | The identifier of the entity the event concerns | Recommended, where an entity is concerned |
| `task_type` | The kind of work the event is about | Recommended, where the event reports on work |
| `error_message` | What went wrong | Recommended, on failure events |
| `transaction_uuid` | The transaction record the event correlates to | Recommended, where there is one |
| the values the event fixes | The facts a consumer needs to act | As the contract declares |

- `events-and-messaging#identity-in-payload` The event's identity and schema version (`persisted-state#schema-version-carried`) travel in the payload, never only in the transport's envelope: a transport may assign a new envelope identifier each time it delivers or a producer relays, and a consumer must see the same `event_uuid` for the same fact whatever carried it.
- `events-and-messaging#unknown-schema-version-rejected` A consumer that receives a `schema_version` it does not know rejects the event loudly, to its dead-letter queue, rather than guessing at its shape (`persisted-state#unknown-schema-version-rejected`).
- `events-and-messaging#recommended-names-exact` Where a recommended field applies, it takes exactly the name above.
- `events-and-messaging#self-contained` A payload is self-contained: a consumer acts on it without calling the publisher back. Assume several consumers, and never shape a payload around one of them.
- `events-and-messaging#facts-not-commands` An event states a fact in the past tense, never a command. A command goes to the service that carries it out, never onto the bus.
- `events-and-messaging#one-type-per-meaning` An event type has one meaning: one kind of fact, never two kinds told apart by a field of its payload, so a consumer subscribes to exactly the facts it acts on.

## Example

In JSON:

```json
{
  "event_uuid": "a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36",
  "schema_version": 1,
  "occurred_at": "2025-11-18T09:42:00Z",
  "batch_uuid": "5e2a7c91-0d4b-4f6e-a8c3-9b1d2e7f0a64",
  "task_type": "resize-cover-images",
  "task_status": "completed",
  "entity_uuid": "c1f0e7a2-5d48-4b3e-9a61-7e2d0b8f4c19",
  "transaction_uuid": "7d3e9b0f-1a2c-4e5d-b6f7-8a9c0d1e2f34"
}
```

## Conformance Question

> Does the payload carry `event_uuid`, `schema_version` and `occurred_at`, use the recommended names wherever they apply, and hold every value a consumer needs without calling the publisher back?
