---
decision_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368
decision_slug: 2026-12-08-aws-is-registered-as-an-ecosystem
title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one"
record_schema_version: 1
scope: repository
decided_on: 2026-12-08
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
revises:
  - {record_kind: decision, record_uuid: aa04eeec-e36d-4d99-b103-884240f2f680, record_title: "Lines of work are admitted as domains one at a time; technology is the first, with stack as its sub-classification", part: "the technology domain's sub-classification is `stack`"}
  - {record_kind: decision, record_uuid: 7770cf16-e606-4987-8061-c3ab944db44e, record_title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order", part: "a cross-over rule's separate part loads only when the other slot is filled, its condition naming a slot"}
related_paths: [registries/ecosystems.md, registries/domains.md, guidelines/classification-and-placement.md, standard-modules/technology/aws]
---

# The technology domain's sub-classification is the ecosystem, and AWS is registered as one

## Challenge Statement

The `dynamodb-item-design` module states rules that hold only on Amazon Web Services: DynamoDB's 400 KB item limit, its conditional writes and `TransactWriteItems`, its key schema. The `technology` domain's sub-classification held only `python`, `typescript` and `react`, so the module could name no value, and by `guideline:classification-and-placement` § Directories it would sit in `technology/general/`, where a reader takes it to hold on any platform. Lint refuses a value that is not registered (`MODULE_CLASSIFICATION`).

The sub-classification was also named `stack`. Once standards can key conditional parts to the conditions their work is in (the kernel's `decision:2026-12-09-facets-make-standard-modules-composable`), "stack" says the wrong thing twice: a group's stack is the set of products it runs together, which is a bundle of modules and facets, not a label on one module; and the value is never in force, so it must not read like a condition. The kernel names the sub-classification of the `technology` domain the ecosystem and migrates manifests to `classifications.ecosystem`.

## Decision

- **The `technology` domain's sub-classification is the ecosystem:** the body of products and conventions a module's core governs. The registry of stacks becomes `registry:ecosystems` (`registries/ecosystems.md`), `registry:domains` names it, and manifests carry `classifications.ecosystem`. Only a module's core is judged; a conditional part never classifies it. A named stack is published as a bundle of modules and facets.
- **`aws` is a value of `registry:ecosystems`:** Amazon Web Services, its managed services, its accounts and organizations, IAM, and the configuration and policy languages those services use. Its membership test: does the standard state anything that holds only when the system runs on AWS?
- A module whose core carries `ecosystem: [aws]` and no other ecosystem sits in `standard-modules/technology/aws/`.
- **A cross-over part is keyed to a facet,** the one mechanism behind a conditional part in the kernel's `decision:2026-12-09-facets-make-standard-modules-composable`: where neither standard requires the other, the rule lives with the standard whose units it restricts, in a conditional part keyed to the facet under which the rule applies, never to a particular standard, and a module the part cites is named in its `cites_modules`. This replaces the part keyed to a slot in `decision:2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict`; the rule's home and its never loosening the main text are unchanged. The standard: `guideline:classification-and-placement` § Cross-Over Rules.

## Rationale

An ecosystem value exists to answer one question for a reader: does this standard's core hold where I work? Rules that depend on one cloud platform's limits and operations answer "only on that platform", and a directory under `technology/general/` would say the opposite. Registering the platform as one value, rather than a value per service, keeps the list short and matches how the rules are used: a group that runs on AWS selects DynamoDB, Lambda and EventBridge standards together, and a standard about one service still holds only on that platform.

Compared with every registered value, `aws` overlaps none on the same grounds. `python`, `typescript` and `react` are languages and a user-interface library; a standard tied to AWS holds whatever language its code is written in, and a standard tied to a language holds on any platform. A standard tied to both names both and sits in `technology/general/`.

The rename follows the kernel, whose manifests now carry `ecosystem`, and keeps one word for one thing: an ecosystem places a module, a facet is a condition in force, and a stack is what a group runs, published as a bundle.

**When to revisit:** when a standard holds for one AWS service and is wrong for a group that runs that service elsewhere (a DynamoDB-compatible store on another platform), which would call for a value per service; or when a second cloud platform is registered and a standard proves to hold on both.

A cross-over part keyed to a slot needed a mechanism of its own; the kernel's facets ruling made the facet the one condition a part is keyed to, so this repository's rule follows it and a slot no longer keys a part.

## Options Considered

### The ecosystem, with one value for the platform, `aws` (chosen)

**Advantages**

- One value answers the reader's question for every standard whose core is tied to the platform's services.
- Its membership test is plain: does the rule hold only when the system runs on AWS?
- The name does not collide with a bundle (a stack) or a facet (a condition in force).

**Disadvantages**

- A standard about one service carries the whole platform's name, so a group using that service alone through a compatible store elsewhere is not told the standard might hold for it.
- Existing Decisions keep the word `stack` in their rulings, so a reader meets the old word there; only their citations of the registry follow its new name, an edit made under the kernel's `decision:2026-12-05-foundation-work-may-edit-decisions-and-kept-evidence`.

### Keep `stack` as the sub-classification's name

**Advantages**

- No rename.

**Disadvantages**

- Keeps a name the kernel's facets ruling (`decision:2026-12-09-facets-make-standard-modules-composable`) renamed to `ecosystem`.
- Reads as the set of products a group runs, which is a bundle.

### A value per service (`dynamodb`, `lambda`, `eventbridge`)

**Advantages**

- A standard names exactly the service it depends on.

**Disadvantages**

- Many values for what groups select together; the condition "this work uses DynamoDB" is a facet, not a classification.

### No value; the module sits in `technology/general/`

**Advantages**

- No new value.

**Disadvantages**

- The directory would tell readers the rules hold on any platform, which they do not.

## Consequences

- `registries/ecosystems.md` replaces `registries/stacks.md` with the same identity and gains the `aws` row; `registry:domains`, `guideline:classification-and-placement`, the README and the manifests say ecosystem.
- `standard-modules/technology/aws/` holds `dynamodb-item-design` and `lambda-functions`.
- A later standard whose core is tied to AWS names `aws` and sits in the same directory.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
