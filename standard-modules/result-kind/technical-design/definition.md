# The `technical-design` Result Kind

> **Draft.** The ruling it rests on is a Decision in this module's `decisions/` (§ Decisions Behind This Definition); a ratified Decision carries the mark, and none is in force until it reaches the default branch.

## Summary

A technical design describes one product's system as a whole, built up from the use cases it realizes, precisely enough that independent implementers given only the design and the standards it was made under build the same responsibilities, at the same layers, with the same call graph, contracts and records, and pass the same test cases. It is one record, `technical-design.md`, and the files it owns beside it in its folder: contracts, event catalogues, item schemas, test specifications and whatever else a part is best held in. Implementation builds against a confirmed design.

## What It Is Not

- **Not a use case.** It names the use cases it realizes and maps them to the system through responsibilities; what an actor needs stays in the use case.
- **Not a record of one change.** It describes the system as it is designed, never a delta from the system as built; whoever implements works out the change.
- **Not code**, infrastructure code included, and not the running or operating of the system.
- **Not a method for making one.** How a design is drafted, which choices belong to the design and which to implementation, and the checks a producer runs before offering a design (whether independent readers derive the same inventory, whether anything was invented, whether interfaces are explicit) are the producing engine's own standards. This definition says what a design is and what any holder can check on its files.

## Who Makes and Uses It

- **Producers.** An engine that lists `technical-design` in its `produced_result_kinds`. Supply by a person is not allowed (`module.yaml`, `supply_by_person_allowed`).
- **Consumers.** Implementation, which builds against a confirmed design and reports what the design left undecided; whoever reviews a design before it is confirmed; the merge proposals that name the design they implement.
- **Checkers.** Anyone holding the design's folder. Every check in § Checks runs on the record and the files in its folder, except where it reads the lock (§ Checks). The producer runs them before offering a design for confirmation; an engine that receives a design as a result assumes it passed them and does not run them again.

## The Record

A design is a Markdown record of the kind declared in `record-kinds.yaml`: one record, stored once and updated in place, identified by a standing UUID, held in a workspace. The kernel's record header rules apply to it, the slug matching the folder its home names rather than the file's name (the kernel's `artifact-types/registry.md` § The Record Header).

### Header

| Field | Holds | Read by |
| --- | --- | --- |
| `technical_design_uuid` | A version-4 UUID minted by the kernel's tool (`engine-record mint-uuid standing`); never typed or invented | The kernel's lint; every reference to the design |
| `technical_design_slug` | Words joined by hyphens, naming the system; equal to the design's folder name | The kernel's lint; `TECHNICAL_DESIGN_OWNED_FILES` |
| `title` | The system's name, `{Product}: Technical Design of the System`; equal to the single H1 | The kernel's lint; readers |
| `product_slug` | The product whose system it designs; equal to the directory under `products/` (§ Home and Owned Files) | The kernel's lint (the home); `TECHNICAL_DESIGN_OWNED_FILES` |
| `written_on` | The date the design was first written | Readers |
| `realized_use_cases` | Each use case the design realizes, as a reference object of kind `use_case`, each with a read point (§ Citing the Use Cases); absent only when Inputs does not apply | `TECHNICAL_DESIGN_INPUTS`; the kernel's lint (references); implementation |
| `read_at_commit` | The merged commit every citation in the design was read at, unless a citation names its own | The kernel's lint (`READ_AT_COMMIT`); `TECHNICAL_DESIGN_INPUTS` |
| `made_under` | The producing engine and the standard modules it was made under, each pinned (§ Standards It Was Made Under) | `TECHNICAL_DESIGN_MADE_UNDER`; the engine that builds on the design |
| `owned_files` | Every other file in the design's folder, as repository paths (§ Home and Owned Files); absent when there is none | `TECHNICAL_DESIGN_OWNED_FILES`; the kernel's lint (paths) |
| `ratified` | The confirmation mark, made under the capability `confirm-technical-design`; absent while the design is a draft | The kernel's standing; `TECHNICAL_DESIGN_MADE_UNDER` |
| `related_records` | Other records it relates to, as reference objects | The kernel's lint (references); readers |

A design stores no status and no version number. Its standing is computed from its confirmation mark: a draft until it carries the mark and is on the default branch; then in force, approved for implementation. Git holds its versions, and the kernel's version tool works out a number when one is needed (`decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages`; the kernel's `guideline:versioning` § A Record's Number).

### Citing the Use Cases

A design cites each use case it realizes by its UUID and the state it was read at, in the kernel's citation form (the kernel's `guideline:versioning` § Citations): a reference object in `realized_use_cases` with its own `read_at_commit`, or `read_after_change_uuid` for a use case changed in the same request, or with neither where the design's own `read_at_commit` holds for it. A use case read at no stated point would let the design and its implementers read different versions of it.

