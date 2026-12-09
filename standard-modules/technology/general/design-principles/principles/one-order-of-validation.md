---
principle_uuid: de34d767-ac4d-4794-9bf1-627edc50bdeb
principle_slug: one-order-of-validation
title: "One Order of Validation"
record_schema_version: 1
scope: design-principles
standing: active
related_records:
  - {record_kind: decision, record_uuid: c1737023-31c7-4da1-aefb-0586b66b0dce, record_title: "Validation keeps its fixed order and reports every failure it can determine in one response"}
---

# One Order of Validation

## Statement

Input is checked in one fixed order (presence, type, format, domain, cross-field, then business rules), and every failure the checks can determine is reported together in one rejection. A check that depends on an earlier one passing is skipped for that value when the earlier one fails, so the same input always meets the same verdict.

## Reason

A fixed order makes every implementation report the same failures for the same input, which clients and tests can rely on, and stops a later check from running on a value an earlier one would have refused. Reporting every failure at once lets the sender correct all of them in one pass instead of discovering them one retry at a time.
