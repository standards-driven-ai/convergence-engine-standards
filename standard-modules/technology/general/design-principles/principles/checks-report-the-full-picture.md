---
principle_uuid: 3b2eb255-5526-4aca-8dd9-aab17c283cf0
principle_slug: checks-report-the-full-picture
title: "Checks Report the Full Picture"
record_schema_version: 1
scope: design-principles
standing: active
---

# Checks Report the Full Picture

## Statement

The checks run before each commit (tests, types, lint and coverage) all run and report every failure, not just the first; the slowest checks, mutation testing among them, run at the end of a block of work or before a release, not on every commit.

## Reason

A full report lets one pass fix every problem instead of one per run. Mutation testing judges how good the tests are rather than whether the code works, and its cost on every commit would slow every change for a measure that changes slowly.
