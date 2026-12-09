---
decision_uuid: 866d99c0-da50-486e-aac0-c887279b644b
decision_slug: 2026-12-09-a-use-case-names-its-product-and-may-sit-in-the-products-directory
title: "A use case names its product, and may sit in that product's directory"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-09
concerns: [repository-structure]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T13:22:19Z"}
related_records:
  - {record_kind: decision, record_uuid: 6b15c707-d344-4cea-9e57-0116a23937c3, record_title: "A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/record-kinds.yaml]
principles:
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
---

# A use case names its product, and may sit in that product's directory

## Challenge Statement

The definition's § Home says a workspace with several products keeps each product's use cases under that product's own directory, but the kind's declaration in `record-kinds.yaml` names only `use-cases/{slug}.md`. A use case at `products/{product_slug}/use-cases/{slug}.md`, the home Software Product gives a product's content, is therefore not a record to the kernel: lint does not check its header, and `engine-record ratify` refuses to mark it ("is not a record in this repository"). The first use cases written this way, five for one product in a member's workspace, cannot be confirmed until the declaration accepts their home.

The kernel expresses a directory named after a value as a home placeholder named after a field (`patterns/{pattern_type}/{slug}.md`). It accepts such a placeholder only for a required slug or vocabulary field, and lint's `HOME_FIELD` checks that the record's field equals the directory it sits in.

## Decision

1. The kind declares a second home, `products/{product_slug}/use-cases/{slug}.md`, beside `use-cases/{slug}.md`.
2. Every use case carries `product_slug`, a required slug field: the product whose behaviour it states. Where the use case sits under `products/`, the directory's name equals it (`HOME_FIELD`).
3. The definition's § Header and § Home, the template and both examples say so. The change is part of 0.1.0, which has no release tag yet, so no version changes (§ Versioning This Definition applies to releases).

## Rationale

The definition already allowed a per-product directory; only the declaration lagged, so the fix makes the declaration say what the definition says. The kernel's one way to name a directory after a value is a required field, so naming the product in every use case is the price of the second home. It is a small price: a use case always states one product's behaviour, and naming it in the header lets any reader, tool or index tell which product a use case belongs to without its path.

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

- The kernel accepts a directory placeholder only for a required header field, so the declaration fails its own check (`EXTENSION_DECLARATION`). It would need a kernel change first.

### Keep one home and move product use cases to `use-cases/`

**Advantages**

- No change to the module.

**Disadvantages**

- Use cases of several products in one workspace share one directory, against the definition's § Home and Software Product's per-product directories.

## Consequences

- Use cases at `products/{product_slug}/use-cases/` become records once a repository selects the module: lint checks their header, and `engine-record ratify` can mark them.
- Every use case, the two examples included, carries `product_slug`.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
