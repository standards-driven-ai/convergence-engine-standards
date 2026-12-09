---
principle_uuid: 90aed28f-0b42-4471-8404-6da27fc0116d
principle_slug: validate-once-at-the-boundary
title: "Validate Once at the Boundary"
record_schema_version: 1
scope: design-principles
standing: active
---

# Validate Once at the Boundary

## Statement

Input is validated once, where it enters (a handler, a consumer, a loader), and interior code trusts validated values.

## Reason

Validation repeated inside drifts from the boundary's and multiplies the places a rule must change; validation missed at the boundary lets bad data travel. One place makes the rule complete and checkable.
