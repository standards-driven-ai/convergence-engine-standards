---
decision_uuid: aa04eeec-e36d-4d99-b103-884240f2f680
decision_slug: 2026-12-08-lines-of-work-are-admitted-as-domains-one-at-a-time
title: "Lines of work are admitted as domains one at a time; technology is the first, with stack as its sub-classification"
record_schema_version: 1
scope: repository
decided_on: 2026-12-08
concerns: [vocabulary, repository-structure, standards-packages]
principles:
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 7770cf16-e606-4987-8061-c3ab944db44e, record_title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order"}
related_paths: [registries/domains.md, registries/ecosystems.md]
---

# Lines of work are admitted as domains one at a time; technology is the first, with stack as its sub-classification

## Challenge Statement

A module's top directory is now set by its domain, the line of work whose practice it governs (`decision:2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict`). That rule needs a closed list of domains, a way to add to it, and a name for the first domain and its sub-classification. Every module this repository holds today is a result kind, holds in every line of work, or is about software; the standards of other lines of work have not been written. Until now the classification type holding values such as `python` was called `technology`, the same word the first domain would take. In blind sorts of standards no list had been written for, a quarter to two fifths needed a domain the list lacked, and both sorters usually chose the same name for it; the membership test as now worded has not yet been sorted.

## Decision

- **The list of domains is closed, and it grows one domain at a time,** each admitted by a root Decision after its definition and membership test are compared with every existing domain; one more blind sort runs before a second domain directory is created. The standard: `guideline:classification-and-placement` § Domains.
- **One domain at launch: `technology`**, the practice of designing, building, testing and operating software, with the hardware, networks and data work it runs on. Its sub-classification is **`stack`**: the language, framework or platform a standard is tied to (`python`, `typescript`, `react`). The classification type earlier called `technology` is renamed `stack`, so one word never names two types. The values: `registry:domains`, `registry:ecosystems`.

## Rationale

The domain decides where a module lives, so its list must be closed: an open list lets two spellings of one line of work become two directories, which is exactly the overlap the vocabulary rule forbids. A list that grows one Decision at a time keeps each addition reviewed against everything already there, and the sorts suggest additions will be common but predictable, since independent sorters usually named a missing domain alike. Admitting only `technology` now costs nothing: every real module today is a result kind, general, or about software, so the launch needs no judgement between domains at all, and the untested membership test is not yet asked to separate two of them. Running the owed sort before the second directory is created puts the test to work before it can misplace anything.

Naming the domain `technology` and its sub-classification `stack` reads the way the layout is browsed, `technology/general/` beside `technology/python/`, and `technology` covers hardware, networks and data work as well as software. Calling the domain `software` and keeping `technology` for its sub-classification would avoid a rename, but would narrow the domain to code and leave the word `technology` naming a type inside a domain called something else. The rename is cheap now, while no released manifest carries the old type.

**When to revisit:** when the blind sort owed before a second domain shows the membership test splitting sorters often; when a standard needs a domain the list lacks; when `technology` proves too broad and a second domain would take part of it.

## Options Considered

### A closed list grown by root Decisions; `technology` first, with `stack` (chosen)

**Advantages**

- Every domain is reviewed against every other before it can place a module, so no two directories mean one line of work.
- The launch needs no judgement between domains, because only one is registered and every real module fits it, `general/` or `result-kind/`.
- The paths read as the layout is browsed, and `technology` covers hardware, networks and data work as well as software.
- One word names one type: the old `technology` type becomes `stack`.

**Disadvantages**

- Each new line of work waits for a Decision before its standards get their own directory; until then they sit in `general/` only if they hold in every line of work, so a first standard of a new line of work brings its Decision with it.
- The rename touches every manifest and registry that used the old type.
- The membership test as now worded is untested until the owed sort runs.

### `software` as the first domain, keeping `technology` as its sub-classification

**Advantages**

- No rename of an existing type.

**Disadvantages**

- Narrows the domain to code, leaving hardware, networks and data work without a home.
- `technology` would name a type inside a domain called something else, which reads backwards.

### An open list: a module names any domain, and a directory appears with its first module

**Advantages**

- No Decision is needed before a new line of work's standards are placed.

**Disadvantages**

- Two spellings of one line of work become two directories, breaking the no-overlap rule for the vocabulary.
- Nothing compares a new domain with the existing ones before it places a module.

### Several domains registered at launch

**Advantages**

- Standards of other lines of work would have their directories ready.

**Disadvantages**

- No real module needs them yet, so their definitions and membership tests would be untested guesses.
- Lists written before the standards they classify were where the sorts disagreed most.

## Consequences

- `registries/domains.md` holds `technology`; `registries/ecosystems.md` holds `python`, `typescript` and `react`.
- The kernel's manifest names the domain set and the sub-classification under `classifications`, and its slot cardinality "one per technology" becomes `one-per-sub-value`.
- The software design principles module sits in `standard-modules/technology/general/`; the language modules, once moved here, sit in `standard-modules/technology/{stack}/`.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