### Standards It Was Made Under

`made_under` lists the engine that produced the design and each standard module the design applies, so the engine that builds on the design applies the same standards at the same versions (`guideline:modules` § Slots and Selection):

```yaml
made_under:
  - {engine_slug: example-design, engine_uuid: fa3d9185-91d9-46ee-b13f-a81f9837419d, commit: 3c8e1f0a9b7d6c5e4f3a2b1c0d9e8f7a6b5c4d3e}
  - {module_slug: http-apis, module_uuid: 0eac9242-e9df-499f-bf1b-57ab2243538d, commit: 7d1e2f3a4b5c6d7e8f9011223344556677889900}
```

- One entry names the producing engine, `{engine_slug, engine_uuid, commit}`, once, its slug and UUID as the engine's own manifest holds them (`decision:2026-11-25-record-header-and-identity-fields`). The result kind implies an engine made the design; naming it, at the commit it ran at, says which.
- Each other entry names one standard module, `{module_slug, module_uuid, commit}`, in the form the selected-modules lock gives it; a module appears once. The design's own module, this one, is not listed until results stamp the version of their kind (`backlog:stamp-result-kind-versions`).
- Each `commit` is a full commit hash, and a merged commit on the first-parent line of the default branch of the repository that holds the engine or module, never a branch commit, as for every citation (the kernel's `guideline:versioning` § Names, rule 2, for the full hash; § Citations, rule 2, for the merged commit, and rule 6 for modules cited through the lock). A commit already on that line stays there under every merge method, squash merging included.
- The list is a snapshot taken when the design is written or changed: while the design is a draft, each module entry agrees with the lock where the design sits; once confirmed, it is never compared with a later lock.

### Home and Owned Files

`products/{product_slug}/designs/{technical_design_slug}/technical-design.md` in the workspace. The folder is the design's, named by its slug, and exists because the design owns companion files: it holds the record and every file the design owns. The directory under `products/` equals `product_slug` (`HOME_FIELD`), and the folder's name equals `technical_design_slug`.

- **Owned files** are every other file in the folder, each changed on its own, at any depth, hidden files (a name starting with a dot) aside. Each is listed in `owned_files` by its repository path, and the folder holds no file the list leaves out.
- **Each owned file is the one home of what it holds**, in the form its own standard gives it: a contract in OpenAPI, an item schema in its datastore module's form, test specifications in the form § Deferred From This Definition holds open. No owned file carries a record header.
- **The part an owned file serves names it** by its path inside the folder, in backticks (`contracts/loans.v1.openapi.yaml` in 7. Contracts), so a reader of the record finds every file from the part it belongs to.
- **Owned files belong only to a design held in a workspace**, the kind's one home; `owned_files` has no meaning elsewhere. This may be revisited if a need arises.
- **Confirmation covers the folder.** The mark on the record confirms every owned file as it stands.

```text
products/library-catalogue/designs/library-catalogue-system/
  technical-design.md
  contracts/loans.v1.openapi.yaml
  test-specifications/unit-loans.md
```

### Parts

Each part is a `##` section, numbered and named as below, in this order, and no other `##` section appears. `TECHNICAL_DESIGN_PARTS` reads them, and implementation builds from them. The parts keep their numbers, so a standard that cites a part by number stays correct; a part is added only at the end. Prose before the first part (what the system is, a table of the owned files) is allowed.

A part holds its content, or states that it does not apply to this system, as one paragraph: `Not applicable: {why}`. Four parts list items and hold exactly `None.` when the design has none: 13. Deferred Scope, 14. Open Questions, 22. Design Choices, 23. Risks and Accepted Debt; these four and 25. Stack always apply.

| Part | Holds |
| --- | --- |
| 1. Inputs | Each use case designed, by its UUID, and the acceptance criteria covered; any other input in force. Not applicable only in a product's first design, which records its stack before any use case is designed |
| 2. Responsibilities | Each named kind of work, defined once and assigned to one layer; use cases map to the design through these |
| 3. Responsibility Inventory | Each responsibility each use case calls for: its type and parameters, layer, what it takes and returns, its typed errors, its call edges and its language-neutral id |
| 4. Execution Order and Timing | The order of effects, failure precedence across several effects, whether a caller waits, concurrent groups and their join, background work, ordering between asynchronous parties, ceilings and limits |
| 5. Where Managers Sit | Transaction, error and retry handling, named on the use-case function that holds each |
| 6. Data | Record shapes, their owner and schema version, and what is derived rather than stored |
| 7. Contracts | Every external contract (endpoints, events, messages, component props, template variables), written contract first |
| 8. Validation | For each boundary, the rules in their fixed order and the typed error each failure raises |
| 9. User Experience and Interface | Screens and states, interaction, keyboard and focus, and how a supplied visual identity is realized |
| 10. Infrastructure | The platform resources the system runs on, how each is configured and how they connect, naming no infrastructure-as-code tool |
| 11. Migration Plan | When persisted data changes: the pattern, steps, order against deploys, invariants, how to verify and when to stop |
| 12. Test Specifications | Language-neutral test cases with ids, each citing the criterion it proves; integration cases where the truth lives in an engine such as a datastore or broker |
| 13. Deferred Scope | Each deferral the design adds (§ Deferrals) |
| 14. Open Questions | Each point the inputs and standards do not settle (§ Open Questions) |
| 15. System Context | The actors and outside systems, and every interface that crosses the boundary, each pointing to its contract |
| 16. Quality Targets | Each quality criterion of the use cases and each quality of the system as a measurable target, how the design meets it and how it is measured |
| 17. Capacity and Cost | The expected load and its growth, the resources needed at that load, and what drives the cost |
| 18. Dependencies and Their Failures | Each outside system, platform service and named package: what it is relied on for, how it fails, and what the system then does |
| 19. Security and Privacy | Trust boundaries and the assets each protects; the threats in each category of a named threat model and what answers each; who may do what; each kind of personal data held, its purpose, storage, retention and deletion |
| 20. Observability | The logs, metrics and traces emitted, with their fields, and the conditions that raise an alert |
| 21. Rollout and Rollback | The release order, how old and new versions coexist, any switch that turns behaviour on, and the condition and steps for rolling back |
| 22. Design Choices | Each significant choice the standards do not already make, with the alternatives weighed and why the chosen one wins |
| 23. Risks and Accepted Debt | Known risks to the design's targets and debt taken on knowingly, each with what would retire it |
| 24. Glossary | Each domain term the design uses, defined once |
| 25. Stack | For each layer: the choice, the inputs it rested on, the rule that produced it, the assumptions that must stay true and the review at selection |

### Deferrals

Each item the design defers records what was left out precisely enough that nobody has to work it out again. The use cases' own Out of Scope items stand in the use cases; only what the design adds is listed here.

```markdown
### DS-1: Renewal reminders

- **Target:** A borrower is told two days before a loan is due, with a link that renews it.
- **Reopens when:** The library adopts a way to send messages to borrowers.
- **Gap meanwhile:** A borrower checks the loans page for due dates.
```

- **Target**, **Reopens when** and **Gap meanwhile**, once each and in that order. Prose may stand before the first deferral.

### Open Questions

A design never fills a gap by invention: each point the inputs and standards do not settle is a question, with the answer the design proceeds on meanwhile, so implementers follow one answer rather than each choosing their own.

```markdown
### Q-1: Does a renewal also publish an event for other services?

- **Affects:** 7, 15
- **Proposal:** No event until a second service needs one.
- **Settles it:** The member who owns the library catalogue.
```

- **Affects** (the parts, by number, or the identifiers the answer could change; never `None`), **Proposal** and **Settles it**, once each and in that order.
- A question answered is removed from the design, its answer recorded where it belongs: in the design's parts, in a use case, or in a Decision.

### Identifiers and Citing a Part

| Item | Identifier | Cited from elsewhere as |
| --- | --- | --- |
| Part | its number | `{technical_design_slug} part {n}` |
| Deferral | `DS-{n}` | `{technical_design_slug} DS-{n}` |
| Open question | `Q-{n}` | `{technical_design_slug} Q-{n}` |
| Owned file | its path inside the folder | `{technical_design_slug}/{path}` |

Each identifier is unique within the design. A reference object citing a part uses `part` (`{record_kind: technical_design, record_uuid: …, record_title: …, part: "7"}`).

### Changing a Design

- A design is stored once and updated in place, its owned files included; nothing is copied and no version is stored. Git holds its versions (the kernel's `guideline:versioning` § A Record's Number).
- Designing a further use case into the system, or any other change, edits the design and the files it owns where they are.
- A design is never replaced by another: the kind has no `supersedes`, and every change, however large, is made to the design in place.
- Which changes to a confirmed design force rework in code built against it is not yet ruled (§ Deferred From This Definition).

### Confirmation

A design comes into force when a member holding the capability `confirm-technical-design` marks it (`ratified`), and it is on the default branch; the kind's declaration names that capability as its `signed_by` (`record-kinds.yaml`). How a grant names a standard module's capability is the kernel's to rule (the kernel's `guideline:members-and-grants` § Grants). A kernel Decision not yet merged, `decisions/2026/12/2026-12-09-a-grant-names-a-standard-modules-capability-qualified-by-its-slug.md` in the kernel repository (read at commit `fc23fc33aa799e714634948c37e3ff1032a04afb`), names it bare, `confirm-technical-design`, where the module is selected, and qualified by the module's slug with a slash, `technical-design/confirm-technical-design`, anywhere. A design is put forward for confirmation only when every check in § Checks passes, with the producer's own checks. Who holds the capability is the group's to grant.

