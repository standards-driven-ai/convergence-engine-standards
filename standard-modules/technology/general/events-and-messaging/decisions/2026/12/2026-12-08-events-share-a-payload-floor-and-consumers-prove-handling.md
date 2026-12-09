---
decision_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6
decision_slug: 2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling
title: "Events share a payload floor and named sources, and every consumer proves it handled an event"
record_schema_version: 1
scope: events-and-messaging
decided_on: 2026-12-08
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: fb608904-f9a9-49f9-814c-553fc22161a9, record_title: "Fail Loud, Never Silent Loss"}
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
related_paths: [standard-modules/technology/general/events-and-messaging]
---

# Events share a payload floor and named sources, and every consumer proves it handled an event

## Challenge Statement

When one service learns another's facts through events, every producer and consumer must agree on what a payload carries and how a duplicate is recognized. `software-design-convergence-engine:guideline:data-contracts-and-validation` § Events and messages requires facts named in the past tense, a typed payload with a schema version, an event id, an occurrence time and the values the event fixes, at-least-once delivery, and idempotent consumers. It does not name those fields, does not say how an event's source is formed or when a name is plural, and does not say what a consumer writes to prove it handled an event, where that check sits or how long the proof is kept. Each service would answer differently, and a consumer of two producers would need two ways to read an event and two ways to deduplicate it.

## Decision

- **The `events-and-messaging` module holds the shared rules:** `pattern:event-payload-floor`, `pattern:event-name-cardinality`, `pattern:event-source-names`, `pattern:consumed-event-marker` and `guideline:placing-the-idempotency-check`.
- **The event id and schema version travel in the payload,** as `event_uuid` and `schema_version`, beside `occurred_at` (`events-and-messaging#identity-in-payload`). The producer mints `event_uuid` once per fact; every delivery, redelivery and replay carries it unchanged.
- **A consumer proves it handled an event** with a marker keyed by the payload's `event_uuid`, written on the condition that it is absent in the same transaction as the consumer's effects, never at entry ahead of them; a failed condition means a duplicate, acknowledged with no effect (`pattern:consumed-event-marker`). A marker lives 90 days by default and only ever longer.
- **Where an effect cannot share that transaction** (another store, or a call outside the consumer), the consumer claims the event with an expiry before any effect, marks it handled on success and releases it on failure; since a retry after the expiry may run the work again, every effect made under a claim is idempotent on its own key. How the transaction and the claim are written in DynamoDB is the conditional part for `datastore-dynamodb`.
- **A source is the organization's prefix and the owning service's name;** an event that begins at an external party, whatever carries it in, is first published under `{org-prefix}.external-{party}` and again by the owning service once reconciled. An entity segment is plural only for a genuine batch at the entry point or a reconciliation of a full set.
- **The marker names its fields after the event, not after a transport:** `event_uuid`, `event_source`, `event_name`, `handling_status`, `consumed_at`, `claim_expires_at`, `event_payload` and `expires_at`. `event_name` holds the name `pattern:event-name-cardinality` defines and keeps that one name wherever the value travels (`naming-rules#one-name-system-wide`); `event_source` is qualified for the same reason (`naming-rules#entity-qualified`).
- **The core assumes no store, transport or payload format.** What holds only on DynamoDB is a conditional part for `datastore-dynamodb`, which cites `dynamodb-item-design`; what holds only on Amazon EventBridge is a conditional part for `event-transport-eventbridge` (`decision:2026-12-09-facets-make-technology-standards-composable`). The rest holds for any store and any bus.

## Rationale

The design guideline already requires the facts; this module gives them one set of names so that every consumer reads every producer the same way. Putting the identity and schema version in the payload, rather than relying on the transport's envelope, keeps them with the fact: a transport may give each delivery or relay a new envelope identifier, and a consumer that deduplicated on it would apply one fact twice. A version in the payload lets a consumer refuse a shape it does not know, loudly, instead of misreading it.

A marker written conditionally in the same transaction as the effects turns at-least-once delivery into an effect applied once, which the principles require: a duplicate commits nothing, and an effect that fails takes the marker with it, so the retry does the work. A marker written at entry, ahead of the effects, would turn a failed effect into a lost one, since the retry would find the marker and stop. Where an effect cannot join the transaction, a claim with an expiry is the nearest form: a failure releases it, a crash leaves it to lapse, and the price is that a lapsed claim may let the work run twice, which effects idempotent on their own keys absorb. The marker's default lifetime bounds storage while covering the usual replay window; letting a consumer lengthen it but never shorten it below its replay window keeps a replay from becoming a duplicate. Naming sources after the owning service, and making a plural name mean a real batch, lets a consumer subscribe and parse without asking the producer. Treating every external party alike, whatever carries its report in, keeps one rule for provenance as delivery mechanisms change. Naming the marker's fields after the event rather than after one transport's envelope keeps the record valid when the bus changes; the mapping to a transport's own field names is stated once, in that transport's conditional part.

**When to revisit:** when a payload must change in a way that breaks consumers, which calls for rules on evolving a payload; when dead-letter queues need a shared scope; when events cross accounts or organizations.

## Options Considered

### Payload floor with identity and version in the payload, a conditional marker, named sources (chosen)

**Advantages**

- One way to read and deduplicate every event, whatever its producer or transport.
- Duplicates are caught by a conditional write, which is race-free.
- A consumer rejects an unknown schema version loudly.

**Disadvantages**

- Every payload carries two fields that some transports also carry in their envelope.
- Every consumer writes a marker per event, which costs a write and storage for its lifetime.

### A marker written at the consumer's entry, before the effects

**Advantages**

- One write, the same for every consumer, whatever its effects.

**Disadvantages**

- An effect that fails after the marker is written is never retried: the retry finds the marker and exits as a duplicate, and the effect is lost without a signal.

### Event id from the transport envelope, schema version in the contract only

**Advantages**

- No duplicated fields; the transport supplies the id.

**Disadvantages**

- A relay, or an external party reporting one fact twice, gets a new envelope id, so the same fact is applied twice.
- A consumer cannot tell from the event which schema it was written against.

### Each service defines its own payloads and deduplication

**Advantages**

- No coordination.

**Disadvantages**

- A consumer of several producers needs a reader and a deduplication scheme for each, and gaps between them lose or double effects.

## Consequences

- Every event contract declares `event_uuid`, `schema_version` and `occurred_at`, and every consumer writes the marker with its effects, or claims the event before effects that cannot share a transaction and makes each of those idempotent on its own key.
- Rules for changing a payload, scoping dead-letter queues and routing events between accounts are not yet standardized; a design that needs one states it in its own contract until the module gains it.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
