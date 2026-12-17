---
decision_uuid: 8c795058-af16-41d2-8657-a55ee0bfeb3a
decision_slug: 2026-12-16-least-surprise-holds-in-every-line-of-work
title: "Least surprise is a principle that holds in every line of work"
record_schema_version: 1
scope: principles
decided_on: 2026-12-16
concerns: [change-control, standards-packages]
decision_form: directive
principles:
  - {record_kind: principle, record_uuid: 7e5bb47b-7f99-424e-9765-69df96be9a0e, record_title: "Least Surprise"}
---

# Least surprise is a principle that holds in every line of work

## Challenge Statement

A change can rest on an assumption that alters other parts of the work without anyone knowing: not the people who reviewed or approved those parts, not the people who use or build on them, and sometimes not the change's own author. No principle in this module or in the `design-principles` module says this must not happen. The nearest each covers only part of it: `principle:snapshot-at-the-boundary` keeps a record that fixes a moment from changing under its reader, `principle:fail-loud-never-silent-loss` makes failed or lost work show, and `principle:follow-the-precedent-or-explain-the-deviation` asks a departure from precedent to say why. A deliberate change that works as intended, departs from no precedent and fixes no moment can still alter what someone reviewed, approved or relies on, and none of the three asks that they be told. Standards and Decisions that need to forbid that have no principle to name, so each would restate it in its own words.

## Decision

- **`principle:least-surprise` is added to this module:** what people use, have reviewed, approved or rely on behaves as they were led to expect, and a change that alters it tells them so. The principle record holds its statement and reason.
- **It holds in every line of work,** so it lives in this module rather than a domain's principles module (`guideline:principles` § A Principle and Its Home). It covers people using a product and members reviewing work alike.
- **It declares no tension.** Asked of each principle in this module and in the `design-principles` module, following it never requires breaking another, because telling people what a change alters is always possible alongside it.

## Rationale

People act on what they were shown. A review, an approval, or work built on another thing is worth only as much as the thing staying as it was shown, or its readers learning that it did not. A change that alters such a thing unannounced does the most harm where it is least visible: the people who relied on it carry on, and the fault surfaces later, far from its cause. Naming this once lets every standard and Decision that guards against it cite the principle rather than restate it (`principle:single-home-per-fact`).

The two closed questions of `guideline:principles` § Adding a Principle were asked of every existing principle. On the first, it is not another principle in other words: `principle:snapshot-at-the-boundary` concerns records that fix a moment, and this concerns anything relied upon, including living records and products; `principle:fail-loud-never-silent-loss` concerns failures, and this concerns changes that work as intended; `principle:follow-the-precedent-or-explain-the-deviation` concerns how a case is decided, and this concerns who learns what a change alters; `principle:reject-dont-coerce` concerns input, and this concerns the work itself. On the second, the nearest neighbours are complements rather than tensions. `principle:single-home-per-fact` means an edit at a fact's home reaches everything that cites it; this principle asks that those citers be told, not that the fact be copied. `principle:correct-design-over-shortcuts`, `principle:work-conforms-to-standards` and `principle:fail-closed` can each require a change that alters what people relied on; this principle does not forbid the change, it requires that the change say so.

**When to revisit:** if a case arises where telling the people a change affects would itself do harm, which would be a tension to record; or if a domain needs a narrower form of the principle in its own principles module.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `principle:least-surprise` joins this module's principles and its README index, in draft until this Decision is ratified.
- Standards and Decisions that guard against a change altering what others relied on can name it in `principles`, as can work that brings a standard into force over work already done.
- No tension record is added; one is added when a case shows that following this principle requires breaking another.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
