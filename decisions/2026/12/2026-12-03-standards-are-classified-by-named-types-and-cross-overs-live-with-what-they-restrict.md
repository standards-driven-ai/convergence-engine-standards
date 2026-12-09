---
decision_uuid: 7770cf16-e606-4987-8061-c3ab944db44e
decision_slug: 2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict
title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [standards-packages, vocabulary, repository-structure]
principles:
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
---

# Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order

## Challenge Statement

Three problems arise once standards are selectable. First, a standard can span several categories, and a plain category field cannot say which kind of category a value is, so conflicts between selected standards cannot be found. Second, some rules concern two standards at once: the layered functions say managers appear only in use-case functions, but a group that selects the layers without the transaction and error managers would read about managers it does not have. Third, this repository will hold hundreds to thousands of modules; a reader browsing it, and a tool fetching only selected modules, both need a predictable place for each, and a layout that gives a standard two places, or one that needs a hand-made category list, breaks as soon as the list is out of date. Software engines are expected to be a small minority of engines, so a top level keyed to technology would leave most standards in one undivided `general/` and make `technology` a field most standards never use. And standards are not always confined to one line of work: in blind sorts of 120 real and invented standards, each sorter saw a second defensible line of work for one standard in five to nearly one in two, and both sorters named one for one in five to one in three.

## Decision

- **Classification by named types,** each with a closed list of values and no overlap within a type; the first types are `slot`, `domain` and each domain's sub-classification. The standard: `guideline:classification-and-placement` § Classification Types and § No Overlap Within a Type.
- **A rule between two standards lives with the one that requires the other,** or else with the standard whose units it restricts, in a conditional part that only adds a restriction, or else in an integration standard. The standard: `guideline:classification-and-placement` § Cross-Over Rules.
- The managers sentence becomes "the managers selected appear only in use-case functions". The transaction manager is a monitoring record, never a database transaction boundary.
- **A module sits in exactly one directory,** chosen by a fixed order from its manifest (`result-kind/`, then `{domain}/`, then `general/`); a directory that holds modules is split past 100 entries by a fixed order of labels. The standard: `guideline:classification-and-placement` § Directories.

## Rationale

Once standards are selectable, a group combines them, and two things must then hold: a conflict between selected standards must be findable by a program, and each standard must read whole for a group that selects only it. A standard can span several categories, and there can be several kinds of classification, so a plain category field cannot say which kind of category a value is. Named types, each with a predefined list of values in a registry, make a conflict detectable wherever a slot takes one standard, and keep descriptive labels from being mistaken for consequential ones. Kinds of classification within a type must not overlap, or a value would answer two questions and the conflict check would misfire. Adding a type only when it answers a real question from a closed list keeps the set from growing into labels nobody uses.

A rule that concerns two standards belongs with the standard whose units it restricts, because it is about how those units are written: the sentence that managers appear only in use-case functions is about how the layered functions are written, yet a group that selects the layers without the managers would read about managers it does not have. Homing such a rule in a separate part keyed to a slot keeps the restricted standard whole for that group, lets any publisher's managers trigger it, and never forces the main text to loosen. Rewording the sentence to the managers selected, and reading the transaction manager as a monitoring record rather than a database transaction boundary, keeps the layers from forbidding work they require.

With hundreds to thousands of modules, every module needs one predictable place that a reader can browse to and a tool can fetch alone, and the rule that sets it must not depend on a list someone has to maintain. A fixed order read from the manifest (result kind, then domain, then general) gives every module one answer, needs no hand-made category list, and does not depend on who uses or publishes the standard. Keying the top level to the line of work rather than to technology keeps `general/` from holding most standards once engines outside software arrive, and gives each domain a sub-classification of its own, so no module carries a field that means nothing for its line of work. A domain is a line of work, never a form: lists that mixed the two produced most of the disagreements in the blind sorts, and dropping the form values reduced the standards both sorters gave a second home from 13 to 8 of 40. With a closed list, two sorters who had never seen the standards put them in the same top directory 35 times in 40. No list tried gave every standard one home, so the no-overlap rule is read as a rule about the vocabulary, which is what it guards: a conflict check misfires when two values mean the same thing, not when a standard truly serves two lines of work. Making `domain` a set and placing the module by the line of work whose result it governs keeps one path per module while recording the truth in the manifest. The placing labels are directory groupings of modules, and the kind of record stays the grouping inside a module, so one selectable unit is never spread across directories.

Splitting by count keeps the tree shallow while it is small. The threshold of 100 entries is chosen for a reader, well below the 1,000 files a directory may hold before GitHub's contents API stops listing it (GitHub Docs, "REST API endpoints for repository contents" § Get repository content, https://docs.github.com/en/rest/repos/contents, read 2026-12-08). A lower threshold, near 50, might read more easily for people if each new directory still held ten or more modules, but splitting a directory of 50 into dozens of nearly empty ones would be a worse burden, so 100 holds for now. Splitting by sub-value, then slot, then the slug's letters never adds a registered value. Letters are taken one at a time, because a split by two letters at once can make 676 directories, which defeats the threshold. `general/` at the top means exactly "holds in every line of work", not a catch-all.

