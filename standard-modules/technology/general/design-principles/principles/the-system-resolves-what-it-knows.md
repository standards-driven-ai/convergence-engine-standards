---
principle_uuid: d74b2c03-adf7-4bf6-86c1-f5b872b9cd4f
principle_slug: the-system-resolves-what-it-knows
title: "The System Resolves What It Knows"
record_schema_version: 1
scope: design-principles
standing: active
---

# The System Resolves What It Knows

## Statement

Values the system already holds (routing, money, identity, legal fields) come from its own records, never from what a caller sends.

## Reason

A value taken from the caller can be wrong or forged, and the system already has the right one. Resolving it from its own records removes a whole class of tampering and mistakes.
