---
decision_uuid: c937f7f4-05e4-4613-b5a2-db561bc52894
decision_slug: 2026-11-29-a-use-case-starts-from-the-websites-format-with-two-improvements
title: "A use case starts from the website's format, with deferrals that say what reopens them, a source on every statement, a part for constraints, and forms a program can check"
record_schema_version: 1
scope: use-case
decided_on: 2026-11-29
concerns: [documentation, sourcing, guardrails]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 4efde055-a859-4d71-87ca-e6e45f574393, record_title: "Engines and standard modules extend the record kinds by declaration, and one engine-lint loads their checks"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/templates/use-case.template.md, standard-modules/result-kind/use-case/examples/conforming/renew-a-library-loan.md]
principles:
  - {record_kind: principle, record_uuid: 4154ba71-8b0f-4a47-808c-8ad9b0760e95, record_title: "Follow the Precedent or Explain the Deviation"}
  - {record_kind: principle, record_uuid: d45673d8-05a7-4fcd-be88-3334aa8991c0, record_title: "Defer With a Recorded Trigger"}
---

# A use case starts from the website's format, with deferrals that say what reopens them, a source on every statement, a part for constraints, and forms a program can check

## Challenge Statement

Engines that build new behaviour need one shared shape for a use case, so that a use case one engine or person writes can be read, checked and built from by another. The group's website already had a use-case format in use, proven on real use cases. Two weaknesses showed in it: an Out of Scope item said only where the work went, so the reason to come back to it, and what was missing meanwhile, were lost; and a use case named one source for the whole of it, so no single statement could be traced to where it came from. Drafting the definition without settling both would carry the weaknesses into every engine that adopts it.

Two further gaps showed once the definition was drafted:

- **Constraints had no home.** A use case says what the actor and outside systems can observe, never how the product is built. Members sometimes do constrain how something is built, for a reason the builder must respect. Software Product's Decision that a use case is precise enough to reproduce its behaviour (in `software-product-convergence-engine`) records such a constraint "as a constraint, with its reason", but the parts had no place for one, and one written into a flow step or criterion would fail `USE_CASE_OBSERVABLE`. Without a home, a constraint is either lost or misplaced.
- **Some forms could not be checked by a program.** The definition's rule-based checks must be implementable exactly by a program (`decision:2026-12-03-the-definition-owns-every-check-run-on-the-file`). A flow that states in prose where it branches and rejoins, or states no exit at all, cannot be resolved by a program. That every flow is covered by a criterion cannot be checked from the file unless each criterion says what it covers. A negative case left implied is one each reader infers differently, yet each acceptance criterion needs a negative test as well as a positive one.

## Decision

A use case keeps the website's parts, in the website's order, with `None.` for a part with nothing to say, criteria never renumbered, and a use case in force changed only by a new version. It improves on the website's format in four ways:

1. **A deferral says what reopens it.**
2. **Every statement names its source.**
3. **A member's constraint has a part of its own, with its reason,** the only place a use case says how something is built.
4. **Flows, coverage and negative cases take forms a program can check:** each alternative or error flow states where it branches and where it rejoins or ends, each acceptance criterion names the flows it covers, and a criterion may state what must not happen.

The header is the kernel's record header for a sealed, standing record. The parts, their forms and the header: `standard-modules/result-kind/use-case/definition.md` § Parts, § Flows, § Criteria, § Deferrals, § Sources, § Constraints, § Header.

## Rationale

A shared definition earns adoption by being familiar and by fixing what is known to fail, not by being new. Starting from a format already used on real use cases keeps what has worked and makes the definition familiar to those who wrote them; the improvements address the weaknesses that showed in that use and in drafting. A deferral that records its target, trigger and gap can be resumed without working it out again, which the website's pointer alone could not guarantee. A source on each statement lets anyone check that statement against where it came from, and turns a statement with no source into an open question instead of an assumption.

A Constraints part keeps flows and criteria free of design while keeping the member's constraint with the use case it governs. Recording a constraint as an assumption would add no part, but an assumption is taken as true while a constraint is required, so mixing them hides which is which. Leaving constraints to the design would keep the use case purely observable, but the constraint and its reason would be lost between the two. Requiring the reason lets the builder tell what the constraint protects, and when it would stop applying. Holding `None.` when empty, like the other parts that may be empty, keeps one way to say "considered, nothing here", and keeps the part in the kernel's fixed section order.

