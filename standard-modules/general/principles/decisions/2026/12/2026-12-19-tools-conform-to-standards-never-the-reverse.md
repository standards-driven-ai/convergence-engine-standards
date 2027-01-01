---
decision_uuid: e8775e85-7587-4533-88bf-cae4c9792c7c
decision_slug: 2026-12-19-tools-conform-to-standards-never-the-reverse
title: "Tools conform to standards; a standard is never changed because a tool does not support it yet"
record_schema_version: 1
scope: principles
decided_on: 2026-12-19
concerns: [change-control, standards-packages]
decision_form: weighed
principles:
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T01:31:53Z"}
---

# Tools conform to standards; a standard is never changed because a tool does not support it yet

## Challenge Statement

The kernel's tools support its standards and the standards of the modules a repository selects. Sometimes a standard requires something a tool cannot do yet: a field lint does not read, a kind the record tool does not create, a check that is not built. In that case the easy path is to bend the standard to what the tool does today, by dropping the field, keeping the old shape or deferring the rule. Doing so lets the tool's current state set the standard.

`principle:work-conforms-to-standards` already says that work conforms to its standards and never the reverse, and that what is already done or deployed is never authority to change a standard. It does not name tools, so a reader can take a tool's limits to be a fact about the world rather than work that has fallen behind.

A search of this repository's main branch at 345522b873164c81cf2080ca367d343c317d0dc3 and the kernel's at 184ad710877b5c56922c647a2f73ecdc5559a019 found no other home for the idea. The search covered principles, guidelines and Decisions, for "conform", "never the reverse" and a tool not supporting something (`git grep`). So the existing principle is extended rather than a duplicate added.

## Decision

- **`principle:work-conforms-to-standards` is extended to name tools:** what a tool does not support yet is a gap in the tool, never authority to change the standard. The tool is fixed or extended, in the repository that owns it (the kernel's `guideline:repository-routing`). The standard keeps its rule, and the gap is recorded until the tool catches up.
- **The kernel's standards are not confined by its tooling.**
- **An agent that cannot tell whether a gap belongs to the standard or the tool asks** rather than choosing for itself. The rule is agent conduct, so the kernel holds it: kernel pull request #17 adds it at d9ac9561a2b3d8eb5bf9dca194ce65693a066af6, as `guideline:session-conduct` § Standards and Tools with its own kernel Decision ("An agent asks when it cannot tell whether a gap is the standard's or the tool's"). A standard found wrong on its merits is still changed, by its own review, and never to fit a tool.
- **No new principle is added.** The value is the one `principle:work-conforms-to-standards` already holds. A second principle would say the same thing in other words, which `guideline:principles` § Adding a Principle refuses.

## Rationale

Why tools are held to the standards is `principle:work-conforms-to-standards` § Reason. Treating a tool's limit as a gap in the tool keeps the standard as the reference the tool is built to meet. The gap is then something to close, not something to accept.

The asking rule follows from the same value. When it is unclear which side is wrong, guessing in favour of the tool is the very drift the principle forbids.

**When to revisit:** if a tool's gap blocks work for long enough that a recorded, temporary waiver is needed. That would be the kernel's waiver of the finding, naming this principle in `principles_set_aside` (`decision:2026-12-08-a-waiver-lets-one-finding-pass`; the kernel's `guideline:assumptions-objections-and-waivers` § Waivers), not a change to the standard.

## Options Considered

### Extend `principle:work-conforms-to-standards` to name tools (chosen)

The existing principle's statement and reason gain the tool case.

**Advantages**

- One value keeps one home, so records that already name the principle carry the extension with no change.
- A reader meets the tool case where conformance is already defined.

**Disadvantages**

- The statement grows longer, and a reader who knew the old one has to notice the addition.

### Add a principle of its own for tools

A new principle stating that tools conform to standards.

**Advantages**

- A standard about tooling could name a principle that speaks only of tools.

**Disadvantages**

- It states the value `principle:work-conforms-to-standards` already holds in other words, which the first closed question of `guideline:principles` § Adding a Principle refuses.
- Two principles would have to be kept in step.

## Consequences

- `principle:work-conforms-to-standards` states the extension in its statement and reason. Standards and Decisions already naming it need no change.
- A change that would alter a standard only because a tool lacks support is refused in review under this principle. The tool is changed instead.
- Where a standard already bent to a tool, the bend is a gap to record and reverse in the repository that owns the standard.
- The asking rule is agent conduct, which the kernel's `guideline:session-conduct` governs. Kernel pull request #17 adds it there with its own kernel Decision (the kernel's `guideline:repository-routing`).

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
