---
decision_uuid: 9cf507dd-d449-4589-822a-352a0ba2f934
decision_slug: 2026-12-09-a-technical-design-is-a-result-kind-whose-record-owns-its-folder
title: "A technical design is a result kind: one record, updated in place, owning the files in its folder"
record_schema_version: 1
scope: technical-design
decided_on: 2026-12-09
concerns: [documentation, repository-structure, decision-records]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T15:48:27Z"}
related_records:
  - {record_kind: decision, record_uuid: 8ec8e61b-94cd-49e7-8cb5-fd54c6d94a16, record_title: "Engines name slots and defaults; a project pins what it selects; a result lists its standards"}
related_paths: [standard-modules/result-kind/technical-design/definition.md, standard-modules/result-kind/technical-design/record-kinds.yaml, standard-modules/result-kind/technical-design/checks]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 3d3c3922-ff86-46f2-a1a5-0d41a2eba505, record_title: "Snapshot at the Boundary"}
  - {record_kind: principle, record_uuid: 4154ba71-8b0f-4a47-808c-8ad9b0760e95, record_title: "Follow the Precedent or Explain the Deviation"}
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
---

# A technical design is a result kind: one record, updated in place, owning the files in its folder

## Challenge Statement

The software-design engine produces one result kind, `technical-design`, and its ratified Decision that a technical design is precise enough that independent implementers fulfil the same responsibilities, layers and call graph names this repository as the home of the shared definition, which does not yet exist: until it does, that engine's list of the parts of a technical design is the working definition, and that Decision says the shared definition should take those parts as its starting point. Without a definition here, implementation and every other reader of a design have nothing to check a design against, and the kind carries no version of its own. The root Decision `decision:2026-12-03-engines-name-slots-and-a-result-lists-its-standards` adds that the definition must gain a list of the standards a design was made under before any design is confirmed.

The first full design, written in a member's workspace for one product, shows what a definition must hold. It is a main record and some thirty files beside it: three OpenAPI contracts, a semantics document per service, an event catalogue, an item schema per sort-key pattern and test specifications. Its header states a version number and a status, and lists its standards as free text; the kernel writes no version number into a file and stores no status on a sealed record. The kernel's lint reports every Markdown file beside the record as free-form content (`CONTENT_OUTSIDE_KINDS`), and in a governed directory it would report each as an unrecognized record, so the definition must say what those files are and how they are governed. The item schemas carry front matter that their own datastore module's pattern defines, so a kernel record header cannot be put on them.

## Decision

