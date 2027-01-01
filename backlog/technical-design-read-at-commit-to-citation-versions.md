---
backlog_item_uuid: 3a1a164f-94fe-4b9e-b72c-f48113ed4e3c
backlog_item_slug: technical-design-read-at-commit-to-citation-versions
title: "Convert the technical design's retired read_at_commit to citation versions"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [debt]
discovered_on: 2026-12-22
discovered_by: "A sweep of free-text fields in every engine's record kinds, 2026-12-22"
trigger: "This repository's kernel pin moves to the commit where kernel pull request #17 (Change records and commit trailers) merges"
concerns: [vocabulary, change-control]
related_records:
  - {record_kind: guideline, record_uuid: cce0ca55-d384-480d-8ab7-71cc98bd7616, record_title: "Versioning"}
---

# Convert the technical design's retired read_at_commit to citation versions

## What

The technical-design module (`standard-modules/result-kind/technical-design/`) still declares `read_at_commit: {type: commit}` on its kind, and every part of the module follows it:

- `definition.md` § The Record (§ Header) and § Citing the Use Cases describe the design-wide `read_at_commit` and a citation's own `read_at_commit` or `read_after_change_uuid`;
- the template guides writers to it;
- the conforming example sets it;
- the module's checks read both keys as a citation's read point (`checks/src/technical_design_checks/domain/vocabulary.py`, `READ_POINT_KEYS`, used by `TECHNICAL_DESIGN_INPUTS`).

Kernel pull request #17 retires both keys (§ Context to Resume). Each citation then names the version it read in `version` (`v{n}`, or `v{base}+{tag}` while its Change is unmerged). This item is to convert the module to that form when this repository moves its kernel pin.

## Why It Matters

- At the new pin, the kernel's lint refuses `read_at_commit` on a citation or a result (`READ_AT_COMMIT`), so the module's conforming example fails, and so does any design written from its template. The pin move cannot pass lint without this conversion.
- A module that declares a field the kernel has retired teaches every engine that selects it a citation form the kernel refuses. The design and its implementers could then read different versions of a use case, which is the very fault the read point exists to prevent.

## Context to Resume

- Found by a sweep of free-text fields across every engine's record kinds on 2026-12-22, then confirmed against `origin/main` at 0ddcddef27d5daddb5d82e2c3ec13f64868a626b. `record-kinds.yaml` declares `read_at_commit`, and the module's definition, template, example, checks and tests use it. The pinned kernel today is 7a7156c74154d8573f1208eff86e581b6481bad4, before pull request #17.
- What pull request #17 states (head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4, a draft and unmerged when this item was recorded): `guideline:versioning` § Citations, rules 1, 2 and 5. Each citation is a reference object with `version`. `read_at_commit` and `read_after_change_uuid` are retired. `engine-lint` refuses `read_at_commit` (`READ_AT_COMMIT`), and `engine-migrate` rewrites each one in a record as the version it named.
- `engine-migrate`'s `read_at_commit` conversion rewrites citations in records, each as the version it named (the docstring of the kernel's `src/convergence_engine_kernel/migrations/cli.py` at head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4). It reads read points only from the front matter of Markdown files (`_version_read_points` in the kernel's `src/convergence_engine_kernel/migrations/cli.py` keeps only `.md` paths, and `has_read_points` and `versioned_read_points` in its `src/convergence_engine_kernel/versions/numbering.py` read only front matter, both at the same head), so it does not change this module's `definition.md` body, checks or tests, which are standards and code changed by hand. The template's commented guidance names `read_at_commit` in its front matter, so `engine-migrate --check` may list the template until those lines are rewritten by hand; whether its other steps rewrite the module's `record-kinds.yaml` is to be checked when the pin moves. Run `engine-migrate` over the examples, then make the hand changes.
- Converting this is a change a conforming design could fail, so the module's version rises by the definition's own table (`definition.md` § Versioning This Definition). Draft the module Decision the change needs.
- The same pin move changes more of this kind, each tracked elsewhere. `made_under` becomes `conforms_to` (the kernel's backlog item `backlog/citation-and-relationship-deferrals.md` at pull request #17's head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4, item 1). `related_records` is removed from every kind and replaced by typed `cites_{kind}` fields (the kernel's `decisions/2026/12/2026-12-15-a-record-cites-another-in-a-field-named-for-its-kind.md` at head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4). `realized_use_cases` does not fit the kernel's new relationship-field naming (the kernel's `patterns/data-shape/relationship-field-names.md` at pull request #17's head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4; a `references` field limited to `use_case` would be `realizes_use_cases`). Do them together.
- Pull request #17 also turns on `changes_required` by default, and the pull request that moves the pin installs the hooks and records its first Change (the kernel's `guidelines/changes-and-commits.md` at head c6d06d7d3bd1f0a3acba69dc496ee1ca75f7e7a4).

## Intended Shape

- `record-kinds.yaml` drops `read_at_commit`. `realized_use_cases` (or its renamed field) holds reference objects that each carry `version`.
- `definition.md` § The Record (§ Header) and § Citing the Use Cases describe the version form. The template guides it, the examples use it, and `TECHNICAL_DESIGN_INPUTS` checks for a `version` on each citation instead of `READ_POINT_KEYS`, with its tests updated.
- The module version is raised and the Decision drafted. The kernel's lint and the module's checks pass at the new pin.
