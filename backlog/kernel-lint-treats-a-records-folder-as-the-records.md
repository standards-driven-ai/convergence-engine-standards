---
backlog_item_uuid: a6fc0227-5519-4dd9-b92b-ba008e70064f
backlog_item_slug: kernel-lint-treats-a-records-folder-as-the-records
title: "Have the kernel's lint treat the files in a record's folder as the record's"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-09
discovered_by: "Building the technical-design result kind"
trigger: "Before any workspace places a technical design with owned Markdown files"
concerns: [repository-structure, guardrails]
related_paths: [standard-modules/result-kind/technical-design/definition.md]
related_records:
  - {record_kind: decision, record_uuid: 8ec8e61b-94cd-49e7-8cb5-fd54c6d94a16, record_title: "Engines name slots and defaults; a project pins what it selects; a result lists its standards"}
---


# Have the kernel's lint treat the files in a record's folder as the record's

## What

A technical design owns every file in its folder (`standard-modules/result-kind/technical-design/definition.md` § Home and Owned Files). The kernel's lint reports each owned Markdown file as `UNRECOGNIZED_RECORD` inside a governed directory, where no exemption reaches it, and as `CONTENT_OUTSIDE_KINDS` outside one. A workspace that holds a design with owned Markdown files, such as test specifications or an event catalogue, cannot pass lint until the kernel treats every file inside the folder of a record at a folder home as that record's.

## Why It Matters

Until then a workspace either keeps its designs outside its governed directories and exempts them, which stops the `technical-design` provider from running on them, or carries failing findings. The kernel's rule that every piece of content is a record of a registered kind is the kernel's to revise; this module's Decision rules that the files a design owns are not records.

## Context to Resume

- Verified on 2026-12-09 in a scratch workspace that selected this module, holding a full design with about thirty owned files: `technical-design-check` passed it with no finding; the pinned kernel's `engine-lint` reported 26 owned-file findings; a prototype patch to the kernel's lint runner, exempting files inside the folder of a record whose kind's home is a file inside a folder named by its slug, left none of them.
- The kernel's consideration kind already sits in a folder (`folder_record`), but its files are reported the same way, and `folder_record` is read by the kernel's context tool as marking a consideration.
- The kernel's protections for sealed records read the record file, not its folder; the same change could extend them to the folder.

## Intended Shape

A kernel Decision and change, made in the kernel repository on its own branch: a record whose kind's home is a file inside a folder named by its slug owns every file in that folder; lint reports none of them as content outside the kinds, and the sealed-record protections cover the folder. This item closes when that change merges and this repository's kernel pin moves to it.