1. **`technical-design` is a result kind, defined by this module**, like `use-case`: its kind, parts, header, home, checks and versioning are here. The standard: `standard-modules/result-kind/technical-design/definition.md`.
2. **The parts are the software-design engine's twenty-five, by number and in order**, each a `##` section named `{n}. {Name}`, each holding its content or `Not applicable: {why}`; Deferred Scope, Open Questions, Design Choices and Risks hold `None.` when empty and always apply, as does Stack. Deferrals and open questions take checkable entry forms; an open question carries the proposal the design proceeds on.
3. **One record, stored once and updated in place**, at `products/{product_slug}/designs/{technical_design_slug}/technical-design.md`, confirmed under the capability `confirm-technical-design`. A design stores no status and no version number: its standing is computed from its mark; git holds its versions, and the kernel's version tool works out a number when one is needed (`decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages`). Nothing is copied per version: no folder, file or slug is made for one. A design is never replaced by another: the kind has no `supersedes`, and every change is made in place. How a change to a confirmed design is confirmed, given the kernel's one mark per record, is deferred to the maintainer's ruling (the definition's § Deferred From This Definition).
4. **The design's folder is its own, and exists because the design owns companion files.** Every other file in it is an owned file, listed in `owned_files` and named by the part it serves; owned files carry no record header and take the forms their own standards give them. Owned files belong only to a design held in a workspace; this may be revisited if a need arises. The confirmation mark covers the folder.
5. **The header names the use cases it realizes** (`realized_use_cases`, each read at a stated point, in the kernel's citation form), **the producing engine and the standard modules it was made under** (`made_under`, each by slug, UUID and a merged commit on the first-parent line, as the kernel's citation rule requires (the kernel's `guideline:versioning` § Citations, rules 2 and 6), so the record stays correct under squash merges; a snapshot taken while the design is a draft), and its product (`product_slug`).
6. **The checks any holder can run are rule-based, built as the module's tool** and offered to `engine-lint` as a check provider. The judgement checks of a design (whether readers derive the same inventory, whether anything was invented) stay the producing engine's.
7. **Supply by a person is not allowed:** the rulings the kind rests on name an engine as the producer.

## Rationale

A result kind is an interface between engines, so its definition needs a home every party can select and pin, and a version that tells one definition from the next; that is why the use case is defined here, and the technical design follows it. The parts are not reopened: the software-design engine ruled them, and its Decision anticipated that they would become the shared definition's parts. Taking them whole, numbers included, keeps every standard that cites a part by number correct and gives the list one home, here, to which the engine's list can defer.

The header follows the kernel rather than the first design. The kernel names a state by a commit and a thing by a UUID and writes no number, so a design is one record whose versions git holds, and citations to use cases and standard modules carry the merged commit they were read at. Recording the producing engine's and each module's commit in the header snapshots them at the moment the design is written; deriving them from the lock at read time would let a later lock change silently move a confirmed design's standards.

The owned files deviate from the use-case precedent, which is a single file. Changing a design in place, after confirmation too, is a second deviation: a confirmed use case is sealed and changed by a later version, while a design is never copied or replaced, so its changes are made where it is. A design's contracts, schemas and test specifications are each best held in their own form: an OpenAPI document is read by tools, and an item schema's front matter is defined by its datastore module. Making each a record would put a kernel header on files whose formats other standards own, and would need a mark on every file to confirm one design. A folder owned whole by the record in it, each companion file held there once and changed on its own, keeps one confirmation for one design, keeps each file in the form its standard gives it, and lets a check confirm that the record lists exactly the files beside it. The folder form is the kernel's own for a record that describes a folder (a consideration). What the kernel's lint does not yet do is treat the files in such a folder as the record's; until it does, a workspace's lint reports the Markdown files a design owns, and the checks of this module are what govern them.

Checks that need a fixed form of the inventory or of the test cases (traceability, layers and edges, negative tests) are not defined here, because the software-design engine has not yet settled those forms and says the case form waits for a trial. They remain that engine's checks, and move here only if the form they need becomes part of this definition.

**When to revisit:** when the kernel's lint treats the files in a record's folder as the record's (then nothing in a workspace's configuration is needed for them); when the software-design engine settles the forms of the inventory or the test cases, so their checks can run on the file; when results stamp the version of their kind; when a design needs a part none of the twenty-five covers; when a person needs to supply a design.

## Options Considered

### A result-kind module with one record, updated in place, that owns its folder (chosen)

**Advantages**

- Every reader selects and pins one definition, and checks a design against it, with a tool.
- One mark confirms one design, its owned files included.
- Owned files keep the forms their own standards give them; a contract stays a valid OpenAPI document.
- The record lists exactly the files beside it, so nothing is lost or left unowned without a finding.
- Use cases and standards are cited at stated versions, so a confirmed design cannot drift with them.

**Disadvantages**

- Until the kernel's lint treats a record's folder as the record's, a workspace's lint reports the Markdown files a design owns.
- The kernel's protections for sealed records read the record file, not its folder, until the same kernel change.
- The first design must change its header, its part headings, and its deferral and question forms to conform.

### Each owned document a record of its own kind

**Advantages**

- Every file passes the kernel's lint as it stands today.

**Disadvantages**

- A kernel header on files whose formats other standards own: the item schemas' front matter would collide with it.
- A mark per file to confirm one design.

### One Markdown record holding every part, contracts and schemas included

**Advantages**

- One file, which the kernel already reads.

**Disadvantages**

- Contracts and schemas lose the forms their tools read, and the record runs to thousands of lines.

### The definition stays with the software-design engine

**Advantages**

- One repository to change.

**Disadvantages**

- No reader outside that engine can cite it, and the kind has no version of its own.

## Consequences

- The software-design engine's list of parts can defer to this definition; that change is the engine's.
- A workspace that selects this module, places its designs at the home and lists the provider runs `technical-design-check` in `engine-lint`.
- A design written before this definition changes its header (no version number, no status; `made_under` and `realized_use_cases` in their forms; `owned_files`), its part headings and its deferral and question entries.
- Merge proposals that implement a design name it by its UUID and the merged commit it was read at.
- Owned Markdown files pass a workspace's lint once the kernel treats a record's folder as the record's; that change is the kernel's.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
