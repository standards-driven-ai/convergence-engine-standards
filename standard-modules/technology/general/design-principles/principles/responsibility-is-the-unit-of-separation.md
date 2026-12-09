---
principle_uuid: f55ee310-bf8d-40e5-b296-aef5f2caa48a
principle_slug: responsibility-is-the-unit-of-separation
title: "Responsibility Is the Unit of Separation"
record_schema_version: 1
scope: design-principles
standing: active
---

# Responsibility Is the Unit of Separation

## Statement

Code is separated by responsibility: one named kind of work, defined once and assigned to exactly one layer.

## Reason

When the unit of separation is the responsibility, two implementers of one design arrive at the same units in the same places, and a change stays inside the one unit whose work it changes.