### Deferred From This Definition

- **The forms of the responsibility inventory and the test cases.** Target: each a fixed form here, with rule-based checks that every acceptance criterion traces to test cases and that the call graph keeps the layer rules. Reopens when: the producing engine settles the forms in a trial. Gap meanwhile: each design states its own form in parts 3 and 12, and implementation reads it there.
- **Which changes to a design force rework.** Target: a rule here naming the changes to a confirmed design that force rework in code built against it. Reopens when: a confirmed design is first changed. Gap meanwhile: each Change to a design declares whether it alters or corrects it (the kernel's `guideline:versioning` § A Record's Number, rule 2); the rule would add which alterations force rework.
- **Confirming a change to a confirmed design.** Target: how a change made in place to a confirmed design is confirmed, and whether the kind stays sealed or becomes living, given that the kernel keeps one mark per record (`decision:2026-11-26-ratification-is-a-mark-backed-by-a-grant`). Reopens when: the maintainer rules on it, before any confirmed design is changed. Gap meanwhile: no confirmed design exists yet, and the first change to one waits for this ruling; until then the kind is declared sealed, as `record-kinds.yaml` says.
- **Owned files under the kernel's lint.** The kernel's lint does not yet treat the files in a record's folder as the record's, so a workspace's lint reports the Markdown files a design owns (`backlog:kernel-lint-treats-a-records-folder-as-the-records`).

