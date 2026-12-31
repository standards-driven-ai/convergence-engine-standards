---
decision_uuid: 16c8c02c-be28-41e0-b6f3-a1d698cc7adf
decision_slug: 2026-12-09-a-cross-over-part-is-keyed-to-a-facet-instance
title: "A cross-over part is keyed to the facet instance under which its rule applies, never to a slot or a particular standard"
record_schema_version: 1
scope: repository
decided_on: 2026-12-09
concerns: [standards-packages]
principles:
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-31, stated_at: "2026-12-31T23:11:01Z"}
revises:
  - {record_kind: decision, record_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368, record_title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one", part: "a cross-over part is keyed to a facet"}
related_records:
  - {record_kind: decision, record_uuid: 7770cf16-e606-4987-8061-c3ab944db44e, record_title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order"}
related_paths: [guidelines/classification-and-placement.md]
---

# A cross-over part is keyed to the facet instance under which its rule applies, never to a slot or a particular standard

## Challenge Statement

A rule between two standards, where neither requires the other, lives with the standard whose units it restricts, in a part that only adds a restriction (`decision:2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict`). That ruling had the part load only when the other slot is filled, its condition naming a slot. The kernel has since made the conditional part one mechanism, keyed to a facet instance, with the modules a part cites named in its manifest entry's `cites_modules` (the kernel's `decision:2026-12-09-facets-make-standard-modules-composable`); a part keyed to a slot has no mechanism there. The ruling on what a cross-over part is keyed to sits inside a Decision about something else, so a reader looking for what backs `guideline:classification-and-placement` § Cross-Over Rules does not find it by its title, and it says "facet" where the kernel now distinguishes a facet type from a facet instance.

The ruling was first recorded in `decision:2026-12-08-aws-is-registered-as-an-ecosystem`, whose title and subject are the ecosystem, and that Decision is sealed. This Decision restates the ruling in a Decision of its own, with the precise term "facet instance", so that it is found under its own name, and revises that part of the AWS Decision, which already replaced the slot-keyed part of `decision:2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict`.

## Decision

- **A cross-over part is keyed to a facet instance,** the one mechanism behind a conditional part in the kernel's `decision:2026-12-09-facets-make-standard-modules-composable`: where neither standard requires the other, the rule lives with the standard whose units it restricts, in a conditional part keyed to the facet instance under which the rule applies, never to a slot or a particular standard, and a module the part cites is named in its entry's `cites_modules`. The rule's home and its never loosening the main text are unchanged from the 2026-12-03 Decision. The standard: `guideline:classification-and-placement` § Cross-Over Rules.

## Rationale

A cross-over part keyed to a slot needed a mechanism of its own; the kernel's facets ruling made the facet instance the one condition a part is keyed to, so this repository's rule follows it and a slot no longer keys a part. Keying a part to the condition its rule depends on, rather than to whatever standard happens to describe that condition, means the rule binds exactly where the condition occurs, whichever standards a group has selected.

**When to revisit:** when a cross-over rule is found that binds whenever another standard is selected, whatever facet instances are in force, so that no facet instance describes when it applies.

## Options Considered

### Keyed to the facet instance under which the rule applies (chosen)

The part sits at `conditional-parts/{facet_instance_slug}/…` in the restricted standard's module, and cites the other module through `cites_modules`.

**Advantages**

- Uses the kernel's one mechanism for conditional parts, so the lock checks the part's citations and applies it with no rule of this repository's own.
- The rule binds where its condition occurs, not where some standard happens to be selected.

**Disadvantages**

- A facet instance must be registered for every condition a cross-over rule depends on, before the rule can be written.

### Keyed to a slot, as first ruled

The part loads only when the other standard's slot is filled.

**Advantages**

- No facet instance to register.

**Disadvantages**

- The kernel offers no mechanism that keys a conditional part to a slot, so the part would need one of this repository's own.
- A slot filled says that a standard is selected, not that the condition the rule depends on occurs.

### Keyed to a particular standard

The part loads only when the other module is selected.

**Advantages**

- Names exactly the standard the rule concerns.

**Disadvantages**

- The kernel offers no such key either, and making one would let selecting one module bring in another's conditions, which the kernel's facets ruling exists to prevent.
- A second standard describing the same condition would need a second copy of the rule.

## Consequences

- `guideline:classification-and-placement` § Cross-Over Rules cites this Decision.
- `decision:2026-12-08-aws-is-registered-as-an-ecosystem` is left as ratified; this Decision revises its cross-over part, and is the one `guideline:classification-and-placement` § Cross-Over Rules follows.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
