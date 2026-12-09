---
decision_uuid: bb1a3697-8de9-4130-bfa0-fae474e2c628
decision_slug: 2026-12-08-decisions-about-standards-as-a-whole-live-at-the-root
title: "Decisions about standards as a whole live at the repository's root; a Decision about one standard lives in its module"
record_schema_version: 1
scope: repository
decided_on: 2026-12-08
concerns: [decision-records, repository-structure, standards-packages]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
related_paths: [decisions/registry.md]
---

# Decisions about standards as a whole live at the repository's root; a Decision about one standard lives in its module

## Challenge Statement

A Decision records why a standard is shaped as it is, and Decisions about one standard travel with its module, so a group that selects the module can read and cite them. Some rulings, though, concern standards as a whole: how directories are chosen, how a domain or another classification value is admitted, how principles are defined and referenced, what a bundle must pass. None of these belongs to any one module, and nothing said where they live. Meanwhile every Decision this repository held sat at its root, though most of them concerned only the `use-case` module or only the naming rules. A repository that selects a module can also write records that relate to the module's records, and nothing stopped it from superseding, revising or retiring a ruling inside a module it does not own.

## Decision

Where a Decision lives is settled by one question: would it still bind if any one module were retired? If so, it is about standards as a whole and lives at this repository's root; if it would fall with a module, it lives in that module and travels with it. A ruling that every publisher of modules must obey belongs to the kernel instead. A repository that selects a module never supersedes, revises or retires a record inside it; it records its disagreement in an override of its own, and the module's publisher changes the module. The use-case Decisions move into the `use-case` module, and the naming-rules Decisions into `naming-rules`. The standard: `guideline:modules` § Where a Decision Lives.

## Rationale

Where a Decision lives decides who can read it and whether it survives what it governs. A Decision about one standard must travel with that standard, so a group that selects the module receives its reasons and a retired module takes its reasons with it; a Decision about standards as a whole must not be lost when any one module goes. Asking whether the ruling would still bind with any one module retired separates the two with one question and one answer. Rules that bind every publisher are the kernel's, because a publisher outside this repository has to obey them without citing it; and since root Decisions here travel with no module, anything a selecting repository must cite has to sit in a module or the kernel.

Moving the existing module Decisions now, while nothing has merged, costs one move and keeps the root for what it is meant to hold; left in place they would teach the wrong precedent to every module that follows. Forbidding a selecting repository from superseding a module's record keeps a module's rulings in one owner's hands: otherwise two repositories could each end the same ruling differently, and the module's own history would no longer say what is in force. An override record keeps the consumer's disagreement visible in the consumer's own repository.

**When to revisit:** when a ruling passes the test but must still be cited by selecting repositories, which would call for a module of repository-wide rulings; when another publisher's repository adopts the same layout and the kernel should carry the test.

## Options Considered

### The retirement test, root Decisions for standards as a whole, module Decisions in modules, no supersession across selection (chosen)

Each Decision is placed by asking whether it would survive the retirement of any one module. The root holds the rulings about standards as a whole: the directory rule, each domain's admission, how a classification value is added, how principles are defined and referenced, and what a bundle must pass. Each module holds the Decisions about itself, so they are selected, pinned and retired with it; the existing use-case and naming-rules Decisions move into their modules now. A selecting repository may disagree with a module's record only through an override record of its own.

**Advantages**

- One question places every Decision, and a module's reasons travel with it.
- Rulings about standards as a whole survive the retirement of any module.
- A module's rulings have one owner; a consumer's disagreement is its own override record.

**Disadvantages**

- A selecting repository cannot cite root Decisions here, so a rule it must cite has to live in a module or the kernel.
- Existing Decisions move, and their paths change once.

### Every Decision at the root

**Advantages**

- One place to look.

**Disadvantages**

- A group selecting a module receives none of its reasons.
- A retired module leaves Decisions behind about something no longer selected.

### Every Decision in some module, with a module for repository-wide rulings

**Advantages**

- Every Decision travels with a module, so a selecting repository could cite all of them.

**Disadvantages**

- A module that holds no standard has to be selected just to carry rulings, and could itself be retired.
- The directory rule and domain admissions are not standards anyone selects.

### Allowing a selecting repository to supersede a selected module's record

**Advantages**

- A consumer can end a ruling it rejects without an extra record kind.

**Disadvantages**

- Two consumers could end the same ruling differently, and the module's own records would no longer say what is in force.

## Consequences

- Seven Decisions move into `standard-modules/result-kind/use-case/decisions/` and two into `standard-modules/general/naming-rules/decisions/`, each with its module's slug as `scope`.
- The kernel refuses, in a selecting repository, a relationship that supersedes, revises or retires a record inside a selected module.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
