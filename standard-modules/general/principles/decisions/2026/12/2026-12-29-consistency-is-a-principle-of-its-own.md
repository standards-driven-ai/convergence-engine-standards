---
decision_uuid: b2271cb0-7b29-4a89-a4dc-dcdba9384d8c
decision_slug: 2026-12-29-consistency-is-a-principle-of-its-own
title: "A term, field or rule means and applies the same everywhere, recorded as a principle of its own"
record_schema_version: 1
scope: principles
decided_on: 2026-12-29
concerns: [vocabulary, standards-packages]
principles:
  - {record_kind: principle, record_uuid: af2dc17e-1b44-450f-8b0b-458b95b15511, record_title: "One Meaning, Applied the Same Everywhere"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2027-01-01, stated_at: "2027-01-01T01:31:53Z"}
related_paths: [standard-modules/general/principles/principles/one-meaning-applied-the-same-everywhere.md]
---

# A term, field or rule means and applies the same everywhere, recorded as a principle of its own

## Challenge Statement

Consistency of a particular kind keeps being needed, and none of the twelve principles in this module covers it. Two cases show what is meant:

- **A term with more than one meaning.** `scope` should mean the same thing in every record and file that uses it, which `decision:2026-12-03-a-selectable-standard-is-a-module-marked-by-scope` § Rationale already relies on ("keeping `scope` to one meaning"); a term whose meaning shifts with where it appears must be relearned at each use.
- **A rule whose application depended on unrelated context.** The kernel's `guideline:versioning` § A Record's Number, rule 3, in kernel pull request #17 at 2c2cc36b03905dbf8c0c1431112bfdf1cacec6c2, gave a backlog item a version only when the Change that edited it also covered other records ("A backlog item a Change alters beside other records takes a version as any record does"). Whether an edit to a backlog item raised its version depended on what else happened to be in the same Change, not on the edit itself. Commit 5ad7bc4756b584ed1ce3277101323d5a1d535993 on that pull request replaced the rule: a backlog item takes no version.

Without a principle to name, each such case is argued afresh, and standards and Decisions that rest on this value cannot say so (`guideline:principles` § Naming the Principles Something Rests On).

## Decision

- **A new principle, `principle:one-meaning-applied-the-same-everywhere`,** in this module; its record holds the statement and reason.
- **It is not folded into `principle:single-home-per-fact` or left to `principle:follow-the-precedent-or-explain-the-deviation`**; the options below say why.
- **No tension is declared.** No existing principle, in this module or in `design-principles`, was found whose observance could require breaking this one.

## Rationale

The value is the predictability `principle:one-meaning-applied-the-same-everywhere` § Reason describes. `principle:follow-the-precedent-or-explain-the-deviation` also serves predictability, but differs in reach and in what it asks of an exception, as its bullet below says; the other principles hold different values. So it gets its own record rather than a stretched reading of one of them.

The first closed question of `guideline:principles` § Adding a Principle, asked against each existing principle (is this the same value in other words?):

- `principle:single-home-per-fact`: no. It values one home for each fact so copies cannot drift. A term defined once can still be used with different meanings in different places, and a rule stated once can still apply by unrelated context; neither is a second copy.
- `principle:names-self-describe`: no. It values names a reader understands without help. A self-describing name can still be used inconsistently, and the context-dependence case involves no name at all.
- `principle:vocabularies-are-closed-registered-sets`: no. It values closed, registered value sets, each value with one meaning in its registry; beyond a registered value, it says nothing about a term keeping its meaning across uses or a rule's reach.
- `principle:share-what-changes-together`: no. It values grouping what one intent changes together. It is compatible: where intents differ, this principle asks for different names, not one name stretched over both.
- `principle:follow-the-precedent-or-explain-the-deviation`: no, though nearest in spirit. It governs how work follows earlier work and records a deviation. This principle governs what a term or rule is, wherever it is used, and requires an exception to be a named rule of its own, not only an explained deviation.
- `principle:check-before-inventing`, `principle:work-conforms-to-standards`, `principle:correct-design-over-shortcuts`, `principle:build-for-confirmed-needs`, `principle:defer-with-a-recorded-trigger`, `principle:fail-loud-never-silent-loss`, `principle:snapshot-at-the-boundary`: no; each values something else (reuse before invention, conformance, design quality, scope, deferral, loss, capture at a boundary).

