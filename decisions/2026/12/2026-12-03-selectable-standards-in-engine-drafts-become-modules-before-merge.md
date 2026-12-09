---
decision_uuid: 1e195add-b6b7-47f4-8a60-5a36c764cfd3
decision_slug: 2026-12-03-selectable-standards-in-engine-drafts-become-modules-before-merge
title: "Selectable standards in the engines' draft pull requests become modules before they merge"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [standards-packages, change-control]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
---

# Selectable standards in the engines' draft pull requests become modules before they merge

## Challenge Statement

Software Design's and Software Implementation's first standards were in draft pull requests that had not merged. Software Design's held selectable standards (layered functions, design principles, interfaces and naming, data contracts and validation) as engine Decisions. Once merged, those Decisions are sealed, and splitting one sealed Decision into several cannot be written in the kernel's relationship fields.

## Decision

- Before the two draft pull requests merge, their selectable standards are reorganized into modules, all four of Design's (the other three moved without rewording), and each is ratified again.
- This is a one-time allowance to reorganize Decisions that should be split and rewritten, in Product and the other engines as well, as part of this effort.
- A blind sort of Design's Decisions by the engine-wide test runs first, to inform the dispute over slot names in sealed text.

## Rationale

Reorganizing records is an edit while they are drafts and a chain of superseding Decisions once they are sealed, and the kernel's relationship fields cannot express one sealed Decision split into several. While Software Design's and Software Implementation's pull requests are unmerged, their selectable standards can still become modules cleanly. One allowance, used once and bounded to this effort, keeps the open-source history free of that chain; extending it to other engines, Software Product among them, catches every Decision that should be split and rewritten in the same pass rather than leaving some to be superseded later. A blind sort of Design's Decisions by the engine-wide test, run first by two sessions that cannot see each other, shows where the test or a slot name fails before anything is sealed.

Reorganizing layered functions alone would cost less review time, but the other three standards have the same flaw and would have to be superseded later. Merging as written and superseding later costs no delay now, but sealed Decisions cannot be split cleanly. The cost of the chosen option is review: the drafts change and their approvals are given again.

**When to revisit:** not expected; the allowance ends when the foundation pull requests merge.

## Options Considered

### Reorganize all four before the merge (chosen)

All four of Design's selectable standards become modules (three moved without rewording), Implementation's are reorganized likewise, other engines' Decisions that should be split are included, and the drafts are approved again.

**Advantages**

- No superseding chains in the released history.
- Every standard with the same flaw is fixed in one pass, in every engine.
- The blind sort tests the engine-wide rule before anything is sealed.

**Disadvantages**

- The drafts are reviewed and approved again.
- It touches several unmerged pull requests with only review to check the links between them.

### Layered functions only

Reorganize only the layered-function standard before the merge.

**Advantages**

- Less review time.

**Disadvantages**

- Three standards keep the same flaw and must be superseded later.

### Merge as written and supersede later

Merge the drafts unchanged and reorganize through new Decisions.

**Advantages**

- No delay to the merge.

**Disadvantages**

- Sealed Decisions cannot be split cleanly; the relationship fields cannot express one record split into several.
- The released history carries a chain of superseding Decisions for a reorganization that could have been an edit.

## Consequences

- The engines' draft pull requests change before they merge; their earlier approvals are given again.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
