---
decision_uuid: 3c9fa385-6122-49c3-b3d5-2c1f0e611664
decision_slug: 2026-12-09-the-merge-proposal-result-is-a-result-kind
title: "The merge-proposal result is a result kind, defined in a module every reader can select"
record_schema_version: 1
scope: merge-proposal
decided_on: 2026-12-09
concerns: [change-control]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_paths: [standard-modules/result-kind/merge-proposal/definition.md, standard-modules/result-kind/merge-proposal/checks]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 3d3c3922-ff86-46f2-a1a5-0d41a2eba505, record_title: "Snapshot at the Boundary"}
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
---

# The merge-proposal result is a result kind, defined in a module every reader can select

## Challenge Statement

An engine that turns a ratified design into code hands over a reference to a merge proposal: `software-implementation-convergence-engine` ruled that its result is a `merge-proposal` (its Decision 2026-12-06-implementations-result-is-a-merge-proposal, ratified), and that an upkeep change is handed over the same way (its Decision 2026-12-09-upkeep-is-a-merge-proposal-and-rehearsal-belongs-to-operations, ratified). They are cited here in words: a standard module cannot cite an engine. The result is read outside the engine that produces it: by operations, by the design side, by a steward and by whoever reviews and merges. None of them can cite an engine's records (the kernel's `guideline:repository-routing`), so none of them has a definition to check a result against, and the kind cannot carry a version of its own. The question arises for every merge proposal handed over and every party that reads one.

## Decision

1. **`merge-proposal` is a result kind, defined by this module**, like `use-case`: a reference to one proposal to merge a branch of code into a base branch, wherever it is hosted, with its shape, its checks and its versioning here.
2. **The shape is the one the implementation engine's two ratified Decisions rule, except in how it cites a design and a standard**: repository, proposal, head, base, `implements`, `checked_against`, checks and state. `implements` takes one of two forms, one for design work (the design by its UUID alone, rather than with a version as those Decisions have it, and what of it is fulfilled) and one for upkeep (the standard module in force it is made under, and its scope). Every standard, in upkeep and in `checked_against`, is cited by its module's UUID, slug and version, never by a commit.
3. **A result describes exactly one head commit**, and is updated to the new head, with its checks run again, when new commits land.
4. **A host's pull request, merge request or change proposal is a merge proposal**, and no field name names a host's vendor.
5. **Supply by a person is not allowed:** the rulings it rests on name an engine as the producer.
6. **The checks run on the result alone,** as the module's own tool. The result is a YAML document, which the kernel does not read as a record of a standard module's kind, so the module declares no record kind and its checks are not run by `engine-lint`.

The standard: `standard-modules/result-kind/merge-proposal/definition.md` § Who Makes and Uses It, § The Result and § Checks.

## Rationale

A result kind is an interface between engines, so it needs a home every party to it can select and pin, and a version that tells one definition from the next. A definition held in the engine that produces the result can be read there alone; a module in this repository is selected by the producer and every reader alike, and its release tag versions it. The shape itself was ruled where the result is produced, by the two Decisions this one cites; this Decision reopens only how it cites a design and a standard, and gives it the home and the checks a result kind has. A design is named by its UUID alone, not by a version, because the kernel writes no version number into a file and keeps semver for interfaces and packages, which a design is not (`decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages`). A standard module is cited by UUID, slug and version, never by commit, so a result reads the same whichever way the module was selected.

Describing one head commit keeps the result a snapshot of what was checked: checks claimed for one commit say nothing about the next, so a result that followed the branch without being checked again would claim checks for code they were never run on. A name and fields free of any host's terms let the result describe any host's unit of proposed code, and let a reader understand it without knowing which host holds it.

The checks follow the `use-case` precedent: the definition owns every check that runs on the file, built as a tool with tests, the examples as its fixtures. The deviation is where they run: a `use-case` is a Markdown record whose kind the module declares, so `engine-lint` can hand its records to the module's check provider, while a merge-proposal result is YAML data, which the kernel refuses as a standard module's record kind. The tool therefore runs on its own, on any result file.

**When to revisit:** when the kernel reads a standard module's YAML kinds, so the checks can run in `engine-lint`; when results stamp the version of their kind (the kernel's `backlog:stamp-result-kind-versions`); when the kernel is released by version, so `checked_against.kernel` takes its released form; when a person needs to supply a merge proposal as a result; when a host's unit of proposed code does not fit the fields.

## Options Considered

### A result-kind module in this repository (chosen)

**Advantages**

- Every reader, in any engine, selects and pins one definition and checks a result against it.
- The definition is versioned by its release tag, so a change a conforming result could fail is told apart from one it could not.
- Its checks are a tool with tests, runnable by anyone holding a result.
- It sits beside `use-case`, so every result kind is defined the same way.

**Disadvantages**

- The producing engine must select and pin the module, and move the pin to take a change.
- Until results stamp their kind's version, a result does not say which version it follows.
- Its checks run as their own tool, not in `engine-lint`, until the kernel reads YAML kinds from a standard module.

### The definition stays with the producing engine

**Advantages**

- One repository to change when the shape changes.

**Disadvantages**

- No reader outside that engine can cite it, so none can check a result against it.
- The kind carries no version of its own, apart from the engine's.

### Each reader writes the shape it expects

**Advantages**

- No dependency on another repository.

**Disadvantages**

- Copies drift, and a result one reader accepts another refuses.

## Consequences

- The producing engine selects this module and cites it for the result's shape, keeping only its own rules on handing results over.
- `merge-proposal-check` checks any result file and reports findings by check and field.
- A later change to the shape is a release of this module, under § Versioning This Definition.
- A later Decision in the implementation engine revises the part of its earlier Decision that names a design's version, so that it names the design by its UUID alone and cites standards by UUID, slug and version; the earlier Decision is not edited.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
