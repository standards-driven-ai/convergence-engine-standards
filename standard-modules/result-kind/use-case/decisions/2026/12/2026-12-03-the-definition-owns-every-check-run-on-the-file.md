---
decision_uuid: 146d7a83-1421-45b5-a2b3-879346bd6f0c
decision_slug: 2026-12-03-the-definition-owns-every-check-run-on-the-file
title: "The definition owns every check that runs on the file; the producer keeps what only it can judge"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-03
concerns: [guardrails]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: c937f7f4-05e4-4613-b5a2-db561bc52894, record_title: "A use case starts from the website's format, with deferrals that say what reopens them, a source on every statement, a part for constraints, and forms a program can check"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/checks]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
---

# The definition owns every check that runs on the file; the producer keeps what only it can judge

## Challenge Statement

A use case can be written by an engine or supplied by a person. Software Product's first draft of its precision Decision held the checks a use case must pass, so a person supplying one would have needed that engine to check it, and an engine adopting the definition would have duplicated them. A check that is mechanical is cheaper, faster and more repeatable as a tool than as an agent working through it by hand, and a use case cannot be checked at all until a tool exists. The question arises for every use case written or received, and for every engine that adopts the definition.

## Decision

- **The definition owns every check that runs on the file,** rule-based and closed-question, runnable by anyone holding the file. The rule-based checks are a tool the module owns, with tests; the closed-question checks are planned and concluded by the module's tool and asked by the kernel, each with a review-agent form so every check always runs.
- **A supplied use case is checked the same way as one an engine wrote,** and `USE_CASE_SOURCE_SUPPORTS` reads stored source material only.
- **The producer keeps what only it can judge,** runs every check before passing a use case on, and a receiver does not run them again. Software Product's Decision that a use case is precise enough to reproduce its behaviour (in `software-product-convergence-engine`) cites the definition for every check it owns and keeps these.
- The header is checked by the kernel's lint against `record-kinds.yaml`.

The standard: `standard-modules/result-kind/use-case/definition.md` § Who Makes and Uses It, § Checks, § Running the Rule-Based Checks, § Running the Closed-Question Checks and § What These Checks Leave to the Producer.

## Rationale

A check belongs with the standard it enforces, run once by whoever is in a position to run it. One home per check keeps two copies from drifting apart, and holds a supplied use case to exactly the checks an engine's own use cases meet. A check that needs only the file can be run by anyone; one that needs the member, or independent readers, can be run only by whoever produces the use case, so the producer keeps those.

A tool owned by the module ships, versions and is tested with the definition it implements, and the examples become its fixtures; built as soon as the checks are settled, it lets use cases be checked now rather than after the kernel can load it, and agents never spend turns running mechanical checks by hand in the meantime. Checking once, where the use case is produced, keeps each hand-off from repeating work already done: a received use case is a result that has already passed its checks, and running them again at every engine that receives it costs time and tokens at each hand-off while catching only a producer that skipped its own duty.

Checks held in each producing engine would let each engine read whole without opening the definition, but the copies drift and a person supplying a use case would depend on an engine to check it. Waiting for the kernel's module loader would build the tool once in its final shape, but no use case could be checked meanwhile. The chosen option's cost is a tool that runs separately until the kernel can load it.

A closed-question check that only the service could answer would not run for a group without the service or an account with credits for it, so each check carries its question in a form a review agent answers too; the service makes a check cheaper, never possible. Who supplied a use case changes nothing about what it must pass, so it changes nothing about how it is checked; the only question a supplier's workspace raises is whether its content may leave the machine, which the kernel's gate already answers. A source is checked against what is stored because a page fetched at check time can differ from the one the statement was written from, and an unreadable source is a finding because a check that could not run has not passed. Saving fetched bytes with a tool keeps a stored source exactly as received and spends no output tokens on copying it.

**When to revisit:** when a received use case is found to have failed a check its producer should have run; when the kernel loads module checks through `engine-lint` (`backlog:load-use-case-checks-in-engine-lint`); when a closed-question check's service answers have been measured against its review agent in shadow runs; when the kernel gains a tool that fetches and stores a source.

## Options Considered

### Checks in the definition, built as the module's tool; the producer keeps its judgments (chosen)

**Advantages**

- A supplier checks a use case without any engine.
- Each check has one home, versioned and tested with the definition, with the examples as its fixtures.
- Use cases can be checked now, and agents do not run mechanical checks by hand.
- Checks run once, by the producer, so no hand-off repeats them.
- Every closed-question check runs for every group, with the service or without it, and an unanswered item is owed, never passed.
- A supplied use case meets exactly the checks an engine's own does.

**Disadvantages**

- The tool is self-contained until the kernel can load it, so engines run it separately for now.
- A receiver relies on the producer having run every check.
- Without the service, each closed-question check costs a review agent's reading.
- A source must be stored before `USE_CASE_SOURCE_SUPPORTS` can check it, and no kernel tool stores a fetched source yet.

### Checks in each producing engine

**Advantages**

- Each engine reads whole without opening the definition.

**Disadvantages**

- Copies drift, so a use case could pass in one engine and fail in another.
- A person supplying a use case depends on an engine to check it.

### Closed-question checks answered only by the service

**Advantages**

- Cheap and uniform for every group that has the service.

**Disadvantages**

- A group without the service, or without permission to send a workspace's content, could not run the checks at all.
- An uncertain answer would have nowhere to go but a pass, a fail, or a person.

### Every engine that receives a use case runs the checks again

**Advantages**

- Catches a producer that skipped a check.

**Disadvantages**

- The same checks run again at every hand-off, spending time and tokens on work already done.
- A received result is treated as unchecked, though passing its checks is part of what makes it a result.

### Wait for the kernel's module loader before building the tool

**Advantages**

- Built once, in its final shape.

**Disadvantages**

- No use case could be checked meanwhile, or agents would run the checks by hand until the loader exists.

## Consequences

- `use-case-check` runs on any use-case file and reports findings with their check codes.
- Wiring it into `engine-lint` waits on the kernel: `backlog:load-use-case-checks-in-engine-lint`.
- The closed-question checks run through the kernel's `engine-review closed-questions`, from the provider `module.yaml` declares; the examples' cited sources are stored in `examples/sources/`.
- An engine's intake of a supplied use case does not check it again.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
