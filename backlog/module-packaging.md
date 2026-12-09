---
backlog_item_uuid: c5011c5c-2e25-4f2b-932e-0a9915838786
backlog_item_slug: module-packaging
title: "Package the use-case module so an engine pins it and lint loads its kind"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-11-30
discovered_by: "Drafting the use-case definition 0.1.0"
trigger: "This module is released with a tag, or an engine first selects it"
concerns: [repository-structure, standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 4efde055-a859-4d71-87ca-e6e45f574393, record_title: "Engines and standard modules extend the record kinds by declaration, and one engine-lint loads their checks"}
  - {record_kind: decision, record_uuid: e019e66b-44bf-4b55-88e9-98f2fc72f738, record_title: "Engines cite only the kernel and the standards they select, and state their own boundaries"}
related_paths: [standard-modules/result-kind/use-case/module.yaml, standard-modules/result-kind/use-case/record-kinds.yaml]
---

# Package the use-case module so an engine pins it and lint loads its kind

## What

Make the use-case module something an engine selects and pins at a version, so lint loads its kind from the pinned module.

## Why It Matters

Until then an engine cannot pin the module or let lint load the `use_case` kind, and no relationship can target a use case by UUID through the pinned module. Meanwhile engines cite the definition by its path and version (`standard-modules/result-kind/use-case/definition.md`, 0.1.0), and nothing checks a use case's header.

## Context to Resume

- `module.yaml` is in the kernel's manifest shape, with the version carried only by the release tag `use-case-{MAJOR.MINOR.PATCH}`. The kernel pins a module as a directory at a git commit, through `selected-modules.yaml` and its lock (the kernel's `guideline:standard-modules`), so the module needs no `pyproject.toml` of its own.
- The kernel loads a selected module's `record-kinds.yaml` and lints its records; the checks it adds run under `extensions:` (`backlog:load-use-case-checks-in-engine-lint`).
- The capability `confirm-use-case` is named by the declaration's `signed_by`; how it is registered and granted follows the kernel's `guideline:members-and-grants`.

## Intended Shape

The module is tagged on the default branch; an engine lists it in `selected-modules.yaml`, pins it, and drops its prose citation of the definition for the pinned module. The item is resolved when the first engine does.