## Checks

One family: six rule-based checks, stated so a program implements them exactly, and built as a tool, `technical-design-check` (`checks/`, § Running the Checks). Each finding names the check and where it is: a part's name, an entry's identifier, a header field (`made_under[0]` counts from 0), or an owned file's path inside the folder. The header's fields and types are checked by the kernel's baseline lint against `record-kinds.yaml`; this definition adds what that lint cannot see.

| Check | Fails when |
| --- | --- |
| `TECHNICAL_DESIGN_PARTS` | A part is missing, out of order, repeated or empty; a `##` section is not a part; a part opening `Not applicable` gives no reason after `Not applicable:`; a part that always applies is stated as not applicable; a part other than the four listing parts holds `None.` |
| `TECHNICAL_DESIGN_INPUTS` | Inputs is stated as not applicable while `realized_use_cases` names use cases; Inputs applies and `realized_use_cases` is missing; Inputs does not name a realized use case by its UUID; a realized use case has no read point and the design has no `read_at_commit` |
| `TECHNICAL_DESIGN_MADE_UNDER` | `made_under` is missing or not a list; it names no engine, or more than one; an entry holds neither exactly `engine_slug`, `engine_uuid` and `commit` nor exactly `module_slug`, `module_uuid` and `commit`, or one of them is not of its form; a module appears twice; in a draft, where a selected-modules lock is found above the design's folder, an entry's module is not in it, or is there under another slug or at another commit |
| `TECHNICAL_DESIGN_OWNED_FILES` | `owned_files` is not a list of paths; a listed path is outside the design's folder, is the record itself, is listed twice, or names no file in the folder; a file in the folder is not listed; a listed file is named by no part |
| `TECHNICAL_DESIGN_DEFERRALS` | Deferred Scope holds neither `None.` nor a `### DS-{n}: {name}` entry; an entry's heading is not of that form or repeats an identifier; an entry lacks Target, Reopens when or Gap meanwhile, holds one twice, or holds them out of order |
| `TECHNICAL_DESIGN_OPEN_QUESTIONS` | Open Questions holds neither `None.` nor a `### Q-{n}: {question}` entry; an entry's heading is not of that form or repeats an identifier; an entry lacks Affects, Proposal or Settles it, holds one twice, or holds them out of order; Affects holds `None` |

