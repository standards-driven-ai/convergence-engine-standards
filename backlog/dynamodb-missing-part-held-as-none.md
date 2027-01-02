---
backlog_item_uuid: 94e35005-c6f4-4376-9cd2-e81e52719224
backlog_item_slug: dynamodb-missing-part-held-as-none
title: "A missing optional part may be None in code but is left off the DynamoDB item"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2027-01-02
discovered_by: "A question from the maintainer, 2027-01-02"
trigger: "The DynamoDB guideline is next revised, or a module first writes items through a serializer"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 978af05f-fe6b-48a8-9548-e61c502207ea, record_title: "DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes"}
related_paths: [standard-modules/technology/aws/dynamodb-item-design/guidelines/designing-item-schemas.md]
---

# A missing optional part may be None in code but is left off the DynamoDB item

## What

**Defined target:** application code may hold a missing optional part of an entity as None (null). The write leaves the part's attribute off the item. The item serializer drops None, and the reader turns an absent attribute back into None. Code stays simple, and storage follows `persisted-state#absence-over-sentinels`: no attribute is stored with the DynamoDB NULL type to stand for a missing part.

## Why It Matters

In DynamoDB, a stored NULL does not behave like a missing attribute (see Context to Resume). An item that holds NULL where the rule expects absence passes existence tests as if the part were present. If the attribute is an index key, the write can be refused. So whether code may hold None depends on the serializer dropping it, and no rule says so yet.

**Known gap meanwhile:** `guideline:designing-item-schemas` says a missing part's attribute is left off the item. It says nothing about how application code holds a missing part, or what the serializer does with None. The AWS SDK for Python's type table maps None to the NULL type (row 4 below). So code that hands None straight to a write stores a NULL attribute, and no rule forbids that.

## Context to Resume

- **Raised by** a question from the maintainer on 2027-01-02: should items hold a missing part as None/null, and can null ever mean something other than absence? Recorded so it holds nothing up.
- **Where a stored NULL differs from absence in DynamoDB.** Each page was read on the date its citation gives.
  1. A NULL-typed attribute exists. An attribute whose stored value is the null type "is still considered to exist, so `attribute_exists` returns true for it", and this "is different from an attribute that is absent from the item". So `attribute_not_exists` is false for it. Condition expressions and filter expressions use the same functions on that page. (AWS, "Condition and filter expressions, operators, and functions in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html, read 2027-01-02) The older `NULL` and `NOT_NULL` comparison operators also test whether an attribute exists, not its type. (AWS, "Condition", https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Condition.html, read 2027-01-02)
  2. An attribute that is a global secondary index key can't be NULL-typed, and a sparse index depends on absence.
     - Index key attributes must be top-level String, Number or Binary attributes. "Other scalar types, document types, and set types are not allowed." A write that gives an index key attribute a different data type from the index's key schema gets a `ValidationException`. (AWS, "Using Global Secondary Indexes in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html, read 2027-01-02) That sentence doesn't name NULL. It applies because null is one of DynamoDB's scalar types: "The scalar types are number, string, binary, Boolean, and null." (AWS, "Supported data types and naming rules in Amazon DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html, read 2027-01-02)
     - An item appears in the index only if the index key attributes are present in it. A missing key attribute keeps the item out of the index, and that is what makes an index sparse. (AWS, "Take advantage of sparse indexes", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-indexes-general-sparse-indexes.html, read 2027-01-02) That page does not mention NULL. This repository concludes that only absence keeps an item out of a sparse index, so NULL can't stand in for it.
  3. An explicit "cleared" state needs a state field, not null. **This is not an AWS claim; it is this repository's reasoning.** The data types page says only that Null "represents an attribute with an unknown or undefined state". (AWS, "Supported data types and naming rules in Amazon DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.NamingRulesDataTypes.html, read 2027-01-02) Neither that page nor any other page cited here gives NULL a meaning of "was set, then cleared", so a reader could not tell cleared from never set. `persisted-state#absence-over-sentinels` already allows a state field on the item to say that a part is missing, and a state field is where a cleared state belongs.
  4. SDK defaults differ. The AWS SDK for Python's table of valid DynamoDB types maps Python `None` to `Null (NULL)`. (AWS, "DynamoDB customization reference", https://docs.aws.amazon.com/boto3/latest/reference/customizations/dynamodb.html, read 2027-01-02) Some SDKs and object mappers leave out attributes that have a null value instead. (AWS, "Condition and filter expressions, operators, and functions in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html, read 2027-01-02) So dropping None is something the serializer must be made to do; it is not a given.
- **Constraints met while resuming.**
  - Removing a part on update uses the update expression's `REMOVE` action, not `SET` to null. `REMOVE` deletes attributes from the item, and does nothing if they don't exist. (AWS, "Using update expressions in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.UpdateExpressions.html, read 2027-01-02)
  - Updating a nested attribute whose parent map doesn't exist fails with a `ValidationException`. AWS's remedy there is to initialize empty maps for the parent attributes. (AWS, "Using update expressions in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.UpdateExpressions.html, read 2027-01-02) Whether an empty parent map is a stand-in value under `persisted-state#absence-over-sentinels` is open. The alternative is this repository's reasoning, not AWS's: leave the whole map off, and have a later update that sets one of its fields write the whole map.
- The how-and-why sentence on pull request #8 (at 70ceb2585bf155d727ea749322782a8cf2e43c60, in `designing-item-schemas.md`) already says that DynamoDB learns a part is missing only from the attribute's absence. This item adds the code-side half.

## Intended Shape

1. `guideline:designing-item-schemas` states the defined target behind a Decision of this module:
   - code may hold None;
   - the serializer drops None at every level, including inside a nested map;
   - the reader maps absence to None;
   - an update removes a part with `REMOVE`.
2. A negative test sits beside the serializer of the first module that writes items through one: a None field must yield no attribute, and never a NULL-typed one.
3. The module is released with a new tag.
