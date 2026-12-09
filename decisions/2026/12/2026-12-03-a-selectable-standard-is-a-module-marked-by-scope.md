---
decision_uuid: bb71f465-c833-4208-9be4-5afe76841309
decision_slug: 2026-12-03-a-selectable-standard-is-a-module-marked-by-scope
title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [standards-packages, repository-structure]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
---

# A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike

## Challenge Statement

Software Design wrote its layered-function standard as a Decision framed for the whole engine, although its own text called it selectable. Nothing told a reader which records hold whichever standards a group selects and which belong to one selectable standard. With many publishers sharing selectable standards, mixing the two would make every engine carry, and every user download, standards they never use.

Software Design and Software Implementation both use the layered-function standard. Each held its own copy, and the copies already contradicted each other on what an effect atomic is. An engine also has procedure of its own around a shared standard, and that procedure must survive updates to the shared text without rework every time.

## Decision

A selectable standard is a module in its own folder in this repository, and each subject has one shared standard. A record's `scope` says where it belongs: the module it is part of, or `repository` for what holds whichever standards are selected. A statement stays with the engine only if it would still hold after the group filled the slot with a different standard. A statement two engines must read alike belongs in the shared standard; what one engine alone does is that engine's own module, which requires the shared one and adds only its procedure, never changing a shared statement. Each shared statement carries a permanent word identifier, so an engine's part cites it without restating it. The standard: `guideline:modules` § Where a Standard Lives, § What a Module Holds and § Statement Identifiers.

## Rationale

A reader, a tool and a download all need to tell a standard that any group may swap from a rule that holds for the whole engine, and the distinction has to be settled before the two become entwined across many engines and publishers. With tens of thousands of shared standards there would otherwise be extensive noise, and every user would download standards they never use. Separate folders and one marker, `scope`, make the distinction visible to all three, so a group fetches and loads only the modules it selects, performantly at scale. Writing the standard as a living, versioned module, with Decisions only for why it is shaped so, removes the cause of the confusion: Software Design's standards read as engine-wide rulings because they were written as Decisions. When a module holds parts of different kinds that rely on each other, splitting them gains nothing and leaves parts that may not behave as expected alone, so one standard per subject is one module whose parts are written, selected, pinned and released together; classifying each part by its record kind keeps that meaning usable, and a part becomes its own module only when it is useful and behaves as expected alone. Because identifiers are unique per module rather than per part, moving a statement between parts never breaks a citation.

When two engines use one standard, every statement both must read alike has to have exactly one text, and each engine's own procedure has to survive changes to that text without rework every time. The test for what is shared is whether the other engine could ignore a statement entirely and the two results still agree; where it could not, the statement is shared. Under that test, nearly everything the two engines held about layered functions is shared, because both Design and Implementation use the layers, which also settles where each language's mapping of layers to places lives. One shared text removes the drift that had already produced two contradicting definitions of an effect atomic. An engine's part that holds only its own procedure, cites shared statements by permanent word identifiers and carries no version of the shared standard is disturbed only when a statement it cites changes, and then a re-check usually suffices. Words rather than numbers as identifiers keep a citation readable without a glossary. Holding an engine's part in that engine's repository would break the rule that engines do not cite each other, since the part only holds under the standard it requires, so every selectable module lives here.

A tag on engine Decisions would avoid moving anything, but the standards would still read as engine-wide rulings and nothing would separate them for download. Using the engine's name as the scope value would say who wrote a record, but the kernel and this repository are not engines, and the engine's name already has a home in `engine.yaml`; keeping `scope` to one meaning is also why the reach of general guidance is written "Applies to". One living file with a section per engine would keep everything in one place, but two owners with two rhythms would share one file, and a tightening by one engine would change the other's result. Each engine keeping its own copy needs no coordination, and is exactly what produced the contradiction. Version ranges between the parts would protect nothing while the shared standard is below 1.0.0, so they wait. The chosen option's cost is reorganizing existing drafts, paid once while they are still drafts.

**When to revisit:** if the kernel's lint cannot check `scope` and homes inside modules once its kinds-as-data work merges, or if a module needs to belong to two scopes; when the shared standard reaches 1.0.0 (version ranges), or when an outside publisher writes a part the shared author cannot see.

## Options Considered

### Modules in this repository marked by scope, with a shared text and engine modules that require it (chosen)

Each selectable standard is a module in its own folder in this repository, written as a living module, with `scope` naming the module or `repository`. One shared standard holds every statement the engines must read alike; each engine's own procedure is a module that requires it and cites its statements by permanent word identifiers.

**Advantages**

- Downloads and context load only what is selected, which keeps noise and download size down as shared standards reach the tens of thousands.
- A standard no longer reads as an engine-wide ruling, because it is a living module and its Decisions say only why.
- The test for engine-wide (would it still hold with a different standard in the slot?) gives every statement one answer.
- One text for what both engines must read alike, so the copies cannot contradict each other again.
- An engine's part is disturbed only when a statement it cites changes, and the change lists the identifiers it alters.
- A standard whose parts rely on each other stays together as several classified parts.
- Works at version 0.1.0, with no version scheme needed for ranges.

**Disadvantages**

- Existing drafts must be reorganized, and Implementation's procedure is rewritten, not moved, because its steps mix shared statements with its own.
- Until the kernel checks `scope` and homes inside modules, review has to check them.
- The kernel's `module` term has to be reworded to match.

### Selectable standards as engine Decisions with a tag

Standards stay as engine Decisions, with a field marking the selectable ones.

**Advantages**

- No moves.

**Disadvantages**

- Standards still read as engine-wide rulings, which is the confusion to remove.
- Nothing separates them for download, so every user still fetches every standard.

### The engine's name as the scope value

`scope` names the engine that wrote the record rather than `repository`.

**Advantages**

- Says who wrote it.

**Disadvantages**

- The kernel and this repository are not engines, so the value has nothing to name there.
- The engine's name already has a home in `engine.yaml`, so this would be a second copy.

### One living file with a section per engine

The shared standard and each engine's procedure in one file, a section per engine.

**Advantages**

- Everything in one place.

**Disadvantages**

- Two owners with two rhythms share one file.
- A tightening in one engine's section changes the other engine's result.

### An engine's part in that engine's repository

The shared text in this repository; each engine's extension in its own repository, with a version range on the shared standard.

**Advantages**

- Each engine keeps its procedure beside its other records.

**Disadvantages**

- The part only holds under the shared standard, and engines may not cite each other, so its home must be where any engine can reach it.
- Version ranges protect nothing below 1.0.0 and can exclude each other.

### Each engine keeps its own copy

Each engine holds the whole standard.

**Advantages**

- No coordination.

**Disadvantages**

- The copies already contradict each other on what an effect atomic is.

## Consequences

- Until the kernel checks `scope` and homes inside modules, review checks them.
- The kernel's `module` term is reworded to match.
- The same rule applies to the other standards held twice.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