A check reports nothing about a part another check has found missing or empty, so each defect is reported once. The lock searched is the nearest `selected-modules.lock` in the directories above the design's folder, up to the repository's root.

### Running the Checks

`checks/` holds the tool, with its own tests: the conforming example produces no finding, the near miss exactly those in its `expected-findings.yaml`, and each check has positive and negative tests. From `standard-modules/result-kind/technical-design/checks/`:

```sh
uv run --frozen technical-design-check path/to/technical-design.md
```

It takes one or more records, each in its design's folder, prints one finding per line, `{file}: {check} {where}: {reason}`, and exits 0 when there is no finding, 1 when there are findings, and 2 when a file cannot be read as a design. A repository that selects this module and lists the provider `technical-design` under `extensions:` in its `.engine-lint.yaml` runs the same checks in `engine-lint` (the kernel's `artifact-types/registry.md` § Module Manifest, Check providers).

### What These Checks Leave to the Producer

Whether independent readers derive the same responsibility inventory, layers and call graph from the design; whether every acceptance criterion traces to positive and negative test cases, and every validation rule, gate and documented error to a negative one; whether the call graph keeps the layer rules; whether anything was invented, interfaces are explicit and no vendor is named in the domain; and whether each realized use case met intake. These are the producing engine's checks, run before a design is offered. A check that needs a fixed form of a part waits until that form is part of this definition (§ Deferred From This Definition).

## Versioning This Definition

This definition's version is carried only by the module's release tag, `technical-design-{MAJOR.MINOR.PATCH}`; no file in the module holds it.

| Change | Before 1.0.0 | From 1.0.0 |
| --- | --- | --- |
| One a conforming design could fail: a required part, field or check added; a part or field renamed or removed; a check tightened; an identifier's form changed | Minor | Major |
| One no conforming design could fail: an optional field added; a check loosened | Minor | Minor |
| Wording, examples or template guidance, with no part, field or check changed | Patch | Patch |

- Each release lists its changes and names every one a conforming design could fail.
- A design does not yet record the version of this definition it follows; the kernel's `backlog:stamp-result-kind-versions` holds that.

## Examples

- **Conforming:** `examples/conforming/library-catalogue-system/`, a design and the two files it owns. It passes every check.
- **Near miss:** `examples/near-miss/library-catalogue-system/`, the same design with six defects, one under each check. `examples/near-miss/expected-findings.yaml` lists the findings it must produce, and no others.

Both design a fictional library catalogue, realizing the use-case module's conforming example. The UUIDs and commits in them name nothing real, apart from that use case's UUID.

## Decisions Behind This Definition

Each ruling-sized choice is a Decision in this module's `decisions/`, listed in the repository's `decisions/registry.md`: that the technical design is a result kind with these parts, header, home, owned files, checks and confirming capability.

## Template

`templates/technical-design.template.md`, for a producer to fill in.
