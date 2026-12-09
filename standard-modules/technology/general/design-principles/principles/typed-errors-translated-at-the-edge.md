---
principle_uuid: 9318b612-7fdc-409d-9afa-cb1dcb66a28e
principle_slug: typed-errors-translated-at-the-edge
title: "Typed Errors, Translated at the Edge"
record_schema_version: 1
scope: design-principles
standing: active
---

# Typed Errors, Translated at the Edge

## Statement

Failures are raised as types from one shared vocabulary and travel unchanged through the code; only the edge translates them for a client, and internal detail goes to logs, never to the client.

## Reason

Typed failures let callers and tests decide by kind, not by message text. Translating once at the edge keeps client-facing codes consistent and keeps internal details, which help an attacker, out of responses.
