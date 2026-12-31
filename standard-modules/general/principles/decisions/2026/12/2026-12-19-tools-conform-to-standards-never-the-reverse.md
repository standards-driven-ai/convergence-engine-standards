---
decision_uuid: e8775e85-7587-4533-88bf-cae4c9792c7c
decision_slug: 2026-12-19-tools-conform-to-standards-never-the-reverse
title: "Tools conform to standards; a standard is never changed because a tool does not support it yet"
record_schema_version: 1
scope: principles
decided_on: 2026-12-19
concerns: [change-control, standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-31, stated_at: "2026-12-31T23:11:01Z"}
---

# Tools conform to standards; a standard is never changed because a tool does not support it yet

## Challenge Statement

The kernel's tools support its standards and the standards of the modules a repository selects. Sometimes a standard requires something a tool cannot do yet: a field lint does not read, a kind the record tool does not create, a check that is not built. In that case the easy path is to bend the standard to what the tool does today, by dropping the field, keeping the old shape or deferring the rule. Doing so lets the tool's current state set the standard.

`principle:work-conforms-to-standards` already says that work conforms to its standards and never the reverse, and that what is already done or deployed is never authority to change a standard. It does not name tools, so a reader can take a tool's limits to be a fact about the world rather than work that has fallen behind.

A search of this repository and the kernel at its main branch found no other home for the idea (read 2026-12-19). The search covered principles, guidelines and Decisions, for "conform", "never the reverse" and "tool … support". So the existing principle is extended rather than a duplicate added.

## Decision

- **`principle:work-conforms-to-standards` is extended to name tools:** what a tool does not support yet is a gap in the tool, never authority to change the standard. The tool is fixed or extended, in the repository that owns it (the kernel's `guideline:repository-routing`). The standard keeps its rule, and the gap is recorded until the tool catches up.
- **The kernel's standards are not confined by its tooling.** The tooling exists to support them.
- **An agent that cannot tell whether a gap belongs to the standard or the tool asks** rather than choosing for itself. A standard found wrong on its merits is still changed, by its own review, and never to fit a tool.
- **No new principle is added.** The value is the one `principle:work-conforms-to-standards` already holds. A second principle would say the same thing in other words, which `guideline:principles` § Adding a Principle refuses.

## Rationale

Tools are work too. A standard trimmed to what a tool does today would be set by whoever last changed the tool, and every limit of the tooling would become a rule. Treating the limit as a gap in the tool keeps the standard as the reference the tool is built to meet. The gap is then something to close, not something to accept.

The asking rule follows from the same value. When it is unclear which side is wrong, guessing in favour of the tool is the very drift the principle forbids.

**When to revisit:** if a tool's gap blocks work for long enough that a recorded, temporary waiver of the standard is needed. That would be the kernel's waiver, citing this principle, not a change to the standard.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `principle:work-conforms-to-standards` states the extension in its statement and reason. Standards and Decisions already naming it need no change.
- A change that would alter a standard only because a tool lacks support is refused in review under this principle. The tool is changed instead.
- Where a standard already bent to a tool, the bend is a gap to record and reverse in the repository that owns the standard.
- The asking rule is agent conduct, which the kernel's `guideline:session-conduct` governs. Once this Decision is ratified, it is added there in a kernel pull request (the kernel's `guideline:repository-routing`).

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
