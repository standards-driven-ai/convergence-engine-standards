---
decision_uuid: 684ec264-6337-477c-ada8-39409f5512ad
decision_slug: 2026-12-06-a-question-that-changes-nothing-in-a-use-case-goes-to-the-backlog
title: "A use case carries only the questions that block it; one that changes nothing in it goes to the backlog"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-06
concerns: [decision-records]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 704040f5-633f-4896-8e53-21c1057cba66, record_title: "A use case comes into force when a member holding confirm-use-case marks it"}
  - {record_kind: decision, record_uuid: 6b15c707-d344-4cea-9e57-0116a23937c3, record_title: "A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail"}
related_paths: [standard-modules/result-kind/use-case/definition.md]
principles:
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
  - {record_kind: principle, record_uuid: d45673d8-05a7-4fcd-be88-3334aa8991c0, record_title: "Defer With a Recorded Trigger"}
---

# A use case carries only the questions that block it; one that changes nothing in it goes to the backlog

## Challenge Statement

Some questions raised while writing a use case would change nothing in it, such as whether a related goal is wanted as a use case of its own. Requiring them settled delays confirmation for nothing that would be built differently. Kept on the use case, such a question is a line inside one file, found only by someone who opens that file; and since a confirmed use case changes only by a new version, settling it there would add a version that changes nothing built.

## Decision

A use case carries only the questions that block its confirmation, and each names every part or identifier its answer could change. A question whose answer would change nothing in the use case is not written on it: it becomes a backlog item in the repository that holds the use case, citing the use case, with what would settle it as its trigger, so settling it never needs a new version. `USE_CASE_OPEN_QUESTIONS` enforces it. The standard: `standard-modules/result-kind/use-case/definition.md` § Open Questions and § Checks.

## Rationale

A use case should hold what bears on what is built, and every question should live where it will be found when it matters. A backlog item is found by its trigger and by what links to it; a line in a use case is found only by reading that use case, so a question buried there is effectively lost. Moving a question that changes nothing out of the use case also keeps sealed use cases free of revisions made only to settle it: chains of versions that change nothing built would cost context for every reader who follows them. With only blocking questions on a use case, whether one may be confirmed depends on no judgement beyond whether a question affects it, and a program can check that.

Keeping such a question on the use case keeps it beside where it arose, but that is the very place nobody looks when the question becomes relevant, and settling it costs a new version. Settling every question before confirmation leaves nothing open anywhere, but delays confirmation for questions that change nothing built. The chosen option's risk is a question wrongly judged to change nothing; it is bounded by the Affects line every open question carries and by the producer's review.

**When to revisit:** when a question sent to the backlog is found to have changed what the use case should say; when the kernel's context retrieval is built and does not reach a backlog item from the use case it cites.

## Options Considered

### Only blocking questions on the use case; the rest to the backlog (chosen)

Every open question on a use case blocks its confirmation and names what it affects, so a confirmed use case has none. A question that affects nothing in it lives in the backlog instead, found by the item's own trigger and as an incoming link of the use case wherever context is gathered by links.

**Advantages**

- A question that changes nothing is found by its trigger and its link, not by reading the use case.
- Settling it never revises a sealed use case, so no chain of versions grows that changes nothing built.
- Whether a use case may be confirmed is checkable by a program.

**Disadvantages**

- A question wrongly judged to change nothing leaves the use case without it; only a closed-question check or the producer's own review would catch it.
- The question lives in a second place, the backlog, away from the use case it arose from.

### A question that affects nothing stays open on the use case

**Advantages**

- The question stays beside the use case it arose from.

**Disadvantages**

- It is text in one file that nothing finds when it is needed.
- Settling it means a new version of a sealed use case that changes nothing built, and the chain of such versions wastes context for every later reader.

### Every question settled before confirmation

**Advantages**

- Nothing is left open anywhere.

**Disadvantages**

- A question that changes nothing built delays confirmation.

## Consequences

- The conforming example's Open Questions holds `None.`; the near miss keeps a question whose Affects is `None`, and `USE_CASE_OPEN_QUESTIONS` reports it.
- An engine's intake that lets a member defer a question follows this split: a blocking question stays on the draft, and one that changes nothing goes to the backlog.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