The rule-based checks are only as good as the forms they read: a program can resolve a branch or rejoin point only when it is written in a fixed form, and can check coverage only when each criterion says what it covers. Fixed forms turn link, coverage and negative-case checking from a judgement into a check anyone can run, at the cost of a little freedom in how writers phrase a flow. A Not line puts the negative test in the criterion itself, where a reader would otherwise infer it, and lets a test writer derive positive and negative tests from the same criterion; a criterion that rules out more than one thing states each on a line of its own, since forcing several negatives onto one line would blur them or force a split the behaviour does not call for. Using the kernel's record header lets the kernel's lint check a use case's header with no code of the module's own. Prose links and a header of the module's own would let writers use their own words, but every link and coverage claim would then need a model-run or closed-question check, which is slower, costs tokens and can disagree between runs, and the module would carry header code the kernel already has.

Against the format-level alternatives: the format unchanged costs its users nothing to learn but carries its weaknesses into every engine that adopts it, and a format designed from scratch would be free of the website's history but would discard a shape already proven, ask every writer to learn it anew, and still have to rediscover the parts the website's format already settled. The chosen option's costs (tagging every statement, a part that is usually `None.`, fixed forms) are writing that pays for itself in the checks it enables.

**When to revisit:** when use cases written under the definition show a part that is routinely `None.` or routinely stretched past its purpose; when tagging every statement costs more than the checks it enables are worth; when constraints routinely restate a standard the builder already follows, or carry design that belongs to the design; when writers routinely find the fixed forms obstruct what a flow needs to say; when the kernel's record header changes.

## Options Considered

### The website's format, with the four improvements (chosen)

**Advantages**

- Proven on real use cases; little new to learn for its parts.
- A deferral can be resumed without being worked out again, because it records its target, what reopens it and the gap meanwhile.
- Each statement can be traced to where it came from, and a statement with no source surfaces as an open question.
- A member's constraint has one checkable home, apart from observable behaviour, and carries the reason the builder needs.
- Every link, coverage claim and negative is checkable by a program, the same way every time; each Not line yields its own negative test.
- No header code of the module's own; the kernel's lint checks the header.
- The improvements are checkable by a program (`USE_CASE_DEFERRALS`, `USE_CASE_SOURCES`, `USE_CASE_CONSTRAINTS`, `USE_CASE_FLOW_LINKS`, `USE_CASE_FLOW_COVERAGE`, `USE_CASE_CRITERION_FORM`).

**Disadvantages**

- Tagging every statement adds writing to every use case.
- One more part in every use case, usually `None.`.
- Writers follow fixed forms where prose would otherwise do, and writers who know the website's format meet several changes to it.
- A change to the kernel's record header reaches every use case.

### The website's format unchanged

**Advantages**

- No change for those who know it, and nothing to migrate.

**Disadvantages**

- Deferrals lose their trigger and gap, so each must be worked out again when it is reopened.
- Statements cannot be traced one by one, so an unsupported statement reads like a supported one.
- Every engine that adopts it inherits both weaknesses.

### A new format designed from scratch

**Advantages**

- Free of the website's history, so every part can be chosen for checking by a program.

**Disadvantages**

- Discards a shape already proven on real use cases.
- Every writer learns a new format, and parts the website's format already settled are worked out again.

### Record constraints as assumptions

**Advantages**

- No new part.

**Disadvantages**

- An assumption is taken as true; a constraint is required. Mixing them hides which is which.

### Leave constraints to the design

**Advantages**

- The use case stays purely observable.

**Disadvantages**

- The member's constraint and its reason are lost between the use case and the design.

### Prose links and coverage, and a header of the module's own

**Advantages**

- Writers state branch and rejoin points in their own words.
- The header can be shaped to use cases alone.

**Disadvantages**

- Links and coverage could be checked only by closed-question or model-run checks, not rule-based ones, so checking costs tokens and can differ between runs.
- Negatives stay implied, so each reader infers a different negative test.
- The header would need lint of its own, duplicating the kernel's.

## Consequences

- Every use case carries a Sources part and a Constraints part; the template and both examples carry them, and the conforming example has one constraint.
- `USE_CASE_SOURCES`, `USE_CASE_DEFERRALS`, `USE_CASE_CONSTRAINTS`, `USE_CASE_FLOW_LINKS`, `USE_CASE_FLOW_COVERAGE` and `USE_CASE_CRITERION_FORM` run on the file.
- Software Product's precision Decision cites the Constraints part instead of adding constraints of its own.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