The same question asked of each principle in the `design-principles` module, which requires this one:

- `principle:one-order-of-validation`, `principle:validate-once-at-the-boundary` and `principle:typed-errors-translated-at-the-edge`: no, though near. They fix one order and one place for validating input, so the same input meets the same verdict, and one vocabulary of failures, translated once; they are instances of this value for validation and for failures, not the value itself, which covers any term, field or rule.
- `principle:reject-dont-coerce`, `principle:fail-closed` and `principle:the-system-resolves-what-it-knows`: no; they value refusing to guess at input, denying when a check cannot decide, and taking known values from the system's own records, not a meaning kept across uses.
- `principle:responsibility-is-the-unit-of-separation`, `principle:single-responsibility-first`, `principle:macro-services-by-default`, `principle:vendor-independence`, `principle:prefer-releases-proven-by-time` and `principle:checks-report-the-full-picture`: no; each values something else (how code is divided, how systems are sized, independence from vendors, when releases are adopted, what checks report).

The second closed question (can following this ever require breaking that?) was asked of every principle in both modules and found no case: naming an exception as its own rule fits `principle:follow-the-precedent-or-explain-the-deviation`, and giving two meanings two names fits `principle:names-self-describe` and `principle:share-what-changes-together`. Where a `design-principles` principle allows an exception, it names it with its reason, as this principle asks: `principle:fail-closed` and `principle:reject-dont-coerce` require a documented reason, and `principle:prefer-releases-proven-by-time` names its security-patch exception. `principle:macro-services-by-default` leaves its reach to a project's election and to the stacks it fits; this principle asks only that a project's election be recorded as a named choice with its reason, which that principle does not forbid. So no tension record is drafted.

**When to revisit:** if a standard finds it must apply one term or rule differently by context and a named exception cannot carry the difference, or if a later principle comes to state the same value.

## Options Considered

### A new principle of its own (chosen)

A thirteenth principle in this module stating the value in one sentence, with its reason.

**Advantages**

- Standards and Decisions that rest on consistency can name it, so the argument is made once rather than in each case.
- The value is stated as itself, so a reader does not have to infer it from a principle about something else.
- The named-exception clause gives each case a clear test: is the difference a rule of its own with a reason, or an accident of context?

**Disadvantages**

- One more principle for every standard author to know, and one more closed question each time a principle is added.

### Fold it into `principle:single-home-per-fact`

Widen that principle's statement to cover a term's meaning and a rule's reach as well as a fact's home.

**Advantages**

- No new record; the module stays at twelve principles.
- Both concern drift: a copy that drifts and a meaning that drifts.

**Disadvantages**

- It changes the meaning of a principle many records already name, so each of those citations would silently come to rest on a wider value than it was written against.
- The context-dependence case (a rule applied only when unrelated records share a Change) is not about where a fact lives, so it would sit in that principle only by a stretched reading.
- A principle about storage and a principle about meaning would be tested by one statement, blurring both.

### Leave it to `principle:follow-the-precedent-or-explain-the-deviation`

Treat inconsistency as an unexplained deviation from precedent and add nothing.

**Advantages**

- Nothing to add or maintain.

**Disadvantages**

- A rule can be inconsistent from its first use, before any precedent exists; the backlog-versioning case was inconsistent by design, not by deviation.
- An explained deviation is still allowed under that principle; this value asks for more, an exception made a named rule of its own.
- Each case would keep being argued afresh, with no principle to name.

## Consequences

- `principle:one-meaning-applied-the-same-everywhere` is added to this module and its index. It is in force once this Decision is ratified, and the module's next release carries it.
- Standards and Decisions may name it in `principles`; existing ones that rest on it can be updated to name it as they are next changed.
- A rule whose reach depends on unrelated context, or a term used in more than one meaning, can now be challenged by citing `principle:one-meaning-applied-the-same-everywhere`.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
