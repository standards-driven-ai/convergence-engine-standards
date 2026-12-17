---
backlog_item_uuid: fb365cf0-a5f0-4ba6-8daa-016ad5431ccc
backlog_item_slug: persisted-state-rules
title: "A home for the general rules of persisted state: absence over sentinels and schema versions"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-09
discovered_by: "The review battery over the technology modules, 2026-12-09"
trigger: "A second standard module about a store or a persisted format is written, or a standard needs to cite one of these rules outside DynamoDB items and events"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
---

# A home for the general rules of persisted state: absence over sentinels and schema versions

## What

`decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns` § Challenge Statement names race-free writes, absence over sentinels and schema versions as general rules of persisted state, which the DynamoDB module leaves to them. No standard in this repository states the last two for persisted state in general:

- **Absence over sentinels:** missing data is absent, never a stand-in value such as `0` or an empty string.
- **Schema versions:** every persisted record or generated file carries the version of its schema, and a reader rejects a version it does not know, loudly.

Each holds today only where one module needs it: `dynamodb-item-design#absent-substructure` for a DynamoDB item's nested records, and `events-and-messaging#identity-in-payload` with `events-and-messaging#unknown-schema-version-rejected` for an event's payload. Race-free writes have a statement for DynamoDB, `dynamodb-item-design#race-free-writes`.

Category: gap.

## Why It Matters

A Decision that leaves rules to a general home which does not exist leaves them unstated for every other store and format: a reader cannot cite them, and a reviewer cannot check them.

## Context to Resume

- **Defined target:** the three rules stated once, as statements with identifiers, in a standard of `technology/general/` (`guideline:classification-and-placement` § Directories) that holds on any store: a module about persisted state, or principles of `design-principles` (`guideline:principles`), whichever its Decision rules. The DynamoDB and events statements above then cite them and keep only what their store or transport adds.
- **Known gap meanwhile:** the rules bind only DynamoDB items and event payloads; a record kept in another store or a generated file is bound by none of them here.
- **Needs a ruling:** the home, and the general wording, are new standards, so they wait for a Decision.

## Intended Shape

A general statement for each rule, cited by `dynamodb-item-design` and `events-and-messaging`; the Decision that places them, ratified.
