---
backlog_item_uuid: 33bd3bbf-2df9-40c0-bd48-5912cf673d17
backlog_item_slug: owning-the-rule-and-pattern-kinds
title: "Decide who owns the rule and pattern kinds before the second multi-part standard is published"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-08
discovered_by: "The third consideration of the standards layout, which found two modules declaring one kind cannot be selected together"
trigger: "A second module here needs a rule or pattern record, or the first multi-part standard is published"
concerns: [standards-packages, repository-structure]
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
---

# Decide who owns the rule and pattern kinds before the second multi-part standard is published

## What

A standard's parts are records of their kinds: principle, rule, guideline, pattern. `principle` and `guideline` are kernel kinds; `rule` and `pattern` are not. Two modules that each declare a kind of the same name cannot be selected together, since the kernel refuses a kind claimed twice. Run each way of owning the two kinds once on a copy of the kernel, then decide: either they become kernel kinds, or exactly one module here declares them and every standard that holds such a part requires it.

## Why It Matters

The first two multi-part standards would both hold rules. If each declared `rule` itself, no group could select both. The choice fixes the shape of every rule and pattern record, so it has to be made before a second standard depends on it.

## Context to Resume

- Kernel kinds: nothing to require and linted everywhere, but their shapes follow the kernel's release cycle and every repository gains their homes.
- One owning module: the shapes stay with the standards, but every standard with such a part requires that module.
- The holding repository's lint reading the kinds its own modules declare is fixed in the kernel either way.
- Neither way has been run.

## Intended Shape

One run of each on a copy of the kernel with two multi-part standards, then a Decision here (if one module owns them) or in the kernel (if they become kernel kinds).
