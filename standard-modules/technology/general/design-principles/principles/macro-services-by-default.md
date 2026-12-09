---
principle_uuid: 42c90b48-7637-4f26-abf8-34af339091c7
principle_slug: macro-services-by-default
title: "Macro-Services by Default"
record_schema_version: 1
scope: design-principles
standing: active
---

# Macro-Services by Default

## Statement

A system is built as a few macro-services by default, and a smaller service is extracted only where it clearly pays for itself. This is strongly recommended when agents do the work; a project may elect against it, and it does not apply to every stack.

## Reason

Each service boundary adds deployment, contracts and failure modes to keep consistent. A few cohesive services keep the whole within what one session can read and change, while a seam named in advance keeps a later extraction cheap. Where a stack or a project's needs make the trade-off different, the project decides.
