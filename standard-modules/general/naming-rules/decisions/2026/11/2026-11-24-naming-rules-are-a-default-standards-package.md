---
decision_uuid: 7444230f-65b7-41fb-8a70-2b24a51fc777
decision_slug: 2026-11-24-naming-rules-are-a-default-standards-package
title: "Naming rules are a default standards package"
record_schema_version: 1
scope: naming-rules
decided_on: 2026-11-24
concerns: [vocabulary, standards-packages]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 4b392d66-dfef-4246-8bf0-02d345db0021, record_title: "Official standards shared between engines live in one open-source repository"}
related_paths: [standard-modules/general/naming-rules/module.yaml, standard-modules/general/naming-rules/guidelines/naming.md, standard-modules/general/naming-rules/guidelines/choosing-a-name.md]
principles:
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
---

# Naming rules are a default standards package

## Challenge Statement

Every engine names things: records, fields, tools, terms. The naming rules first lived inside a single engine, where no other engine or group can select them or swap them for its own. A group that names things differently has no way to replace them, and an engine that needs them has no shared copy to select. The rules were also spread across places that are about to disappear or were never meant to last.

Until one package holds these rules, each engine copies them or names things its own way, and rulings held only where they started are lost.

## Decision

- **The naming rules are their own standards package,** the `naming-rules` module at `standard-modules/general/naming-rules/`, version 0.1.0, included by default when no other naming package is selected, and replaceable by a group's own selection. Each statement carries a permanent identifier. The standard: `guidelines/registry.md` in the module.
- **`guideline:naming`** carries the naming guideline as first written, less the forms the kernel's tooling already checks in every engine and terms only one engine uses, and adds the data-name rules (`guideline:naming` § Data Names), the command and program forms, agents named for the engine they run under, and where brand examples may appear.
- **`guideline:choosing-a-name`** carries the naming guidance as adopted (levels, framing, R1 to R15 with their lessons, the matrix, the nine phases, the screening outcomes, and the split between self-description and R15), and adds the revised process: the reader question set before candidates, the reader-test guards, the pre-screens, R3 judged by a person, runs that exclude a known preference, the speakable test under automation, the stall checklist, and a record of what made a hard pass fruitful (`guideline:choosing-a-name` § Framing to § What a Pass Records).
- **The module declares no `provides`.** It has no record kinds, templates, guardrails or check providers yet.

## Rationale

Naming rules are a standard like any other. A group that names things differently should be able to choose its own, and an engine that has none configured should still name things consistently. A package that is included by default meets both needs. It can be selected, pinned and replaced like any other standard, and the default means nobody has to configure anything to get consistent names. Keeping the rules in the kernel would make them always present, but also impossible to replace, which is exactly what a group with its own conventions needs. Keeping them in the one engine where they started gives no other engine a shared copy to select.

The package should hold every naming rule that has been decided, in one place an engine can select. Then no engine copies rules from another, and no ruling is lost where it started. Carrying only the naming guideline as first written would have been the smaller change. But the adopted process and the later rulings would then exist nowhere an engine can select, and the data-name and speakable rules depend on the levels and the matrix that the process defines.

The rules fall into two kinds that change for different reasons and are read at different times. The rules every name meets are read whenever a session writes a name. The process for choosing a name is read only when a `shared` or `foundational` name is introduced. Two guidelines in one module keep each reading small and keep both selected together: the process screens against the rules, and the rules rely on the process for any name others will read. One guideline holding both would load the whole process every time a session names a variable.

The cost of the package is drawing the line between the forms the kernel's tooling must check in every engine and the rules a group may swap. The record header, identity fields, date suffixes and citation forms stay with the kernel, because a group that swaps this package must still produce records the kernel can read. Everything a group may want to do differently, from the identifier suffixes to the matrix, is in the package, which is what makes it replaceable.

The suffix list leaves out `_id` because a suffix should say what kind of identifier a value is, and `_id` says only that it is one. The speakable test keeps a person because whether a name sounds natural is the one part a machine cannot judge. An agent's pre-screen is useful only for finding names worth that person's minute, and a stand-in counts only after it has been compared with a person. The stall checklist stops after one reroute because circling without a new leading name spends effort the ratifier's answer would save. Its cheapest step comes first, because it is the most likely cause: asking whether the requirement every candidate fails still stands.

**When to revisit:**

- if some naming rules prove to be forms the kernel's own tooling must check in every engine; those parts move to the kernel;
- when a second engine selects the package and finds a rule that only one engine needs;
- when the first real name of a starting column's type is chosen and its cells change;
- when the naming programs (the level and collision checks, the reader-question harness) are built, and their mechanism has to be separated from the package's values;
- when a group replaces the package and the kernel's forms prove insufficient for its records.

## Options Considered

### A default-included naming package with two guidelines: the rules, and choosing a name (chosen)

The naming rules form their own standards package, which an engine includes when no other naming package is selected. It holds every decided naming rule, split into the rules every name meets and the process for choosing a name.

**Advantages**

- Works without configuration: an engine that selects nothing still names things consistently.
- A group with its own conventions replaces the package by selecting another, with no fork of the kernel or an engine.
- Every decided naming rule has one home that every engine can select and pin.
- A session writing an ordinary name loads only the rules. The process loads only when a name others will read is introduced.
- Rules and process are selected and versioned together, so the matrix and the levels that the data-name and speakable rules rely on are always present.
- Permanent statement identifiers let another module cite a single rule without restating it.

**Disadvantages**

- The split between forms the kernel's tooling must check everywhere and rules a group may replace has to be drawn.
- Two files to keep consistent, where the process cites the rules by identifier.
- The process is long, and its counts and matrix cells are starting values that will change as real names are chosen.

### One guideline holding the rules and the process

**Advantages**

- Everything about naming in one file.

**Disadvantages**

- Every session that writes a name loads the whole process, most of which applies only to `shared` and `foundational` names.

### Only the naming guideline as first written in the package

**Advantages**

- The smallest change, already in use in one engine.

**Disadvantages**

- The adopted process, the matrix with its component column, and the later rulings on data names, the speakable test and stalls would exist nowhere an engine can select.
- The data-name level and the speakable test refer to levels and rules the guideline would not contain.

### Naming rules in the kernel

The kernel carries the naming rules for every engine.

**Advantages**

- Always present, in every engine, with nothing to select.

**Disadvantages**

- A group could not replace them, so a group that names things differently would have to fork the kernel or live with rules it does not follow.
- Every change to a naming rule would need a kernel release.

### Naming rules stay in the engine where they started

The rules stay in the one engine that first wrote them.

**Advantages**

- No move.

**Disadvantages**

- No other engine has a shared copy to select, and engines may not cite each other, so each would copy the rules and the copies would drift.
- No group can swap them for its own.

## Consequences

- No slot registry exists yet. When one defines a naming slot, this module fills it, and engines name it as the slot's default (`decision:2026-12-03-engines-name-slots-and-a-result-lists-its-standards`).
- The naming programs (level check, collision query, reader-question harness, replay set) are not built. Until they are, a session applies the guidelines by hand.
- A naming pass on how to say "one-way door" is work under this module, not a rule in it, and stays in the backlog as `backlog:naming-pass-for-one-way-door`.
- Whether "the steward agent" may be said where the steward acts as the group's agent in the legal sense is unsettled, and is tracked as `backlog:agent-naming-beside-the-steward`.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
