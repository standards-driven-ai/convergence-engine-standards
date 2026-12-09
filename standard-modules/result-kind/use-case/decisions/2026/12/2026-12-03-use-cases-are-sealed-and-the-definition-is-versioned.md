---
decision_uuid: 6b15c707-d344-4cea-9e57-0116a23937c3
decision_slug: 2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned
title: "A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-03
concerns: [change-control]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 704040f5-633f-4896-8e53-21c1057cba66, record_title: "A use case comes into force when a member holding confirm-use-case marks it"}
  - {record_kind: decision, record_uuid: 35d6fff1-5bac-485c-bf4f-b581f36f7e68, record_title: "Later records supersede, revise, extend or retire earlier ones, and a supersession accounts for every reviser and extender"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/module.yaml]
principles:
  - {record_kind: principle, record_uuid: 3d3c3922-ff86-46f2-a1a5-0d41a2eba505, record_title: "Snapshot at the Boundary"}
---

# A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail

## Challenge Statement

Two things change over time: a use case, as the member's mind changes, and the definition itself. Tests cite criteria by number, so a criterion whose meaning changed under the same number would silently invalidate them. An engine that adopts the definition must know when a new version could make a conforming use case fail. Use cases do not yet record which version of the definition they conform to; the launch plan (approved 2026-11-27) defers that pin.

## Decision

**Versions of a use case.** A use case carries no semantic version; git holds its edits while it is a draft, and once confirmed it is sealed, so a change is a new use case that supersedes it, with criterion numbers carried over and never reused. The standard: `standard-modules/result-kind/use-case/definition.md` § Versions of a Use Case.

**Versions of the definition.** Semantic versioning applies to the module, carried only by its release tag, with a change ranked by whether a conforming use case could fail it; no second version is released until results pin their kind's version. The standard: `standard-modules/result-kind/use-case/definition.md` § Versioning This Definition.

## Rationale

Sealing a confirmed use case keeps what was built traceable to what was confirmed, and never reusing a criterion number keeps every test's citation true. Versioning the definition by what a conforming use case could fail tells an adopting engine the one thing it needs to know about an upgrade. Holding the definition at 0.1.0 until use cases record their version avoids use cases whose conformance cannot be determined.

**When to revisit:** when results pin their kind's version; when the definition reaches 1.0.0.

## Options Considered

### Sealed use cases with never-reused criterion numbers; the definition versioned by what could fail (chosen)

**Advantages**

- Test citations stay true across versions.
- An adopter can tell a safe upgrade from one that needs work.

**Disadvantages**

- A confirmed use case cannot be corrected in place, even for a typo.

### Edit confirmed use cases in place, with a history

**Advantages**

- One file per use case.

**Disadvantages**

- What was built no longer traces to what was confirmed.

## Consequences

- A second version of the definition waits for results to pin their kind's version.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
