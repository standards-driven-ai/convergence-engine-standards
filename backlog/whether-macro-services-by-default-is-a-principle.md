---
backlog_item_uuid: c8bb81a2-0714-40c6-8919-94ef113989a4
backlog_item_slug: whether-macro-services-by-default-is-a-principle
title: "Whether macro-services by default is a principle, a guideline or neither"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2027-01-01
discovered_by: "The review battery over pull request #13, run 5, then put to the maintainer, 2027-01-01"
trigger: "A standard or Decision next names macro-services-by-default, the design-principles module is next changed, or on request"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 41ea393c-52c3-4ba0-8d93-40a3d38a3b58, record_title: "Principles are defined once, in principles modules, and named by every standard and Decision that rests on them"}
related_paths: [standard-modules/technology/general/design-principles/principles/macro-services-by-default.md, guard-log/2027-01-01-0144-gap1-external-claims-guard-01a2cef9-dd24-7679-a471-41fd6ff60b1e.yaml]
---

# Whether macro-services by default is a principle, a guideline or neither

## What

A ruling on what `principle:macro-services-by-default` is. It sits in the `design-principles` module, so it holds for the technology domain's software design, not in the general `principles` module. The maintainer stated on 2027-01-02 that it is not a general principle and applies to software design, and left open whether it is a principle at all (`TODO(owner: maintainer)`: recorded only in a conversation until a Decision or ruling record holds it). It may stay a principle, become a guideline of a software-design standard, or be neither.

## Why It Matters

A principle states a value and holds no procedure (`guideline:principles` § A Principle and Its Home). This one's Statement carries an election, "a project may elect against it, and it does not apply to every stack", which reads as a default a project chooses rather than a value every design holds. Records already name it: `decision:2026-12-08-principles-are-defined-once-and-named-by-what-rests-on-them`, `decision:2026-12-29-consistency-is-a-principle-of-its-own` and the `design-principles` README.

**Known gap meanwhile:** it stays an active principle, and a Decision may name it as a principle it rests on.

## Context to Resume

- **Found by** the review battery over pull request #13, run 5 (`guard-log/2027-01-01-0144-gap1-external-claims-guard-01a2cef9-dd24-7679-a471-41fd6ff60b1e.yaml`): reference-semantics found that the consistency Decision's answer to the second closed question of `guideline:principles` § Adding a Principle did not hold for this principle, and the Decision now answers it on its own. The question of what it is was then put to the maintainer.
- The records naming it, found by `git grep macro-services-by-default` at c3a1bab594f8ba006ab1d55625d2f5f93d89a753 on 2027-01-02: the two Decisions and the README above, and that run log. None of the ten engine repositories (career-development, content-release, correspondence, software-design, software-implementation, software-product, steward, video-production, visual-identity and writing) or the kernel names it by that slug (the same search at each one's `origin/main` after a fetch, 2027-01-02). The software-design engine's `guidelines/design-principles.md` states its substance without the slug, which a move under Intended Shape step 2 would also reach.

## Intended Shape

1. A ruling: it stays a principle in `design-principles`, becomes a guideline of a software-design standards module, or is dropped.
2. If it moves or goes, a Decision records why, the records naming it change in the same Change, and the principle is retired.
3. If it stays, its Statement is checked against § A Principle and Its Home, and its election is kept or moved to where a project elects it.
