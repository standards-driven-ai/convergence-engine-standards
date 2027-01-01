---
decision_uuid: 93971b60-1a70-40de-9e55-10438757329b
decision_slug: 2027-01-01-three-design-principles-hold-in-every-line-of-work
title: "Fail Closed, Reject Don't Coerce and Prefer Releases Proven by Time hold in every line of work, so they live in the general principles module"
record_schema_version: 1
scope: principles
decided_on: 2027-01-01
concerns: [standards-packages]
principles:
  - {record_kind: principle, record_uuid: 8aa48de5-81ac-4da0-a342-8498551f0420, record_title: "Fail Closed"}
  - {record_kind: principle, record_uuid: 50217f3e-3904-4e53-bccf-0bcf7d29ef47, record_title: "Reject, Don't Coerce"}
  - {record_kind: principle, record_uuid: 81103e5e-9dc7-46ef-840a-309f35ca8bd6, record_title: "Prefer Releases Proven by Time"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T01:54:54Z"}
related_paths: [standard-modules/general/principles/principles/fail-closed.md, standard-modules/general/principles/principles/reject-dont-coerce.md, standard-modules/general/principles/principles/prefer-releases-proven-by-time.md]
---

# Fail Closed, Reject Don't Coerce and Prefer Releases Proven by Time hold in every line of work, so they live in the general principles module

## Challenge Statement

`principle:fail-closed`, `principle:reject-dont-coerce` and `principle:prefer-releases-proven-by-time` were defined in the `design-principles` module, the technology domain's principles. Decisions in the general `principles` module name them when they ask the closed questions of `guideline:principles` § Adding a Principle: `decision:2026-12-16-least-surprise-holds-in-every-line-of-work` names `principle:reject-dont-coerce` and `principle:fail-closed`, and `decision:2026-12-19-friction-a-default-adds-is-disclosed-where-it-is-met` names `principle:fail-closed` and `principle:prefer-releases-proven-by-time`. A principles module requires nothing but a broader one (`guideline:principles` § A Principle and Its Home), so the general module cannot require `design-principles`, and a repository that selects only the general module would hold names it cannot resolve.

## Decision

- **The three principles move to the general `principles` module**, unchanged in UUID, slug, title, statement and reason; their `scope` becomes `principles`, and each module's README index follows.
- **Citations need no change.** A principle is named by its kind and slug or by its UUID, never by its module's path, and `design-principles` requires the general module, so every record that named them still resolves.
- **No selection migration is needed.** Selections name modules, not principles, and a repository that selects `design-principles` already receives the general module it requires.

## Rationale

Each of the three states a value that is not particular to software: deny when a check cannot decide, reject a contradiction rather than guess at what was meant, and wait before adopting what has not yet proved itself. Where a principle holds in every line of work, its home is the general module (`guideline:principles` § A Principle and Its Home), and moving them there lets the general module's Decisions name them while that module still requires nothing. The alternatives each leave a principle in a home narrower than its reach, or leave the general module's closed questions asked of principles its Decisions may not name.

**When to revisit:** if one of the three turns out to hold only for software, when it returns to `design-principles` and the general module's Decisions that name it are restated without it.

## Options Considered

### Move the three principles to the general module (chosen)

**Advantages**

- The general module's Decisions name every principle they compare against, and each name resolves wherever the module is selected.
- Each principle sits in the module whose reach matches its value, so a standard outside the technology domain can rest on it.
- Nothing citing them changes, since citations do not name a module.

**Disadvantages**

- The general module grows by three, and a repository that selects only it now receives them.
- A later finding that one of them is software-specific means moving it back.

### Let a broader module's records name a narrower module's principles in prose

**Advantages**

- Nothing moves.

**Disadvantages**

- A repository that selects only the general module holds names it cannot resolve.
- It makes an exception to § A Principle and Its Home that every later reader has to know.

### Restate the comparisons without naming the three principles

**Advantages**

- Nothing moves, and the general module names only what it holds.

**Disadvantages**

- The closed questions of § Adding a Principle are asked of every existing principle, and a comparison that cannot name the principle it is made against cannot be checked.

## Consequences

- The three principle records are in `standard-modules/general/principles/principles/` and listed in that module's README; `design-principles` lists nine.
- The module's next release carries them; `design-principles`' next release no longer does.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
