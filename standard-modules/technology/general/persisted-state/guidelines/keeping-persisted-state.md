---
guideline_uuid: 46cd9927-08ce-470b-9630-251ae0f6618a
guideline_slug: keeping-persisted-state
title: "Keeping Persisted State"
record_schema_version: 2
standing: active
principles:
  - {record_kind: principle, record_uuid: fb608904-f9a9-49f9-814c-553fc22161a9, record_title: "Fail Loud, Never Silent Loss"}
  - {record_kind: principle, record_uuid: 50217f3e-3904-4e53-bccf-0bcf7d29ef47, record_title: "Reject, Don't Coerce"}
governed_by:
  - {record_kind: decision, record_uuid: f3d91794-0f72-4a02-a595-801c7f394520, record_title: "The general rules of persisted state live in a module of their own, which the store and event modules cite"}
---

# Keeping Persisted State

How anything persisted is written and read, whatever the store or format: a database record or item, an event payload, a file a tool generates. The schema-version statements bind stored records or items and message payloads. Read it before designing a stored shape, a payload or a generated format, or changing how one is written or read. A module about one store or transport cites these statements and adds only what its store or transport needs. Why: `decision:2027-01-01-general-rules-of-persisted-state-live-in-their-own-module`.

Each statement carries a permanent identifier, written `persisted-state#{words}`, never renamed or reused.

## Writes

- `persisted-state#race-free-writes` A write that depends on what is stored is race-free by construction: the check it depends on travels with the write and is decided by the store in the same step, never as a read followed by a separate write.

## Absence

- `persisted-state#absence-over-sentinels` Missing data is absent: the field, or the whole nested record, is left out, or a state field says it is missing. It is never filled with a stand-in value such as `0`, an empty string or a placeholder date, which a reader cannot tell from a real value.

## Schema Versions

- `persisted-state#schema-version-carried` Every stored record or item and every message payload carries the version of the schema it was written to, in its own content, so a reader can tell which shape it holds. It does not bind a machine-read file the kernel governs, which follows the kernel's shape rule (`decision:2026-12-08-a-shape-changes-by-new-key-names-and-kernel-migrations`).
- `persisted-state#unknown-schema-version-rejected` A reader that meets a schema version it does not know rejects the record loudly rather than guessing at its shape.
