---
decision_uuid: 4b392d66-dfef-4246-8bf0-02d345db0021
decision_slug: 2026-11-25-official-standards-live-in-one-open-source-repository
title: "Official standards shared between engines live in one open-source repository"
record_schema_version: 1
scope: repository
decided_on: 2026-11-25
concerns: [repository-structure, standards-packages]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
---

# Official standards shared between engines live in one open-source repository

## Challenge Statement

Some standards are needed by several engines but not by every engine, so they belong neither in the kernel nor in any one engine. Engines may not cite each other, so a standard held in one engine is copied into the next, and the copies drift. Until 2026-11-25 no home for such standards had been decided.

## Decision

Official standards shared between engines live in one repository, `convergence-engine-standards`, open-sourced with the kernel and the engines; the kernel keeps what every engine needs unchanged, and an engine keeps what it alone uses. The standard: `guideline:modules` § Where a Standard Lives.

## Rationale

A standard used by several engines needs one home that is neither the kernel nor any single engine, and it is open-sourced alongside the kernel and the engines that use it. One shared repository gives each such standard a single home that each engine can select and pin, so no engine copies another's text and no engine cites another. Keeping it separate from the kernel keeps the kernel to what every engine needs unchanged, so a shared standard can change without a kernel release and an engine carries only the standards it uses.

The alternatives each fail one of these. Holding shared standards in the kernel needs no new repository, but every shared standard would then need a kernel release and every engine would carry standards it never uses. Letting each engine keep its own copy needs no coordination, but the copies drift and nothing shows which is right. The chosen option's cost is one more repository to pin and release, which is small beside a drifting copy in every engine.

**When to revisit:** if other publishers' standards need their own repositories (the catalog per list already allows it), or if one repository grows too large to fetch whole.

## Options Considered

### One shared standards repository (chosen)

A new open-source repository, `convergence-engine-standards`, holds the official standards shared between engines.

**Advantages**

- One home per shared standard; engines select and pin it, so none copies or cites another.
- A shared standard changes without a kernel release.
- Open-sourced with the kernel and the engines, so the shared standards are as available as the engines that use them.

**Disadvantages**

- One more repository to pin and release.

### Shared standards in the kernel

The kernel holds every standard more than one engine uses.

**Advantages**

- No new repository.

**Disadvantages**

- Every shared standard would need a kernel release.
- Every engine would carry standards it never uses, and the kernel would grow beyond what every engine needs unchanged.

### Each engine keeps its own copy

Each engine holds its own copy of each standard it uses.

**Advantages**

- No coordination between engines.

**Disadvantages**

- Copies drift, and nothing shows which copy is right.

## Consequences

- The kernel's routing guidance (the kernel's `guideline:repository-routing`) sends shared standards here.
- Each standard is selected and pinned by the repositories that use it.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
