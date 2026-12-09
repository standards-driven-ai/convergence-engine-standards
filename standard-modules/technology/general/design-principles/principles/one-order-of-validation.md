---
principle_uuid: de34d767-ac4d-4794-9bf1-627edc50bdeb
principle_slug: one-order-of-validation
title: "One Order of Validation"
record_schema_version: 1
scope: design-principles
standing: active
---

# One Order of Validation

## Statement

Input is checked in one fixed order (presence, type, format, domain, cross-field, then business rules) and rejected at its first failure, so the same input always meets the same verdict.

## Reason

A fixed order makes every implementation report the same first fault for the same input, which clients and tests can rely on, and stops a later check from running on a value an earlier one would have refused.
