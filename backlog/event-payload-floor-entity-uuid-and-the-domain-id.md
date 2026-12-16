---
backlog_item_uuid: 0785fa3c-2fb4-422c-8eb6-4c3642b68865
backlog_item_slug: event-payload-floor-entity-uuid-and-the-domain-id
title: "Whether the event payload floor's entity_uuid replaces or sits beside the domain id"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-09
discovered_by: "A Software Design session designing a product in a workspace, 2026-12-09"
trigger: "The next design that publishes an event about an entity"
concerns: [vocabulary]
related_records:
  - {record_kind: decision, record_uuid: 23b4ec45-7b2b-4958-8958-b2fd018bf5c6, record_title: "Events share a payload floor and named sources, and every consumer proves it handled an event"}
related_paths: [standard-modules/technology/general/events-and-messaging/patterns/data-shape/event-payload-floor.md]
---

# Whether the event payload floor's entity_uuid replaces or sits beside the domain id

## What

The event payload floor (`pattern:event-payload-floor`) recommends an `entity_uuid`: the identifier of the entity the event concerns. A design's events already carry that entity's domain identifier under its own name (for example `order_uuid`). The floor does not say whether `entity_uuid` replaces the domain id or sits beside it with the same value. The first design to use the floor carried both.

## Why It Matters

Two designers choose differently, so consumers of different services read the entity from different fields. Carrying both doubles a value that can drift if one is ever set from the wrong source.

## Context to Resume

- **Routed here** by the steward from the Software Design engine, which recorded the question as its backlog item `event-entity-uuid-and-the-domain-id`, `backlog_item_uuid` `e94525fb-c2de-4cbf-a36b-85c4d0f27e70` (`backlog/event-entity-uuid-and-the-domain-id.md` in `software-design-convergence-engine`, proposed in its pull request 7, "Record the gaps found designing the first product in a workspace", https://github.com/standards-driven-ai/software-design-convergence-engine/pull/7, an open draft when read on 2026-12-15). The floor is this module's, so the ruling is made here; that engine tracks the dependency. Once that request merges, the item is cited at the merged commit (the kernel's `guideline:versioning` § Citations, rule 2).
- Options:
  1. `entity_uuid` replaces the domain id in the payload; the event type names what kind of entity it is.
  2. Both are carried: `entity_uuid` is generic routing data and the domain id is the contract field, and a check proves they are equal.
  3. The floor names the field after the entity (`{entity}_uuid`) and drops the generic name.
- **Constraints on the options:** option 3 revises the floor's `events-and-messaging#recommended-names-exact`; options 1 and 2 must be reconciled with `naming-rules#one-name-system-wide` and `naming-rules#entity-qualified` (`guideline:naming` § Data Names), since the same value would travel under two names, or under a generic one; that rule's clause that a field holding values of several kinds takes a wider name of its own may allow a generic `entity_uuid`.
- **Defined target:** the floor states which option holds, behind a Decision of this module that revises or builds on its payload-floor Decision, and the module is released with a new tag.
- **Known gap meanwhile:** the question is unanswered, so designs may differ. A design that must choose records its choice as an Assumption (the kernel's `guideline:assumptions-objections-and-waivers` § Assumptions).

## Intended Shape

A ruling put to the module's owners, written into the floor and its Decision; designs then cite the floor at the released version.
