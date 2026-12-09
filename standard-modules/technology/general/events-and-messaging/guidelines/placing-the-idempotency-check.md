---
guideline_uuid: c45c2bcd-b1e4-486f-8fb2-80b2696dabb9
guideline_slug: placing-the-idempotency-check
title: "Placing the Idempotency Check, and How Long a Marker Lives"
record_schema_version: 1
standing: active
principles:
  - {record_kind: principle, record_uuid: fb608904-f9a9-49f9-814c-553fc22161a9, record_title: "Fail Loud, Never Silent Loss"}
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
related_records:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
---

# Placing the Idempotency Check, and How Long a Marker Lives

Where a consumer checks that it has not already handled an event, and how long the proof of handling is kept. Read it when building or changing any consumer of events, together with `pattern:consumed-event-marker`, the record the check writes. Why: `decision:2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling`.

Each statement carries a permanent identifier, written `events-and-messaging#{words}`, never renamed or reused.

## No Marker Ahead of the Effects

- `events-and-messaging#no-marker-before-effects` The marker is never written on its own ahead of the effects it guards. It lands in their transaction (`events-and-messaging#marker-with-effects`), or, where an effect cannot share that transaction, it is a claim that a failure releases (`events-and-messaging#claim-marker`). Either way no effect is committed for a duplicate, sending a notification and publishing a further event included, and an effect that fails leaves the event to be handled again.

## Where the Check Sits

Four placements, combined as the consumer's shape requires:

- `events-and-messaging#check-in-effects-transaction` **In the effects' transaction.** A consumer whose effects all land in one transaction writes the marker in it (`events-and-messaging#marker-with-effects`, `events-and-messaging#marker-conditional-write`).
- `events-and-messaging#check-by-claim` **By a claim.** A consumer with any effect outside that transaction claims the event before its effects, marks it handled after them and releases it on failure, and makes each such effect idempotent on its own key (`pattern:consumed-event-marker` § When an Effect Cannot Share the Transaction).
- `events-and-messaging#workflow-first-state` **In a workflow's first state.** When the consumer starts a workflow execution, the workflow claims the event in its first state, with an expiry beyond the execution's longest run, followed by a choice that ends the execution when the event is already handled and fails it when a live claim holds it; its last state marks the marker handled, in the transaction of its last writes where they share one, and its failure path releases the claim. The routing function that starts the execution writes no marker. This guards executions restarted by hand or started for a backfill, which never pass the router.
- `events-and-messaging#per-write-guards` **On every write.** In a flow of several steps, each step's writes carry their own conditions (the key does not exist, the version matches), so that running any step again changes nothing. A claim that lapses lets a step run again, so every flow handled under a claim requires this.

| Consumer | Placements |
| --- | --- |
| One function whose effects share one transaction | In the effects' transaction |
| One function with an effect outside that transaction | By a claim, and on every write |
| A router that starts a workflow | In the workflow's first state, and on every write |

- `events-and-messaging#guards-over-index` Prefer conditional writes as the defence over a secondary index on an external event's identifier. Add such an index only when analytics or compliance require deduplication strictly per event.

## How Long a Marker Lives

- `events-and-messaging#marker-ttl-default` A marker expires 90 days after it is written, by default.
- `events-and-messaging#marker-ttl-upward-only` A consumer may lengthen that, never shorten it below the window in which its events can be replayed, and it records the value and the reason in its marker schema.
- `events-and-messaging#archive-is-not-window` A bus archive may keep events indefinitely; how long the archive keeps events is not the replay window, and the archive is never shortened to fit a marker.
- `events-and-messaging#replay-past-ttl-plan` Before a replay of events older than a consumer's marker lifetime runs, it states an explicit plan for deduplication; beyond the marker's window, whoever runs the replay owns protection against duplicates.
