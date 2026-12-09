---
decision_uuid: 41ea393c-52c3-4ba0-8d93-40a3d38a3b58
decision_slug: 2026-12-08-principles-are-defined-once-and-named-by-what-rests-on-them
title: "Principles are defined once, in principles modules, and named by every standard and Decision that rests on them"
record_schema_version: 1
scope: repository
decided_on: 2026-12-08
concerns: [standards-packages, decision-records, repository-structure]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
related_paths: [standard-modules/general/principles, standard-modules/technology/general/design-principles]
---

# Principles are defined once, in principles modules, and named by every standard and Decision that rests on them

## Challenge Statement

Principles are meant to anchor rulings, and many standards rest on the same few. Written into each standard, they repeat, and the cost of repetition is drift more than size. In the software engines' texts, 21 principle-level statements appear in 104 copies across their files and the guidance they were harvested from; of 255 pairs of copies of one principle, 2 are word for word the same, and three copies already contradict their source: on the 14-day wait for new dependency releases and security patches, on whether mutation testing runs before every commit, and on whether macro-services are absolute. Removing duplicates when standards are applied cannot repair this, since it matches only identical text. Nothing yet said where a principle lives, how a standard or a Decision says which principles it rests on, or what to do when two selected principles pull against each other.

## Decision

- **Each principle is one record, written once, in a principles module from the start,** never inside the standard that first needed it. Every part of a standard and every Decision names the principles it rests on by reference instead of restating them. A new principle is admitted only after it is checked against each existing one for being the same value in other words. A conflict between two principles is declared once, as a `tension` record naming both, and a record that sets a principle aside names it in `outweighs`. The standard: `guideline:principles`.
- **What is built now:** lint lists each pair named in `outweighs` that has no tension record. The alignment check (for one lock and its posture states, every tension whose two principles are both named by locked modules has exactly one side leading) is built when a project's posture has its home: one state per posture on the selection the project names, with the posture vocabulary in a kernel registry.
- **The three contradicting copies are reconciled in their records:** `principle:prefer-releases-proven-by-time` (a confirmed security patch may skip the wait), `principle:checks-report-the-full-picture` (mutation testing at the end of a block of work or before a release, not per commit), and `principle:macro-services-by-default` (strongly recommended, a project may elect against it, not every stack).
- **The first uses of principles:** what rests on a principle (the re-check list when it changes or is retired), what names none, and Decisions resting on a retired principle.

## Rationale

The aim is that each principle says one thing in one place, so that a change to it reaches everything resting on it and no copy can quietly contradict it. Repetition costs little in bytes (carrying statements instead of references would add about 3% to one engine's text), but every copy is a place to drift, and the drift has already happened three times. References need a home that never moves, which is why principles live in principles modules from the start, and why a standard's own module never holds one: a principle first written inside a standard would have to move as soon as a second standard named it, and the same UUID would sit in two cached modules. Requiring the principles module directly from a standard keeps every reference inside the lock, so a session always receives the principle it is told to rest on.

Naming principles on Decisions turns them into anchors rather than decoration: a Decision with no principle is either unneeded or reveals a principle nobody has written. The kernel's reference object names a record by kind, UUID and title, as every other reference does; choosing a slug instead for principles alone would make two reference forms, so the slug question is left for every kind at once.

Tensions are recorded as one record per pair because a declaration on one principle alone failed in both directions when tried: it missed real conflicts and raised false ones. None of the 13 tensions found in the real texts was declared on a principle; each was settled by an exception, a later Decision or a clause, so naming the outweighed principle on those records is where declarations will come from, and listing the pairs that have no tension record makes the gaps visible at once. The alignment check needs posture states to decide which side leads, and nothing records them yet, so it waits for that home rather than warning on every pair.

**When to revisit:** when the first real tension is declared with a posture, which calls for the posture home and the alignment check; when the cost of writing principle references shows in reviews; when a principle cannot be placed in one principles module.

## Options Considered

### Principle records in principles modules, named by references, with tension records (chosen)

A principle is a `principle` record holding a title, one statement of what is valued and its reason, and nothing procedural. It lives in a principles module from its first day: the general one when it holds in every line of work, otherwise its domain's. Standards and Decisions name the principles they rest on with the kernel's reference object, so the context tool hands each principle over once and a change to it reaches everything resting on it. Tensions are one record per pair of principles, kept in the narrowest principles module that holds both, stating which principle leads under each state of the posture it turns on.

**Advantages**

- One text per principle, so copies cannot drift; a change reaches every standard and Decision that names it.
- A Decision's grounds become checkable: what rests on a principle, what names none, and what rests on a retired one are each one query.
- References stay inside the lock, because a standard requires the principles module it cites.
- Tensions become findable from the records that already settle them.

**Disadvantages**

- Every standard and Decision must name its principles, a cost paid on each.
- A principles module must be selected wherever its principles are named.
- The alignment check waits until posture has a home.

### Principles written into each standard

**Advantages**

- Each standard reads whole without following references.

**Disadvantages**

- 104 copies of 21 principles in the software texts, three already contradicting their source.
- A change to a principle must be found and made in every copy.

### Removing duplicates when standards are applied

**Advantages**

- Authors write as they like; the tool hands each statement over once.

**Disadvantages**

- It matches only identical text: 2 of 255 pairs of real copies were identical, so it removes almost nothing and repairs no drift. It stays a fallback only for copies a program made.

### A principle starts in its standard's module and moves when shared

**Advantages**

- A principle sits beside the first standard that needs it.

**Disadvantages**

- A move puts one UUID in two cached modules and changes where references resolve.

### A tension declared on each principle

**Advantages**

- No extra record kind.

**Disadvantages**

- A declaration on one side only failed in both directions when tested; the pair is the unit.

## Consequences

- `standard-modules/general/principles/` and `standard-modules/technology/general/design-principles/` hold the harvested principles, one record each; the naming rules' guidelines name the principles they rest on.
- The kernel gains the `principle` and `tension` kinds, `principles` and `outweighs` on a Decision, `principles` on a guideline, the lint rule that requires `principles` on Decisions where configured, and the listing of outweighed pairs with no tension record.
- Existing Decisions here gain their `principles` as they are next edited; once this repository's lint requires the field, every Decision must name one.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
