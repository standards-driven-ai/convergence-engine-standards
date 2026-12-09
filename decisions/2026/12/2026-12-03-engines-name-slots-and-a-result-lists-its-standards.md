---
decision_uuid: 8ec8e61b-94cd-49e7-8cb5-fd54c6d94a16
decision_slug: 2026-12-03-engines-name-slots-and-a-result-lists-its-standards
title: "Engines name slots and defaults; a project pins what it selects; a result lists its standards"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [standards-packages]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
principles:
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 3d3c3922-ff86-46f2-a1a5-0d41a2eba505, record_title: "Snapshot at the Boundary"}
---

# Engines name slots and defaults; a project pins what it selects; a result lists its standards

## Challenge Statement

If an engine pinned its selectable standards, everyone installing Software Implementation would receive Python, TypeScript, React and the content site's standards, whatever they build. A workspace may also hold several projects on different stacks, and conflicting standards must never be active in one project at once. A result passed between engines must be built on under the same standards it was made under.

## Decision

An engine names the jobs a standard can fill (its slots), whether each is required, and a default for each; it never bundles or pins a selectable standard itself. The group records which standards each project selected, at exact versions, so standards that conflict can be installed side by side as long as no one project uses both, and a project that selects nothing gets the defaults. A result lists the standards it was made under, and an engine that builds on that result applies the same ones. The standard: `guideline:modules` § Slots and Selection.

## Rationale

Selection belongs to the group, and to the work the group is doing, not to the engine. If an engine pinned its selectable standards, everyone installing Software Implementation would download Python, TypeScript, React and the content site's standards whatever they build, and an engine could serve only one stack. Slots with defaults let an engine work out of the box while leaving every choice to the group. Pinning per project rather than per engine or per workspace keeps downloads to what is used, and lets standards that conflict both be downloaded as long as they are never active in one project at once; the context tool loads standards only from a project's pins, which is how that separation holds in practice. Listing the standards on the result keeps the next engine from building under different ones, much as a technical design names the standards it was made under.

Having the engine pin its standards would give one place to look, but every user would download every stack's standards and conflicting stacks could not coexist in one workspace. The chosen option's cost is that each project carries its own pins; a better unit than the project may yet be found, and the Decision is open to one.

**When to revisit:** if a better unit than the project is found for pinning, or once per-module downloads are built.

## Options Considered

### Slots and defaults in the engine; the project pins (chosen)

The engine names its slots and a default for each; the group pins exact versions per project; a result lists the standards it was made under.

**Advantages**

- No download of unused standards.
- Conflicting stacks coexist in one workspace, because only one project's pins are ever active together and the context tool loads only those.
- An engine works with no selection, through its defaults.
- The engine that builds on a result applies the same standards it was made under.

**Disadvantages**

- Each project carries its own pins.
- The `technical-design` definition must gain its list of standards before any design is sealed.

### The engine pins its standards

Each engine bundles and pins the selectable standards it uses.

**Advantages**

- One place to look.

**Disadvantages**

- Every user downloads every stack's standards, whatever they build.
- An engine could not serve two stacks, and conflicting standards could not coexist in one workspace.

## Consequences

- The kernel's module Decision and the steward's installation steps read the project's pins.
- The `technical-design` definition gains a list of the standards a design was made under.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
