---
decision_uuid: df847286-65f2-4dd6-a712-08a1250dc7d0
decision_slug: 2026-12-09-facets-make-technology-standards-composable
title: "Technology standards keep a core that assumes no facet, and the facets they key conditional parts to are defined in one module"
record_schema_version: 1
scope: technology-facets
decided_on: 2026-12-09
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: f82da0eb-1dca-46b2-a682-ded1e1d2f513, record_title: "Vocabularies Are Closed, Registered Sets"}
  - {record_kind: principle, record_uuid: 75491b52-d8c1-4bd5-9c51-dd0812501c2b, record_title: "Vendor Independence"}
  - {record_kind: principle, record_uuid: 694a8579-c14a-4d9c-89f2-7d1aca6b1f85, record_title: "Build for Confirmed Needs"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_records:
  - {record_kind: decision, record_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368, record_title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one"}
related_paths: [standard-modules/technology/general/technology-facets, standard-modules/technology/general/http-apis, standard-modules/technology/general/events-and-messaging, standard-modules/technology/aws/dynamodb-item-design, standard-modules/technology/aws/lambda-functions]
---

# Technology standards keep a core that assumes no facet, and the facets they key conditional parts to are defined in one module

## Challenge Statement

The `http-apis` standards, the event standards and the DynamoDB item standards each hold statements that are true only under a condition the work may or may not be in: bodies serialized as JSON, a consumer's store being DynamoDB, events travelling on EventBridge, a collection paged by cursor or by limit and offset. Written into each module's text, those statements bind every group that selects the module, including one whose services speak a binary format, keep their markers in another store or use another bus. A group would have to fork the module or ignore part of it. The kernel now lets a module keep a core that assumes no condition and add conditional parts keyed to facets (`decision:2026-12-09-facets-make-standard-modules-composable`, in the kernel), but each facet must be defined once, by a module that asserts none, before any module may name it.

## Decision

- **The `technology-facets` module defines the facets** these modules name, as the rows of `registry:facets`. It asserts no facet and requires only the principles modules, so a module that requires it to name a facet brings no facet into force.
- **The facets defined now,** each slug an aspect and a value (the kernel's `guideline:standard-modules` § Facets): `payload-format-json`, `api-front-door-aws-api-gateway`, `handler-host-aws-lambda`, `datastore-dynamodb`, `event-transport-eventbridge`, and the two facets of the `paging-style` aspect, `paging-style-cursor` and `paging-style-limit-offset`. Both paging styles are supported; each has its own conditional parts, and a project may have both in force.
- **Every module's core assumes no facet.** `http-apis` keeps its JSON statements in a conditional part for `payload-format-json` and its paging codes in parts for each paging style; `events-and-messaging` keeps its DynamoDB statements in a part for `datastore-dynamodb` (citing `dynamodb-item-design`) and its EventBridge statements in a part for `event-transport-eventbridge`; `dynamodb-item-design` asserts `datastore-dynamodb` and keeps its paging statements in parts for each paging style.
- **A rule about one product's service belongs to that product's module,** not to a part of another: the rule that invokers use a Lambda alias moves to the `lambda-functions` module, which asserts `handler-host-aws-lambda`.
- **The serialized-string rule is not offered as a shared-rule facet,** though the kernel's `decision:2026-12-09-facets-make-standard-modules-composable` allows one and names this rule as its example: switched on as a facet it could also be left off, and it is a correctness rule of the one store these modules cover. It stays stated once, in `guideline:designing-item-schemas`, and is cited where it is relied on; its one exception is stated with it and decided in `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns`.

## Rationale

The aim is that a group selects a module and receives every statement that holds for its work and none that does not. A core that assumes no facet does that, and a conditional part keeps each conditional statement's text and identifier, so citations keep resolving and nothing is restated. Defining every facet in one module that asserts none keeps each facet's meaning in one place and lets any module name it without dragging a condition into force.

Paging is an aspect with two facets rather than one facet with alternative handlings because both styles may be in force in one project, endpoint by endpoint, and a statement for one style binds only the endpoints that page that way. The Lambda rule moves rather than becoming a part because it would still bind with `http-apis` left out: it is about the Lambda service. The serialized-string rule is a rule, not a condition the work is in; making it a facet would let a group switch a correctness rule off.

`api-front-door-aws-api-gateway` names a condition the work is in and a bundle selects; the first rules about API Gateway, how its gateway responses, preflight and an HTTP API's CORS configuration grant browser origins, key to it as a conditional part of `http-apis`.

**When to revisit:** when a second module that defines technology facets is put forward; when the kernel's facet registry gains aspects as rows of their own; when the serialized-string rule's subject proves to be persisted data in general, which would move it to a module about persisted data.

## Options Considered

### A definer module with a core that assumes no facet in every module (chosen)

**Advantages**

- A group whose work differs from one condition still selects the whole module and receives only what holds for it.
- Every facet is defined once; every conditional statement keeps its identifier.

**Disadvantages**

- One more module to require, and statements now live in two places per module (core and parts).

### Conditions written into each module's text, scoped by words

**Advantages**

- One file per record.

**Disadvantages**

- Every group receives every conditional statement and must judge each one; no tool can tell which apply.

### A module per condition (a JSON module, an EventBridge events module)

**Advantages**

- No facet mechanism needed.

**Disadvantages**

- Each would restate or depend on the core it varies, and a group combining two conditions would need a module per combination.

## Consequences

- `http-apis`, `events-and-messaging`, `dynamodb-item-design` and `lambda-functions` require `technology-facets`.
- A bundle for a serverless AWS service selects these modules with `payload-format-json`, `api-front-door-aws-api-gateway`, `handler-host-aws-lambda` and `event-transport-eventbridge`; `datastore-dynamodb` and `handler-host-aws-lambda` also come in with the modules that assert them.
- A later condition (another payload format, another datastore) adds a row here and parts where modules need them.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
