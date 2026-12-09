---
backlog_item_uuid: e1b4390e-8e19-4bd3-9a79-b67e3a9f4c4e
backlog_item_slug: goal-tracking-standard-module
title: "The goal-tracking standard module: goals, efforts and observations"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-08
discovered_by: "The record-type generalization consideration, 2026-12-08"
trigger: "The steward designs its first goal records"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
---

# The goal-tracking standard module: goals, efforts and observations

## What

A shared `goal-tracking` standard module declaring three kinds: a **goal** (what is aimed at, its priority and limits), an **effort** (a time-boxed push toward a goal, with a baseline and a measure) and an **observation** (one dated reading in a series, tied to the goal or effort it bears on, with where it was read).

## Why It Matters

The steward, a group's launch tracking and Software Product's measurement each need goals, efforts and readings against them. A shared module gives them one shape, so a goal set in one place is tracked the same way everywhere, and a market signal is recorded as an observation rather than as a kind of its own.

## Context to Resume

- A consideration of how the first engine's record types generalize (2026-12-08, held outside this repository) recommended this; it is not yet ruled by a Decision here.
- Only an outline on purpose: the fields and templates are designed with the steward when it writes its first goal records. Discipline-specific fields (for example qualification types or readiness) stay in the engine that needs them.

## Intended Shape

The module under `standard-modules/`, with a Decision, the three kinds' declarations and templates, and checks, built when the steward designs its first goal records.
