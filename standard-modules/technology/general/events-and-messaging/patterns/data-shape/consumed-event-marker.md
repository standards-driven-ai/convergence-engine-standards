---
pattern_uuid: d7c4a3bd-903b-4036-804b-832fdc11f857
pattern_slug: consumed-event-marker
title: "Consumed-Event Marker"
record_schema_version: 1
scope: events-and-messaging
standing: active
pattern_type: data-shape
related_records:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
---

# Consumed-Event Marker

## Applies To

The record a consumer writes in its own store to prove it has processed an event, so that a second delivery, an operator's replay or a re-run workflow does nothing. Every consumer writes it; the consumer itself reads it, through the failure of its conditional write. It extends `software-implementation-convergence-engine:guideline:data-state-and-precision` § State and Concurrency, which requires a durable marker keyed by event id, with the marker's identity, fields and write. Where the check sits and how long the marker lives is `guideline:placing-the-idempotency-check`. The shape holds for any store and any transport; what holds only for one store or one transport is in this module's conditional part for that facet (`registry:facets`).

## Shape

### Identity

- `events-and-messaging#marker-keyed-by-event-uuid` A marker is identified by the payload's `event_uuid` (`pattern:event-payload-floor`), never by an identifier the transport assigns, which can change between deliveries of one fact. It sits in the consumer's own store, beside the effects it guards, and the consumer's marker schema declares where.

### Fields

| Field | Holds |
| --- | --- |
| `event_uuid` | The payload's `event_uuid` |
| `event_source` | The event's source (`pattern:event-source-names`) |
| `event_name` | The event's name (`pattern:event-name-cardinality`) |
| `handling_status` | `handled` once the consumer's effects are written; `claimed` while a consumer holds the event under `events-and-messaging#claim-marker` |
| `consumed_at` | When the consumer finished handling it, in ISO 8601 with its offset; present once `handled` |
| `claim_expires_at` | When a claim lapses (`events-and-messaging#claim-expiry`); present only while `claimed` |
| `event_payload` | The event's payload, stored as received, byte for byte, as one opaque string, so that replay and audit keep it exactly |
| `expires_at` | When the marker expires; 90 days after writing by default (`guideline:placing-the-idempotency-check`) |

- `events-and-messaging#marker-payload-opaque` `event_payload` is an operational copy kept for replay and audit, and is never queried or read by its contents. It is the one sanctioned exception, for this record, to any rule of the consumer's store that every persisted field is structured.

### Write

- `events-and-messaging#marker-with-effects` The marker is written in the same transaction as the consumer's effects, never on its own at the consumer's entry ahead of them. A failed effect then leaves no marker, and the retry does the work again; a marker written first would make the retry exit as a duplicate and lose the effect.
- `events-and-messaging#marker-conditional-write` The marker's write carries the condition that no marker with its identity exists, inside that one atomic transaction, never as a read followed by a write. A consumer may read the marker first to skip work it can see is done; that read saves work and is never the check.
- `events-and-messaging#marker-duplicate-exits` A failed marker condition means a duplicate: the transaction has written none of the effects; acknowledge the event and stop. Any other error propagates, so that delivery retries.
- `events-and-messaging#marker-upstream-identity` Where a fact begins at an external party that may report it more than once, whatever carries it in, the publisher derives `event_uuid` from the party's own identity for the fact, or deduplicates on that identity before publishing, so that every report of one fact carries one `event_uuid`. The event's contract names the identity it rests on.

### When an Effect Cannot Share the Transaction

- `events-and-messaging#claim-marker` Where an effect cannot share a transaction with the marker, because it lands in another store or is a call outside the consumer (a notification sent, a further event published, another service called), the consumer claims the event before any effect: it writes the marker with `handling_status` `claimed` and a `claim_expires_at`, on the condition that no marker with its identity exists or that the one there is a claim whose expiry has passed.
- `events-and-messaging#claim-handled-or-released` Once every effect has succeeded, the consumer marks the marker `handled`, setting `consumed_at` and clearing `claim_expires_at`, in the same transaction as the effects that can share one. If an effect fails, it releases the claim by deleting the marker and lets the error propagate, so that delivery retries. Both writes carry the condition that the claim is still its own, its `claim_expires_at` unchanged, so a holder whose claim has lapsed and been taken changes nothing.
- `events-and-messaging#claim-held-retries` A delivery that meets a `handled` marker is a duplicate (`events-and-messaging#marker-duplicate-exits`). One that meets a claim not yet expired fails and lets delivery retry, never acknowledging the event, since the holder may still fail.
- `events-and-messaging#claim-expiry` A claim's expiry is set beyond the longest the consumer's work can take, its time limit with a margin, so a live holder keeps its claim. Once the expiry passes, a retry may claim the event and run the work again, including work a crashed holder had partly done.
- `events-and-messaging#effect-idempotent-on-own-key` Every effect made under a claim is therefore idempotent on its own key, derived from `event_uuid`: a write to another store is conditioned on that key, and a call outside passes it as the receiving party's idempotency key, so a second run changes nothing. A party that accepts no such key is named in the consumer's design as one that may receive an effect twice.

## Example

In JSON:

```json
{
  "event_uuid": "a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36",
  "event_source": "acme.circulation",
  "event_name": "library.hold.created",
  "handling_status": "handled",
  "consumed_at": "2025-11-18T09:42:02Z",
  "event_payload": "{\"event_uuid\":\"a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36\",\"schema_version\":1,\"occurred_at\":\"2025-11-18T09:42:00Z\",\"hold_uuid\":\"e2b7d4a1-3c5f-4e6a-9b8d-7f0e1a2c3b45\"}",
  "expires_at": "2026-02-16T09:42:02Z"
}
```

## Conformance Question

> Is the marker identified by the payload's `event_uuid`, does it carry every field above with the payload stored verbatim as one string, and is it written only if absent, in the same transaction as the consumer's effects; or, where an effect cannot share that transaction, is the event claimed with an expiry before any effect, marked handled on success, released on failure, and is every effect made under the claim idempotent on its own key?
