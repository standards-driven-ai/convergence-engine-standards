---
principle_uuid: 8aa48de5-81ac-4da0-a342-8498551f0420
principle_slug: fail-closed
title: "Fail Closed"
record_schema_version: 1
scope: design-principles
standing: active
---

# Fail Closed

## Statement

When a check cannot decide, the default is to deny; failing open needs a documented reason.

## Reason

An unexpected state is more often an error or an attack than a case to allow. Denying by default keeps a gap in the checks from becoming a gap in protection.
