---
backlog_item_uuid: d9e9a79c-ea7d-42fc-99b6-53acec769d0f
backlog_item_slug: load-use-case-checks-in-engine-lint
title: "Load the use-case checks through engine-lint where an engine selects the module"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-03
discovered_by: "Building the use-case rule-based checks as a tool"
trigger: "This module is released with a tag"
concerns: [guardrails, standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 146d7a83-1421-45b5-a2b3-879346bd6f0c, record_title: "The definition owns every check that runs on the file; the producer keeps what only it can judge"}
  - {record_kind: decision, record_uuid: 4efde055-a859-4d71-87ca-e6e45f574393, record_title: "Engines and standard modules extend the record kinds by declaration, and one engine-lint loads their checks"}
related_paths: [standard-modules/result-kind/use-case/checks, standard-modules/result-kind/use-case/record-kinds.yaml]
---

# Load the use-case checks through engine-lint where an engine selects the module

## What

Let an engine that selects the use-case module run its rule-based checks as part of `engine-lint`, instead of running `use-case-check` beside it.

## Why It Matters

Until then the checks run only when someone runs the tool, so a use case in a workspace can reach review without them. Lint already runs on every commit; through it, the checks would too.

## Context to Resume

- Built here: the adapter `checks/src/use_case_checks/handlers/engine_lint.py`, declared in `module.yaml` under `provides.check_providers` (provider `use-case`, the kernel's provider API version 1, the kernel's `artifact-types/registry.md` § Module Manifest, Check providers). The kernel's loader, `engine-module` and `extensions:` exist at the kernel commit this repository pins.
- Verified on 2026-12-06: a scratch workspace that selected this module with `engine-module add` and listed `extensions: [use-case]` got exactly the near miss's rule-based findings from `engine-lint`, and none for the conforming example. The kernel's own tests run the same against a copy of this module in `tests/fixtures/modules/standards-repository/`, taken before the rulings of 2026-12-06.
- What remains, in order: the module is tagged `use-case-0.1.0` on the default branch (a full commit is also a valid pin); the kernel's fixture copy is refreshed from it; each repository that holds use cases moves its kernel pin to a commit with the loader, runs `engine-module add use-case`, and adds `extensions: [use-case]` to its `.engine-lint.yaml`.
- Use cases live in workspaces (`record-kinds.yaml`, `repository: workspace`), so the lint that runs these checks is a workspace's. An engine that only cites the definition selects the module to pin it, and lints no use case of its own.
- `USE_CASE_VERSIONS` reads earlier versions from the files beside the one checked, which under lint are the workspace's other use cases.
- The closed-question checks are `backlog:build-the-use-case-closed-question-checks`.
- Mutation testing of the tool is deferred to the end of the project (ruled 2026-12-06). When it runs, `mutmut` 3.8.1 needs `libcst` built from source on this platform (libcst 1.9.0, the latest release, has no wheel for CPython 3.14 on Intel macOS: PyPI, "libcst" § Download files, https://pypi.org/project/libcst/#files, read 2026-12-08), which needs a Rust toolchain.

## Intended Shape

A workspace's `task lint` runs the rule-based checks on every use case it holds, through `engine-lint`, with the module pinned in its `selected-modules.yaml`.
