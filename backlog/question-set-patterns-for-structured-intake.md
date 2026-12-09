---
backlog_item_uuid: 0a2d5303-d582-45a8-b9f7-83afcdfcfcba
backlog_item_slug: question-set-patterns-for-structured-intake
title: "Question sets for the structured-intake interviews, as patterns in a structured-intake module"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-08
discovered_by: "The record-type generalization consideration, 2026-12-08"
trigger: "The structured-intake standard module is created, or an engine first writes an intake interview"
concerns: [standards-packages, vocabulary]
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
---

# Question sets for the structured-intake interviews, as patterns in a structured-intake module

## What

The interviews an engine runs to draw out information (the steward's initialization interview, each engine's intake questions) written as patterns of type `question-set` in a `structured-intake` standard module, with the rules for choosing and ordering the questions in a section of that module's guideline, which cites the patterns. The type is already in the kernel's list of pattern types (`decision:2026-12-08-a-pattern-states-a-shape-and-a-guideline-guides-a-choice`); no module holds any question set yet.

## Why It Matters

The steward, Software Product and Writing each ask people structured questions. Without a shared module each writes its own interview shape, and the first engine built keeps six interview modules in a form no other engine can select.

## Context to Resume

- A consideration of how the first engine's record types generalize (2026-12-08, held outside this repository) recommended this; it is not yet ruled by a Decision here.
- Each pattern holds who is asked and about what, the questions with their follow-ups, and when the asking is done. The answers are not a kind: they land in the records they feed, and the conversation is a source.
- The first engine built has six interview modules to move here when it migrates onto the kernel; its migration item there tracks that side.

## Intended Shape

A `structured-intake` module under `standard-modules/` with a Decision, a guideline holding the rules for choosing questions, and one `question-set` pattern per interview, each checked by the pattern template's conformance question.
