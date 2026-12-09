---
guideline_uuid: 68f77940-6f5f-4e6d-ac84-94eafd734aca
guideline_slug: classification-and-placement
title: "Classification and Placement"
record_schema_version: 2
standing: active
principles:
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
governed_by:
  - {record_kind: decision, record_uuid: 7770cf16-e606-4987-8061-c3ab944db44e, record_title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order"}
  - {record_kind: decision, record_uuid: aa04eeec-e36d-4d99-b103-884240f2f680, record_title: "Lines of work are admitted as domains one at a time; technology is the first, with stack as its sub-classification"}
  - {record_kind: decision, record_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368, record_title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one"}
  - {record_kind: decision, record_uuid: 16c8c02c-be28-41e0-b6f3-a1d698cc7adf, record_title: "A cross-over part is keyed to the facet instance under which its rule applies, never to a slot or a particular standard"}
---

# Classification and Placement

How a standard is classified, how a domain or another classification value is admitted, where a rule between two standards lives, and which directory under `standard-modules/` a module sits in. Read it before classifying, placing or moving a module, or registering a value. The values themselves: `registry:domains`, `registry:ecosystems`.

## Classification Types

- Standards are classified by named types, each with a predefined list of values; a standard may carry several values. The list of types lives in the kernel; the values live in this repository's `registries/`.
- The first types are `slot` (which job the standard fills; two standards in a slot that takes one is a conflict a program can find), `domain` (the line of work whose practice the standard governs) and each domain's own sub-classification; the first domain's is `ecosystem` (§ Domains).
- The form of what is delivered (writing, pictures, video, a site, an app) is a type of its own, open to every domain, and places nothing.
- Another publisher's own values carry that publisher's prefix.
- A type is added only when it answers a real question from a closed list.

## No Overlap Within a Type

- Within one type, no two values may both be correct for the same thing on the same grounds.
- Each value's row carries a definition and a membership test, and a new value is compared with every existing one before it is registered.
- A standard is not limited to one value: `domain` is a set in the manifest, and a standard that truly belongs to two lines of work (a licence-compliance standard is software and legal, on different grounds) names both.

## Domains

- **The list of domains is closed, and it grows one domain at a time.** A domain is admitted only by a Decision at this repository's root, which gives its definition and membership test after comparing them with every existing domain: is there a standard rightly given both on the same grounds? The admitting Decision also names the domain's sub-classification and its registry.
- **Before a second domain directory is created,** one more blind sort is run with the membership test as now worded, with an arm that places two-domain standards by a fixed order, so the test and the placement rule are checked before they decide a second directory (`backlog:third-blind-sort-of-domains`).
- The values live in `registries/domains.md` and `registries/ecosystems.md`; each sub-value is a registered name, never a spelling chosen per module.

## Cross-Over Rules

A rule between two standards is placed by the first line that fits:

1. it lives in the one that requires the other;
2. if neither requires the other, it lives with the standard whose units it restricts, in a conditional part keyed to the facet instance under which the rule applies, never to a particular standard; a module the part cites is named in its `cites_modules` (`decision:2026-12-09-a-cross-over-part-is-keyed-to-a-facet-instance`);
3. if that standard's publisher will not carry it, an integration standard that requires both holds it.

A conditional part may only add a restriction, never loosen the main text.

## Directories

- The selectable unit is a module, and directories between the root and the module group modules. The kind of record (principle, rule, guideline, decision, registry) is the grouping inside a module.
- A module sits in exactly one directory, chosen by the first line that fits, read from its manifest's `defines_result_kind` and `classifications`:
  1. it defines a result kind: `result-kind/`;
  2. it names a domain: `{domain}/`, then `{sub-value}/` when it carries exactly one value of that domain's sub-classification, otherwise `{domain}/general/` (a module tied to several sub-values lists them all and sits in `general/`);
  3. it names no domain: `general/` at the top, which means exactly "holds for work in every line of work", never "fits nowhere".
- **A standard that spans two lines of work** names both in `domain`; its directory holds the line of work whose result it governs, and a rule-based check confirms the directory's domain is in the set. The path is the home of the primary label; the manifest does not repeat which one that is.
- Every other grouping is a label in the manifest and a list generated on request; no generated list is committed.
- A directory that holds modules is split when it passes 100 entries, by the next label in a fixed order: the domain's sub-classification, then slot, then the slug's letters, one letter at a time (the first letter, and a second only inside a letter that still passes the limit). A split never adds or changes a registered value.
