---
backlog_item_uuid: 6523dd02-21ac-4bf0-a99c-a4c2bb0b83e1
backlog_item_slug: build-the-use-case-closed-question-checks
title: "Build the use-case definition's six closed-question checks"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-06
discovered_by: "Applying the rulings of 2026-12-06 to the use-case definition"
trigger: "The kernel's closed-question provider API merges, and a repository holding use cases configures the closed-question service"
concerns: [guardrails]
related_records:
  - {record_kind: decision, record_uuid: 146d7a83-1421-45b5-a2b3-879346bd6f0c, record_title: "The definition owns every check that runs on the file; the producer keeps what only it can judge"}
---

# Build the use-case definition's six closed-question checks

## What

Built: the six checks' planners and conclusion in `standard-modules/result-kind/use-case/checks/` (`use_case_checks.handlers.closed_questions`), declared in `module.yaml` as the closed-question provider `use-case`, with tests on a fake client; the kernel asks them through its closed-question provider API (`engine-review closed-questions`). What remains: a shadow run against the service that measures each check's agreement with its review agent before any check's service answers are trusted.

## Why It Matters

Until the shadow run, a check's service answers are unmeasured; its review agent remains the reference.

## Context to Resume

The four open points were ruled on 2026-12-08 and are closed; the rulings are written in `definition.md` § Closed-question and in `decision:2026-12-03-the-definition-owns-every-check-run-on-the-file`:

1. **Where they run** (closed): through a kernel provider API for a module's closed-question checks; each check also has a review-agent form, so the service answers where available and permitted, and the agent otherwise.
2. **An uncertain answer** (closed): settled by the check's review agent; outside the battery the tool starts it, or reports the item owed, never a pass.
3. **Disclosure** (closed): a supplied use case is checked the same way; the workspace-content gate decides only whether content goes to the service.
4. **`USE_CASE_SOURCE_SUPPORTS`** (closed): reads stored source material only; an unreadable source is a finding; a source may be fetched and stored first by a tool that saves the fetched bytes (the kernel's `backlog:source-records`).

## Intended Shape

Run the checks in shadow on real use cases, with the service and the review agents both answering every item, and record agreement per check; trust a check's service answers only where agreement holds.
