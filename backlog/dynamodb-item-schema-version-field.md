---
backlog_item_uuid: 26cd8ba0-9d44-4e8c-8987-72747604dae7
backlog_item_slug: dynamodb-item-schema-version-field
title: "Where a DynamoDB item carries its schema version"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2027-01-01
discovered_by: "The review battery over pull request #8, 2027-01-01"
trigger: "The persisted-state module merges (pull request #8), the next change to dynamodb-item-design#standard-fields, or on request"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
related_paths: [standard-modules/technology/aws/dynamodb-item-design/guidelines/designing-item-schemas.md]
---

# Where a DynamoDB item carries its schema version

## What

A rule saying where a DynamoDB item carries its schema version. `dynamodb-item-design` requires `persisted-state` (pull request #8), so `persisted-state#schema-version-carried` and `persisted-state#unknown-schema-version-rejected` bind every item a service designs and owns. Yet `guideline:designing-item-schemas` cites neither, `dynamodb-item-design#standard-fields` reads as the full list of fields every item carries and names no schema version, and `pattern:item-schema-specification` has no parameter for one.

## Why It Matters

A designer reading the DynamoDB guideline cannot tell that an item must carry its schema version, or in which field, so two designs place it differently or leave it out, and a reader meeting an unknown shape cannot refuse it as the general rule requires.

**Known gap meanwhile:** the general statements bind items once pull request #8 merges, but nothing in this module says how.

## Context to Resume

- **Found by** the review battery over pull request #8 on 2027-01-01 (`guard-log/2027-01-01-0205-review-post-launch-01a2cf09-6b3b-75a5-ab95-eea6ee6c8c7e.yaml` on that branch, at 70ceb2585bf155d727ea749322782a8cf2e43c60): decision-retrospective's advisory that no DynamoDB record says where an item's schema version lives.
- The general statements are in the persisted-state module's guideline keeping-persisted-state (pull request #8, at 70ceb2585bf155d727ea749322782a8cf2e43c60); the schema-version statement binds stored records or items and message payloads, and a file the kernel governs follows the kernel's shape rule.
- Options: a `dynamodb-item-design` statement naming the field; an amendment to `dynamodb-item-design#standard-fields` plus a specification parameter; or both.

## Intended Shape

1. `guideline:designing-item-schemas` cites `persisted-state#schema-version-carried` and `persisted-state#unknown-schema-version-rejected` where it says which field of an item holds the version and how a reader refuses an unknown one, behind a Decision of this module.
2. `pattern:item-schema-specification` gains the parameter, and the module is released with a new tag.
