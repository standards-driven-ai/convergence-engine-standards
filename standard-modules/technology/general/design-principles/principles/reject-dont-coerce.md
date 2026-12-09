---
principle_uuid: 50217f3e-3904-4e53-bccf-0bcf7d29ef47
principle_slug: reject-dont-coerce
title: "Reject, Don't Coerce"
record_schema_version: 1
scope: design-principles
standing: active
---

# Reject, Don't Coerce

## Statement

Contradictory or malformed input is rejected with a message naming what was wrong, never silently changed into something acceptable; a coercion needs a documented reason.

## Reason

Silent coercion hides the sender's mistake and acts on a guess at what was meant. A rejection lets the sender correct it once, where the mistake was made.