Placing a standard that carries two domains by a fixed order over the registered domain values would make the path need no judgement once the set is recorded, and no module would move because a reader weighed it differently; but the order would be arbitrary for the reader, sending a legal standard to software or the reverse by list position rather than by what it governs, and the judgement it saves arises only for the minority of standards that carry two domains. Taking the domain from the engines that use a standard needs no judgement at all, but sends a third of standards to `general/` and moves a module whenever a new engine adopts it, so the directory would depend on who uses it. Keeping domains as labels only and splitting `general/` by count would avoid every judgement, but leaves most standards in one undivided tree with no meaningful top level. A plain category field is simpler, but cannot detect conflicts. Placing a cross-over in whichever standard was written second needs no rule to learn, but makes the home depend on history, and a group selecting one standard may read rules for the other. Two levels of directories everywhere from the first day would give a stable shape, but they would put untested slot names into paths for directories that mostly hold one module, and several real standards fill more than one slot. Generated lists committed in every directory would help browsing but conflict between parallel pull requests, while a slug is found quickly without them, so views are generated on request instead.

**When to revisit:** when a real question with a closed list of answers calls for a new type; when the first group combines two standards for one job (a program to find the conflict); when the blind sort owed before a second domain directory is created (`backlog:third-blind-sort-of-domains`) shows the membership test or the placement of two-domain standards splitting sorters often; or when splitting near 50 entries reads better for people without scattering modules.

## Options Considered

### Named types, cross-overs with the restricted standard, and a directory order led by the line of work, split by count (chosen)

Classification by named types with predefined values (`slot`, `domain` and its sub-classification first); a cross-over rule lives where the first fitting rule puts it, keyed to a slot. The top directory follows the first line that fits in the manifest (result kind, domain, general); a standard spanning two domains sits under the one whose result it governs; a directory splits past 100 entries by sub-value, then slot, then the slug's letters one at a time.

**Advantages**

- Conflicts are detectable by a program wherever a slot takes one standard.
- A standard may carry several values, so one that spans categories is classified fully.
- Each standard stays whole for a group that selects only it; a cross-over loads only when the other slot is filled.
- A conditional part can only add a restriction, so selecting another standard never loosens the main text.
- One place per module, read from its manifest, with no list to maintain; a rule-based check can confirm a path agrees with the manifest.
- `general/` holds only what serves every line of work, and no domain's sub-classification is a dead field on another domain's standards.
- With a closed list, two independent sorters agreed on the top directory for 35 of 40 standards the list was not written for.
- A standard that truly serves two lines of work says so, so selection and search find it under both.
- The tree stays shallow while it is small, no untested slot name enters a path early, and a split never adds or changes a registered value.

**Disadvantages**

- Two registries to keep: the types in the kernel and the values in this repository.
- Each new type needs a real question and a closed list before it is added.
- One standard in five to one in three, counting those both sorters named, carries a second domain, and choosing which line of work its result belongs to is a judgement two readers may make differently.
- A quarter or more of new standards may need a new domain, each admitted by a Decision.
- The domain places a module as well as describing it.
- 100 entries is more than a person comfortably scans; a lower threshold would scatter modules across many small directories.

### A fixed order over the domain values for a standard that spans two

When `domain` holds several values, the directory is the first of them in an order written in the domain registry.

**Advantages**

- The path needs no judgement once the set is recorded, so two readers always agree on it.
- A module never moves because a reader weighed its line of work differently.

**Disadvantages**

- The order is arbitrary to a reader: a standard is placed by list position, not by what it governs.
- Every new domain must be slotted into the order, which itself becomes a ruling.
- The judgement it saves arises only for the minority of standards that carry two domains.

### The domain taken from the engines that use the standard

**Advantages**

- Needs no judgement at all.

**Disadvantages**

- Sends about a third of standards to `general/`.
- Moves a module whenever a new engine adopts it, so the directory depends on who uses the standard.

### Domains as labels only, `general/` split by count

**Advantages**

- No judgement and no new placing rule.

**Disadvantages**

- Most standards stay in one undivided `general/` tree with no meaningful top level.

### A plain category field

One free `category` field on each standard.

**Advantages**

- Simple.

**Disadvantages**

- Cannot say which kind of category a value is, so it cannot detect conflicts.
- A standard that spans categories cannot say in which sense it belongs to each.

### Types such as subject or discipline

Classification types that describe a standard's subject or the disciplines that use it.

**Advantages**

- Familiar ways to browse.

**Disadvantages**

- A subject type is a plain category renamed, and flags either everything or nothing.
- A discipline type lists a standard's consumers, which its author does not control.

### Cross-overs in whichever standard was written second

A rule between two standards lives in whichever was written later.

**Advantages**

- No rule to learn.

**Disadvantages**

- The home depends on history, not on what the rule restricts.
- A group selecting one standard may read rules for the other.

### Two directory levels everywhere from the first day

A fixed two-level tree (for example by stack and slot) from the start.

**Advantages**

- A stable shape that never changes as the repository grows.

**Disadvantages**

- Puts untested slot names in paths, for directories that mostly hold one module.
- Several real standards fill more than one slot, so the second level has no single answer for them.

### Kind of record at the top

Top directories by kind of record (principles, rules, guidelines, decisions, registries).

**Advantages**

- Mirrors an engine's own folders.

**Disadvantages**

- Splits one selectable unit across several directories, so a module cannot be fetched or moved as a folder.

## Consequences

- The kernel gains the list of classification types and the manifest's `classifications` (`domain` and the domain's sub-classification); this repository holds the values in `registries/domains.md`, `registries/ecosystems.md` and, once a slot is registered here, `registries/slots.md`.
- Modules move into the tree with `git mv`: `use-case` to `result-kind/use-case/`; the naming rules and the general principles stay in `general/`; the software design principles go to `technology/general/`.
- Tools find modules by walking for `module.yaml`, never by depth.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
