---
backlog_item_uuid: c283156d-08d3-4339-8849-cf9bf7b298af
backlog_item_slug: standards-evaluation-protocol
title: "Standards pass an evaluation against a bank of sample cases before release"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-11-25
discovered_by: "Reviewing how standards are judged ready for release, 2026-11-25"
trigger: "Before the first release of a standard, or a change to one, whose results can be matched against samples (Writing first)"
concerns: [guardrails, standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 4b392d66-dfef-4246-8bf0-02d345db0021, record_title: "Official standards shared between engines live in one open-source repository"}
---

# Standards pass an evaluation against a bank of sample cases before release

## What

An evaluation protocol that standards, and changes to standards, pass before release: a bank of sample cases, of the kinds the standard must handle, that its results must match before a release is published. It is researched before it is designed. Meanwhile, the kinds of case met while working are tracked as they arise, so the bank has its first entries.

## Why It Matters

Without a bank of cases, a standard is judged ready when it seems to work in use, which is noticed late and by chance. A bank lets a standard, or a change to one, be shown to handle each kind of case before it is released. The idea applies beyond writing.

## Context to Resume

- The occasion was the Writing engine's review automation: confirmation-free running reached before open source. Tracking Writing's case types as they arise belongs in the Writing engine's own backlog.
- The use-case module already carries one conforming example and one near miss with expected findings, a first instance of the idea.

## Intended Shape

A guideline in this repository saying how a standard builds and keeps its sample bank and what must match before release, with a check that runs the bank.
