---
pattern_uuid: 7b74b8c9-2016-42b0-b9a7-3b1046ab767b
pattern_slug: event-source-names
title: "Event Source Names"
record_schema_version: 1
scope: events-and-messaging
standing: active
pattern_type: naming-format
related_records:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
---

# Event Source Names

## Applies To

The source of every event published to the organization's shared event bus: the name of the party that vouches for the event. The publishing service sets it; consumers match on it. It does not apply to synchronous calls or to a bus local to one service. What holds only for one transport is in this module's conditional part for that facet (`registry:facets`).

## Shape

`{org-prefix}.{service-name}`

| Part | Holds |
| --- | --- |
| `{org-prefix}` | One constant prefix the organization owns, so that a consumer can match every internal event with one prefix and no source from an external party or the platform can collide with an internal one |
| `{service-name}` | The service's name in lowercase with hyphens, exactly the name the service answers to in its repository, its infrastructure module and its pipeline |

- `events-and-messaging#service-owns-source` A service owns its source: no other service publishes under it. Any number of consumers may subscribe to it.

### Events That Begin at an External Party

An event that begins at a party outside the organization, whatever carries it in, takes two sources:

| Source | Meaning |
| --- | --- |
| `{org-prefix}.external-{party}` | The raw stream, published once the party's report has been verified as coming from it: "the party says so" |
| `{org-prefix}.{service-name}` | The owning service publishes the event again under its own source after reconciling it against its state: "the system of record now reflects it" |

- `events-and-messaging#provenance-in-source` Both streams use the same normalized event names, led by the domain. Where an event came from is carried by its source, never by an invented suffix on the action.
- `events-and-messaging#subscribe-to-reconciled` A consumer listens to the reconciled stream; it takes the raw one only when it has a stated need for the moment the party reported the event.

`{party}` identifies the external party in lowercase with hyphens; the examples here name it by what it does.

## Example

```text
acme.cover-scanning
acme.external-payments-provider
acme.circulation
```

## Conformance Question

> Is the event's source the organization's prefix followed by either the exact name of the one service that owns it or `external-` and the party, in lowercase with hyphens?
