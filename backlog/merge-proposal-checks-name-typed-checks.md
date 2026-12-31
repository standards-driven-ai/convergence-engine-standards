---
backlog_item_uuid: b29534eb-a2a2-420b-9c73-ca8a72d76836
backlog_item_slug: merge-proposal-checks-name-typed-checks
title: "A merge proposal names each check it ran by a typed check field"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [improvement]
discovered_on: 2026-12-22
discovered_by: "A sweep of free-text fields in every engine's record kinds, 2026-12-22"
trigger: "This repository's kernel pin moves to the commit where kernel pull request #17 (Change records and commit trailers) merges"
concerns: [vocabulary, guardrails]
related_records:
  - {record_kind: guideline, record_uuid: 3e81f040-7705-4ef7-bfac-20cf26673242, record_title: "The Standard for a Record Kind"}
---

# A merge proposal names each check it ran by a typed check field

## What

A merge-proposal result lists the checks run on its head commit as `checks`, each entry `{check, outcome}`. `check` is free text, "by name" (`standard-modules/result-kind/merge-proposal/definition.md` § The Result, § Shape), and `MERGE_PROPOSAL_VALUES` only checks that it is text. Kernel pull request #17 adds typed fields for naming a check (§ Context to Resume):

- a `lint_check` type, a check ID that `engine-lint` registers;
- a reference to a guardrail record, as a waiver's `waives_guardrail` uses.

This item is to have each `checks` entry name its check through those forms, wherever the check is one of them.

## Why It Matters

- Consumers read `checks` to know which checks passed before acting (§ Who Makes and Uses It). With free text, `lint`, `engine-lint` and `task lint` can all name the same check, and nothing confirms that the named check exists. A consumer cannot tell whether a required check is among those that ran.
- A typed name lets a consumer, and the module's own tool, confirm that a lint check exists and that a guardrail resolves to its record, as pull request #17 does for waivers (§ Context to Resume).

## Context to Resume

- Found by a sweep of free-text fields across every engine's record kinds on 2026-12-22, then confirmed against `origin/main` at 0ddcddef27d5daddb5d82e2c3ec13f64868a626b. In the definition and in `checks/src/merge_proposal_checks/utils/checks/values.py`, a check's name is text. The conforming examples name `tests`, `types` and `lint`.
- What pull request #17 states (head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4, a draft and unmerged when this item was recorded): `lint_check` is a field type for a check ID lint registers. A waiver names what it waives in exactly one of `waives_guardrail` (a reference with `reference_kinds: [guardrail]`) or `waives_lint_check`. See the kernel's `artifact-types/registry.md` § The Record Header, rule 4, and the kernel Decision that types a waiver's fields (`decisions/2026/12/2026-12-22-a-waiver-names-what-it-waives-and-its-hashes-and-paths-are-typed.md` at that head).
- A merge proposal is a YAML result, not a record kind, so `engine-lint` does not read it (`definition.md`, § Running the Rule-Based Checks). The typed forms are applied by the module's own tool, `merge-proposal-check`, and by its definition. The kernel's types are the forms to follow, not a mechanism that runs here. Where the tool needs the list of lint check IDs, or a guardrail's record, it reads them from the kernel at the pin and from the repository the proposal names.
- Open question: the examples' `tests` and `types` are neither lint checks nor guardrails. They are project checks such as a test suite or a type checker. They need a form too. One option is a vocabulary of check kinds held by this module. Another is the project's own check name kept as text beside a kind. Each entry might hold exactly one of `lint_check`, `guardrail`, or a kind from that vocabulary, as a waiver holds exactly one of its two fields.
- Tightening `checks` is a change a conforming result could fail, so the module's version rises by the definition's table (§ Versioning This Definition). Draft the module Decision.
- Not part of this item, also found by the sweep: `implements.fulfils` could be references to the use cases or responsibilities, `repository.workspace_reference` a reference, and `proposal.address` a URL type, which the kernel does not have.

## Intended Shape

- `definition.md` § Shape gives each `checks` entry exactly one of `lint_check`, `guardrail` (a reference to the guardrail record) or the form chosen for project checks, beside `outcome`.
- `merge-proposal-check` validates each form. The examples and their expected findings are updated, the module version is raised and the Decision drafted.
