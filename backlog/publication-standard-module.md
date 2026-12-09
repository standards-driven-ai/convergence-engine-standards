---
backlog_item_uuid: 61a396bf-97cf-41e7-880a-11d26256458c
backlog_item_slug: publication-standard-module
title: "The publication standard module: release plans, channel inventories and the channel list"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-08
discovered_by: "The record-type generalization consideration, 2026-12-08"
trigger: "Content Release starts writing release plans, or another engine needs to record what it released where"
concerns: [standards-packages, repository-structure]
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
---

# The publication standard module: release plans, channel inventories and the channel list

## What

A `publication` standard module, authored by Content Release, declaring:

1. **`release_plan`** (living): a one-time plan to release named things to named channels at stated times. Fields: `release_plan_status` (planned, running, done, cancelled), `released_records` (references to what is released), `release_at`, and `steps` (each: step, channel, form, what it does, the steps it waits on, the rules it carries out, state), with `related_records`. A run of a plan is a `procedure_run`; a rule that fires at a release moment is a condition on a step; each channel's release policy is read from the group's configuration, so the plan carries none.
2. **`channel_inventory`** (living, one per channel): what was observed live on one channel.
3. **The channel list**: a registry in the workspace, one row per channel the group releases to; `channel_slug` on a plan step and on an inventory is a value of it.
4. **Checks**: a plan's steps are in order, none is missing, every step names a listed channel; an inventory's elements are well formed.

## Why It Matters

Content Release, Writing and every group that publishes need to plan releases and record what is live where. Without a shared module each engine invents its own shapes, and a step naming a channel that does not exist passes silently, as a test run showed.

## Context to Resume

- A consideration of how the first engine's record types generalize (2026-12-08, held outside this repository) recommended this; it is not yet ruled by a Decision here.
- "Channel" is used because "surface" already means a review surface in the kernel; `channel_inventory` was chosen over `channel_listing`, since "listing" also means a store entry.
- Depends on kernel work that lets a module declare kinds and lint a workspace.

## Intended Shape

The module under `standard-modules/`, with a Decision, the two kinds' declarations and templates, the channel-list registry shape, and rule-based checks with negative tests.
