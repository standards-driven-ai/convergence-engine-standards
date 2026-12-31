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
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-31, stated_at: "2026-12-31T23:11:01Z"}
---

# Least surprise is a principle that holds in every line of work

## Challenge Statement

Two kinds of surprise had no principle to name.

The first is long established in interface, API and interaction design as the principle of least astonishment, also called the rule or principle of least surprise: a component should behave as the people using it expect from its name, its form and the conventions they already know.

- M. F. Cowlishaw, "The design of the REXX language", *IBM Systems Journal* 23(4), 1984, pp. 326–335, doi:10.1147/sj.234.0326 (read from the scan at https://www.cs.tufts.edu/~nr/cs257/archive/mike-cowlishaw/rexx.pdf, 2026-12-19). It asks whether a new feature carries a high "astonishment factor", and says such a feature may need redesigning.
- Geoffrey James, *The Tao of Programming*, InfoBooks, 1987, book 4, § 4.1 (https://www.canonical.org/~kragen/tao-of-programming.html, read 2026-12-19). A program should respond to its user in the way that astonishes the user least.
- Eric S. Raymond, *The Art of Unix Programming*, Addison-Wesley, 2003. Chapter 1, § Basics of the Unix Philosophy, states the Rule of Least Surprise: in interface design, always do the least surprising thing, also widely known as the Principle of Least Astonishment. Chapter 11, § Applying the Rule of Least Surprise, applies it to interfaces of every kind (http://www.catb.org/esr/writings/taoup/html/ch01s06.html and ch11s01.html, read 2026-12-19).
- Joshua Bloch, "How to Design a Good API and Why it Matters", *OOPSLA '06 Companion*, ACM, 2006, pp. 506–507, doi:10.1145/1176617.1176622. The talk's slide "Don't Violate the Principle of Least Astonishment" says an API's user should not be surprised by its behaviour, even at the cost of extra implementation effort or reduced performance (slides read 2026-12-19 from https://www.cin.ufpe.br/~if669/files/MaterialDeEnsino/Referencias/api-design-oopsla-2006.pdf, a course copy, since the ACM page refused automated reads).
- Jakob Nielsen, "10 Usability Heuristics for User Interface Design", Nielsen Norman Group, 1994, updated 2024-01-30 (https://www.nngroup.com/articles/ten-usability-heuristics/, read 2026-12-19). It states the same expectation as heuristic 2, Match Between the System and the Real World, and heuristic 4, Consistency and Standards.
- The term is older than these sources, but its earliest uses could not be read at a primary copy. This record therefore does not state them as fact. Wikipedia's "Principle of least astonishment" (https://en.wikipedia.org/wiki/Principle_of_least_astonishment, read 2026-12-19) traces the term to two earlier works:
  - an item headed "Proposal for PL/I Pseudo-name" in PL/I Bulletin no. 5, *ACM SIGPLAN Notices* 2(12), December 1967, doi:10.1145/1139502.1139504;
  - the first use in print, which it says is R. D. Bergeron, J. D. Gannon, D. P. Shecter, F. W. Tompa and A. van Dam, "Systems Programming Languages", *Advances in Computers* 12, Elsevier, 1972, pp. 175–284, doi:10.1016/S0065-2458(08)60510-0.

  **Gap.** Those two claims rest on the Wikipedia article alone. What was searched on 2026-12-19:
  - the ACM Digital Library pages and PDF, and the ScienceDirect chapter page, which both refused automated reads;
  - the Crossref, Semantic Scholar and OpenAlex records for both DOIs. These confirm the bibliographic details above, list both works as closed access, and show no open copy and no abstract;
  - a DTIC report and an Advances in Computers copy that web search turned up, which were either refused or were not the publisher's own copy;
  - general web searches for the bulletin item and the 1972 wording.

  Search-engine summaries of the ACM scan link the bulletin's use of the phrase to a different item and author than Wikipedia names. That disagreement is unresolved. Stansifer, *The Study of Programming Languages*, Prentice Hall, 1995, p. 123, as quoted by Wikipedia, gives a third claimant: Barron, 1968.

The second is a change that rests on an assumption and alters other parts of the work without anyone knowing. Those unaware can include the people who reviewed or approved those parts, the people who use or build on them, and sometimes the change's own author.

No principle in this module or in the `design-principles` module covers either. The nearest each cover only part of it:

- `principle:snapshot-at-the-boundary` keeps a record that fixes a moment from changing under its reader.
- `principle:fail-loud-never-silent-loss` makes failed or lost work show.
- `principle:follow-the-precedent-or-explain-the-deviation` asks a departure from precedent to say why.
- `principle:names-self-describe` asks a name to say what it names, not that the named thing behave as the name leads a reader to expect.

Standards and Decisions that need to forbid either kind of surprise would each restate it in their own words.

## Decision

- **`principle:least-surprise` is added to this module, with two halves:**
  - what people use, review or rely on behaves as its name, form and conventions lead them to expect, which is the principle of least astonishment as interface, API and interaction design use it;
  - a change that alters what they reviewed, approved or rely on tells them so.

  The principle record holds the statement and reason. This record holds the sources.
- **It holds in every line of work,** so it lives in this module rather than a domain's principles module (`guideline:principles` § A Principle and Its Home). It covers people using a product, callers of an interface and members reviewing work alike.
- **It declares no tension.** It was asked of each principle in this module and in the `design-principles` module. Following it never requires breaking another, because behaving as expected and telling people what a change alters are always possible alongside them.

## Rationale

People act on what they expect: a control used by habit, an interface called by its name, an approval given to what was shown. When behaviour departs from that, the departure is misused or misread, whether it was designed in or arrived with an unannounced change. Either way the harm is done where it is least visible, and the fault surfaces later, far from its cause. Both halves come from one value, so they are one principle. The established sources above state the first half for interfaces, and the second extends it from how a thing behaves to how it changes. Naming the value once lets every standard and Decision that guards against surprise cite it rather than restate it (`principle:single-home-per-fact`).

The two closed questions of `guideline:principles` § Adding a Principle were asked of every existing principle.

**Is it the same value in other words? No.**

- `principle:snapshot-at-the-boundary` concerns records that fix a moment. This concerns anything relied upon, including living records and products.
- `principle:fail-loud-never-silent-loss` concerns failures. This concerns behaviour and changes that work as intended.
- `principle:follow-the-precedent-or-explain-the-deviation` concerns how a case is decided. This concerns what the people meeting the result expect.
- `principle:names-self-describe` concerns the name. This concerns the behaviour behind it.
- `principle:reject-dont-coerce` concerns input. This concerns the work itself.

**Can following it ever require breaking another? No.** The nearest neighbours are complements, not tensions.

- `principle:single-home-per-fact` means an edit at a fact's home reaches everything that cites it. This principle asks that those citers be told, not that the fact be copied.
- `principle:correct-design-over-shortcuts`, `principle:work-conforms-to-standards` and `principle:fail-closed` can each require a change that alters what people relied on. This principle does not forbid the change; it requires the change to say so.

**When to revisit:** if a case arises where meeting expectations or telling the people a change affects would itself do harm, which would be a tension to record; or if a domain needs a narrower form of the principle in its own principles module.

## Options Considered

No alternative was weighed: this Decision records a directive.

## Consequences

- `principle:least-surprise` joins this module's principles and its README index. It is in force once this Decision is ratified.
- It can be named in `principles` by standards and Decisions that guard against either kind of surprise: interface, API and interaction designs that must match their users' expectations, and work that alters what others reviewed, approved or rely on.
- No tension record is added. One is added only if a case shows that following this principle requires breaking another.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
