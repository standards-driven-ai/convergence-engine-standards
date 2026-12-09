---
decision_uuid: 866d99c0-da50-486e-aac0-c887279b644b
decision_slug: 2026-12-09-a-use-case-names-its-product-and-is-superseded-never-versioned
title: "A use case names its product and may sit in its directory; a confirmed one is superseded, never versioned"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-09
concerns: [repository-structure, change-control]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T15:30:15Z"}
related_records:
  - {record_kind: decision, record_uuid: 6b15c707-d344-4cea-9e57-0116a23937c3, record_title: "A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail"}
  - {record_kind: decision, record_uuid: 9a429bcd-ff4e-4548-aafe-3fc51735f58d, record_title: "Git holds version history; semver is for interfaces and packages, and every v0.x.x is a pre-release"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/record-kinds.yaml]
principles:
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
---

# A use case names its product and may sit in its directory; a confirmed one is superseded, never versioned

## Challenge Statement

The definition's § Home says a workspace with several products keeps each product's use cases under that product's own directory, but the kind's declaration in `record-kinds.yaml` names only `use-cases/{slug}.md`. A use case at `products/{product_slug}/use-cases/{slug}.md`, the per-product home a workspace gives a product's content, is therefore not a record to the kernel: lint does not check its header, and `engine-record ratify` refuses to mark it ("is not a record in this repository"). The first use cases written this way, five for one product in a member's workspace, cannot be confirmed until the declaration accepts their home.

The kernel expresses a directory named after a value as a home placeholder named after a field (`patterns/{pattern_type}/{slug}.md`). It accepts such a placeholder only for a required slug or vocabulary field (the kernel's `guideline:record-kind-standard` § What Every Kind Meets), and lint's `HOME_FIELD` checks that the record's field equals the directory it sits in.

A confirmed use case changes only by a new use case that supersedes it (`decision:2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned`). The definition added that the new use case's slug is the first one's with `-v{n}` added, and wrote its own version into `definition.md` (§ Versions of a Use Case and its first line, before this change). The kernel rules that git holds history: no version number is written into a file and no copies of old versions are kept (`decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages`). A `-v{n}` slug writes a version number into a name, and a new file per change keeps a copy of every earlier state.

## Decision

1. The kind declares a second home, `products/{product_slug}/use-cases/{slug}.md`, beside `use-cases/{slug}.md`.
2. Every use case carries `product_slug`, a required slug field: the product whose behaviour it states. Where the use case sits under `products/`, the directory's name equals it (`HOME_FIELD`).
3. The definition's § Header and § Home, the template and both examples say so. The change is part of 0.1.0, which has no release tag yet, so no version changes (§ Versioning This Definition applies to releases).
4. **A use case is never versioned.** It is stored once; git and the kernel's version tool hold its versions. A draft is revised in place; a confirmed one stays sealed, and a change to it is a new use case with its own slug, named for its subject, naming the one it replaces in `supersedes`. The `-v{n}` slug rule is removed, with its part of `USE_CASE_VERSIONS`, which keeps only that a superseded use case resolves and that no criterion number is reused for a different criterion. This applies the versions-of-a-use-case ruling of `decision:2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned`, unchanged, and the kernel's git-holds-history ruling to the definition's slug rule.
5. `definition.md` no longer states its own version; the release tag alone carries it, and no file in the module holds it.

## Rationale

The definition already allowed a per-product directory; only the declaration lagged, so the fix makes the declaration say what the definition says. The kernel's one way to name a directory after a value is a required field, so naming the product in every use case is the price of the second home. It is a small price: a use case always states one product's behaviour, and naming it in the header lets any reader, tool or index tell which product a use case belongs to without its path.

The kernel already decides how records are versioned, so the use case follows it rather than keeping a scheme of its own: no version number is written into a name or a file, a version is worked out from git when one is needed, and a citation names the commit it was read at (the kernel's `guideline:versioning` § Citations). A confirmed use case stays sealed, as the kernel keeps every sealed record (`decision:2026-11-26-later-records-relate-to-earlier-ones`), so what was built still traces to what was confirmed; its replacement states a changed subject, which a precise slug names better than a number.

**When to revisit:** if the kernel comes to accept a home placeholder for an optional field, `product_slug` could become optional for use cases at `use-cases/{slug}.md`.

## Options Considered

### A required `product_slug` and a second home (chosen)

**Advantages**

- The declaration matches the definition's § Home, and the kernel's lint, record tool and context index treat a per-product use case as a record.
- Every use case names its product in its header, whichever home it sits in.

**Disadvantages**

- A use case in a single-product workspace must name its product too, although its path does not need it.
- A use case written before this change lacks the field; the only ones known are the two examples, which this change updates.

### Only the per-product home, with the product taken from the path

**Advantages**

- No new field.

**Disadvantages**

- The kernel accepts a directory placeholder only for a required header field (`guideline:record-kind-standard` § What Every Kind Meets), so the declaration fails its own check (`EXTENSION_DECLARATION`). It would need a kernel change first.

### Keep one home and move product use cases to `use-cases/`

**Advantages**

- No change to the module.

**Disadvantages**

- Use cases of several products in one workspace share one directory, against the definition's § Home and the per-product directories a workspace keeps.

### For a confirmed use case's change: a superseding use case named for its subject (chosen)

**Advantages**

- No version number is written into a name or file, as the kernel rules; the kind stays sealed, so a confirmed use case still traces to what was built.

**Disadvantages**

- Each replacement needs a slug of its own, chosen for its subject.

### Keep the `-v{n}` slug

**Advantages**

- A chain's members are told apart at a glance.

**Disadvantages**

- It writes a version number into a name, which `decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages` rules out.

### Revise a confirmed use case in place

**Advantages**

- One file per use case for its whole life.

**Disadvantages**

- The kernel never edits a sealed record once in force (`decision:2026-11-26-later-records-relate-to-earlier-ones`); the kind would have to become living, with a stored status (`decision:2026-11-26-status-fields-are-named-per-vocabulary`), and the kernel's rules for marks (`decision:2026-11-26-ratification-is-a-mark-backed-by-a-grant`) would need to change first.

## Consequences

- Use cases at `products/{product_slug}/use-cases/` become records once a repository selects the module: lint checks their header, and `engine-record ratify` can mark them.
- Every use case, the two examples included, carries `product_slug`.
- A use case's slug no longer carries `-v{n}`; one written under the old rule keeps its slug, which is only a name.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
