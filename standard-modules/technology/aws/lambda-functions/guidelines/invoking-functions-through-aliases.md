---
guideline_uuid: fc0c375f-3e68-43f8-bad6-74b8d9220772
guideline_slug: invoking-functions-through-aliases
title: "Invoking Functions Through Aliases"
record_schema_version: 1
standing: active
principles:
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
related_records:
  - {record_kind: decision, record_uuid: b8ad84e8-4f2f-4d4e-9de2-b7bf094166e1, record_title: "Every invoker of a Lambda function invokes an alias, never a version"}
---

# Invoking Functions Through Aliases

How anything that invokes an AWS Lambda function names the function it invokes. Read it before wiring a front door, an event rule, a queue or another service to a function, or before releasing a new version of one. Why: `decision:2026-12-09-lambda-functions-are-invoked-through-aliases`.

Each statement carries a permanent identifier, written `lambda-functions#{words}`, never renamed or reused.

## Aliases, Not Versions

- `lambda-functions#invoke-through-alias` Whatever invokes a function (an API front door, an event rule, a queue, another service) invokes a function alias, never a published version and never the unpublished latest code, so that moving the alias shifts all traffic at once and permits staged rollouts with no downtime.
