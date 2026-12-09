---
guideline_uuid: 9c24ad21-df35-428f-a69e-fa04376f5440
guideline_slug: modules
title: "Modules, Slots and References"
record_schema_version: 1
standing: active
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 3d3c3922-ff86-46f2-a1a5-0d41a2eba505, record_title: "Snapshot at the Boundary"}
related_records:
  - {record_kind: decision, record_uuid: 4b392d66-dfef-4246-8bf0-02d345db0021, record_title: "Official standards shared between engines live in one open-source repository"}
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
  - {record_kind: decision, record_uuid: 2f995835-9ad9-41a6-8b36-32f860b8ebe5, record_title: "A path is never an identifier, and a module is retired, never deleted"}
  - {record_kind: decision, record_uuid: 8ec8e61b-94cd-49e7-8cb5-fd54c6d94a16, record_title: "Engines name slots and defaults; a project pins what it selects; a result lists its standards"}
  - {record_kind: decision, record_uuid: bb1a3697-8de9-4130-bfa0-fae474e2c628, record_title: "Decisions about standards as a whole live at the repository's root; a Decision about one standard lives in its module"}
---

# Modules, Slots and References

Where a shared standard lives, what a module holds, how its statements and the module itself are referred to, how engines and projects select modules, and where a Decision about a standard lives. Read it before writing, moving, citing or retiring a module, or recording a Decision here. Where a module sits in `standard-modules/`: `guideline:classification-and-placement`.

## Where a Standard Lives

- Official standards shared between engines live in this repository, open-sourced with the kernel and the engines. What every engine needs unchanged stays in the kernel; what one engine alone uses stays in that engine.
- A selectable standard is a module in its own folder. Every selectable module lives in this repository, an engine's own part included.
- A standard is a living, versioned module. A Decision records only why the standard is shaped so.

## What a Module Holds

- **One shared standard per subject.** A standard is a module: its parts, each a record of its kind (principle, rule, guideline, pattern), are written, selected, pinned and released together. Parts become separate modules only when each is useful alone and behaves as expected alone.
- **A record's `scope`** marks where it belongs: `repository` for what holds whichever standards are selected, or the slug of the module it belongs to. The reach of general guidance is written "Applies to", since `scope` has this one meaning. Until the kernel checks `scope` and homes inside modules, review checks them.
- **Engine-wide or the standard's.** A statement is engine-wide only if it would still hold after the group filled its slot with a different standard; otherwise it belongs to the standard that fills the slot.
- **What is shared.** A shared standard holds every statement the engines that use it must read alike. The test: could the other engine ignore this entirely and the two results still agree? If not, it is shared.
- **An engine's own part** is an ordinary module that requires the shared one. It holds only that engine's procedure, never loosens, tightens, restates or reinterprets a shared statement, and carries no version of the shared standard; the project pins both.

## Statement Identifiers

- Every shared statement has a permanent word identifier (`layered-functions#edges-point-down`), never renamed or reused.
- Identifiers are unique per module, so a statement keeps its identifier when it moves between the module's parts.
- An engine's part cites statements only by identifier, and only of its own module or a module its module requires directly.
- A change to the shared standard lists the identifiers it alters.
- Version ranges wait until the shared standard reaches 1.0.0.

## Paths and Identity

- A path is never an identifier. Across repositories a reference carries the module's UUID and slug; a slug is unique per publisher across the whole repository.
- A path is valid only with the commit it was read at. Inside a repository, a rule-based check confirms each path exists; outside, any stored path sits beside a pinned commit.
- Moving a pin re-resolves every selected module by slug and fails loudly if one is not found. Until a program does it, it is a written step in the pin-update procedure.
- A module's root is any directory holding `module.yaml`; tools find modules by walking for `module.yaml`, never by depth.
- No ledger of moves: the UUID never changes and git records the rename.
- A module is never deleted. It is retired in place, and its manifest names its successor.

## Slots and Selection

- An engine names the jobs a standard can fill (slots), says whether each is required, and names a default for each by UUID, slug and version range. It never bundles or pins a selectable standard.
- The group records what it selected, at exact versions, per project, so standards that conflict may both be downloaded as long as they are never active in one project. A project that selects nothing gets the defaults.
- A result lists the standards it was made under, and an engine that builds on the result applies the same ones. The list goes into the `technical-design` definition before any design is sealed.

## Where a Decision Lives

- **The test:** would this Decision still bind if any one module were retired? If yes, it is about standards as a whole and lives in `decisions/` at this repository's root, with `scope: repository`. If it would fall with one module, it lives in that module's `decisions/`, with the module's slug as its `scope`. In either home a Decision is filed by the year and month of its `decided_on`, `decisions/{YYYY}/{MM}/{slug}.md` (the kernel's `guideline:writing-records` § Decisions). `decisions/registry.md` lists every Decision under its home.
- **At the root:** the directory rule and each domain's admission; the rule for adding a classification value; how principles are defined and referenced; what a bundle must pass.
- **Not here:** a rule that binds every repository that publishes modules belongs to the kernel, since another publisher must obey it without citing this repository. A rule that selecting repositories must cite belongs in a module or the kernel, because a selecting repository can cite a selected module's Decisions but not this repository's root Decisions, which travel with no module.
- **A repository never supersedes, revises or retires a record inside a module it selects.** A consumer that disagrees writes an override record of its own; the module's publisher changes the module. The kernel enforces this on every selecting repository.
