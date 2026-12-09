---
decision_uuid: 42a03b14-a7ac-424f-8e6b-30078006ea6c
decision_slug: 2026-12-09-a-principle-set-aside-is-named-in-the-kernels-principles-set-aside
title: "A principle set aside is named in the kernel's principles_set_aside"
record_schema_version: 1
scope: repository
decided_on: 2026-12-09
concerns: [decision-records, standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T15:30:15Z"}
revises:
  - {record_kind: decision, record_uuid: 41ea393c-52c3-4ba0-8d93-40a3d38a3b58, record_title: "Principles are defined once, in principles modules, and named by every standard and Decision that rests on them", section: Decision}
  - {record_kind: decision, record_uuid: 41ea393c-52c3-4ba0-8d93-40a3d38a3b58, record_title: "Principles are defined once, in principles modules, and named by every standard and Decision that rests on them", section: Consequences}
related_paths: [guidelines/principles.md]
---

# A principle set aside is named in the kernel's principles_set_aside

## Challenge Statement

`decision:2026-12-08-principles-are-defined-once-and-named-by-what-rests-on-them` names the field that lists a principle a record sets aside `outweighs`, and `guideline:principles` § Tensions repeated it. The kernel, which owns the field, names it `principles_set_aside` (its `record-kinds.yaml`; its `guideline:writing-records` § Principles; its `decision:2026-12-08-principles-are-defined-once-and-decisions-name-what-grounds-them`, point 6). While the two names stood, `guideline:principles` could not go active without putting a field name in force that the kernel's lint does not read.

## Decision

- **A record that sets a principle aside names it in `principles_set_aside`,** the kernel's field, wherever this repository speaks of it: `guideline:principles` § Tensions states it. This replaces `outweighs` in `decision:2026-12-08-principles-are-defined-once-and-named-by-what-rests-on-them` § Decision and § Consequences; the rest of that Decision stands.
- **`guideline:principles` is active.**

## Rationale

The field belongs to the kernel's record kinds, so its name has one home there; this repository cites it rather than naming it anew.

The guideline's backing Decisions are ratified, so it comes into force with them (the kernel's `guideline:writing-records` § What Gets Recorded); the field's two names were all that held it in draft.

**When to revisit:** if the kernel renames the field.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `guideline:principles` § Tensions names `principles_set_aside`, citing the kernel's `guideline:writing-records` § Principles, and the guideline's `standing` is `active`.
- The revised Decision keeps its text as ratified; this record is where the field's name in it is corrected.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
