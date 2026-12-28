---
backlog_item_uuid: edd7412b-3507-470e-9f03-a86e27ff550a
backlog_item_slug: use-case-supplied-by-member-reference
title: "A use case names the member who supplied it by a member reference"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [improvement]
discovered_on: 2026-12-22
discovered_by: "A sweep of free-text fields in every engine's record kinds, 2026-12-22"
trigger: "This repository's kernel pin moves to the commit where kernel pull request #17 (Change records and commit trailers) merges"
concerns: [vocabulary]
related_records:
  - {record_kind: guideline, record_uuid: 3e81f040-7705-4ef7-bfac-20cf26673242, record_title: "The Standard for a Record Kind"}
  - {record_kind: guideline, record_uuid: 88e96158-457b-49cf-9154-030eb3237b34, record_title: "Members, Grants and Ratification"}
---

# A use case names the member who supplied it by a member reference

## What

The use-case kind (`standard-modules/result-kind/use-case/record-kinds.yaml`) declares `supplied_by_member_uuid: {type: uuid}`, the member who supplied a use case when a person, not an engine, supplied it (`definition.md` § Who Makes and Uses It, § The Record, § Header). It holds a bare UUID, so nothing checks that it names a member. This item is to make it a reference to the member record, in the form kernel pull request #17 sets (§ Context to Resume).

## Why It Matters

- A bare UUID passes lint whatever it names: a mistyped UUID, or the UUID of some other record. The field's whole purpose is to say which member supplied the use case, so it should resolve to that member's record.
- Kernel pull request #17 asks for typed fields with little free text, and a link to another record is a `reference` limited by `reference_kinds` (`guideline:record-kind-standard` § What Every Kind Meets, 2, at that pull request's head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4). Members are a kernel kind (`member` in the kernel's `record-kinds.yaml`), held in the workspace (`guideline:members-and-grants` rule 2), as use cases are; both read at head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4.

## Context to Resume

- Found by a sweep of free-text fields across every engine's record kinds on 2026-12-22, then confirmed against `origin/main` at 0ddcddef27d5daddb5d82e2c3ec13f64868a626b. The declaration, `definition.md`, the template, both examples and the checks' tests use `supplied_by_member_uuid` as a bare UUID. `checks/src/use_case_checks/utils/stored_sources.py` treats `_by_` as marking an actor field.
- The form: a reference field is named for the one kind it points to, as a verb phrase followed by the kind (the kernel's `patterns/data-shape/relationship-field-names.md` at pull request #17's head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4). For a member this would be something like `supplied_by_member: {type: reference, reference_kinds: [member]}`. Confirm the name against that pattern and `RELATIONSHIP_FIELD_NAME` at the new pin.
- Kernel precedent to weigh: at pull request #17's head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4 the kernel itself still types some member fields as bare UUIDs in its `record-kinds.yaml` (`answer_owned_by_member_uuid`; a grant's `member_uuid`). If the kernel keeps a bare `_member_uuid` field as its form for actors, follow the kernel, or raise the question in the kernel, rather than diverge here. Check this before changing the field.
- Use cases are sealed: a confirmed one is never edited, only replaced by a new use case (`decision:2026-12-09-a-use-case-names-its-product-and-is-superseded-never-versioned`). Records already confirmed with `supplied_by_member_uuid` need an answer: an `engine-migrate` step, whose mechanical touch a Change covers as `migrated`, which raises no version and makes no citation out of date (the kernel's `guideline:versioning` § A Record's Number, rule 2, at head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4); or the old field kept readable.
- Changing the field is a change a conforming use case could fail, so the module's version rises (`decision:2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned`). Draft the module Decision.
- A reference naming who supplied something counts only when that member signed it, so a record cannot claim a member's authorship that member never gave: resolving to a member record is not enough, since a forger could name any member. It would extend the rule the kernel already holds for marks (`guideline:members-and-grants` § Signed Statements, rule 1) to supplier references. The maintainer has ruled this, and that the kernel builds the general mechanism, for every reference naming a member as the one who supplied something, in kernel pull request #17; neither is recorded yet (TODO(owner: maintainer): cite the kernel Decision that records them, merged with kernel pull request #17). At that pull request's head 9a50ba4d8fe196215272d3aa680d4bfb25e58f6a, a search of its records and code for a signature condition on a member named as supplier (`git grep` and `git log -G` on supplier and signed-by wording, 2026-12-28) found none. This repository builds no check of its own and adopts the kernel's at the pin move that is this backlog item's trigger. The member reference waits until the kernel's mechanism is in the pin: a pin that moves without it leaves this backlog item open rather than shipping the reference without the signature condition.
- Also in this declaration, found by the same sweep and could be done in the same change: `supersedes` is `references` with no `reference_kinds`, and could be limited to `use_case`.

## Intended Shape

- `record-kinds.yaml` declares the member reference in place of `supplied_by_member_uuid`. `definition.md`, the template, the examples and the checks' tests follow, and so does the actor-field rule in `stored_sources.py` if the name changes.
- Existing records are migrated or still read. The module version is raised and the Decision drafted, and the kernel's lint resolves the reference to a member record at the new pin.
- The member reference counts only when the member it names signed the use case, checked by the kernel's mechanism at the new pin. `definition.md` and the module Decision name the kernel Decision that records the rule rather than restating it.
