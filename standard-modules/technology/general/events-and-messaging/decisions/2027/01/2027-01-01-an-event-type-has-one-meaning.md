---
decision_uuid: 935cfdb5-f892-495a-b541-d977a67ff740
decision_slug: 2027-01-01-an-event-type-has-one-meaning
title: "An event type has one meaning"
record_schema_version: 1
scope: events-and-messaging
decided_on: 2027-01-01
concerns: [standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T20:42:37Z"}
related_records:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
related_paths: [standard-modules/technology/general/events-and-messaging/patterns/data-shape/event-payload-floor.md]
---

# An event type has one meaning

## Challenge Statement

`pattern:event-name-cardinality` asked for one event type per meaning and cited `events-and-messaging#facts-not-commands`, which says something else. No statement held the rule its citation meant. It now has a home, `events-and-messaging#one-type-per-meaning`; `decision:2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling`, the module's own Decision, does not name it.

## Decision

- **`events-and-messaging#one-type-per-meaning`** is in force: an event type has one meaning, one kind of fact, never two told apart by a field of its payload.
- It is governed by this Decision beside the module's own.

## Rationale

A statement cited for a rule it does not state leaves the rule unstated (`principle:single-home-per-fact`); the rule now has the statement its citation means. It changes nothing the module's Decision ruled, so it is backed here rather than by reopening that Decision.

**When to revisit:** if the module's Decision is reopened and comes to name this rule itself.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `pattern:event-payload-floor`, which holds the statement, names this Decision in `governed_by`.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
