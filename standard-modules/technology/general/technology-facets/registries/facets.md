---
registry_uuid: db954222-c2a6-4b8c-b87a-6e483cf81b0a
registry_slug: facets
title: "Facets"
record_schema_version: 1
standing: active
governed_by:
  - {record_kind: decision, record_uuid: df847286-65f2-4dd6-a712-08a1250dc7d0, record_title: "Technology standards keep a core that assumes no facet, and the facets they key conditional parts to are defined in one module"}
---

# Facets

The facets of technology work that standard modules key conditional parts to, each defined once (the kernel's `decision:2026-12-09-facets-make-standard-modules-composable`; here: `decision:2026-12-09-facets-make-technology-standards-composable`). What a facet in force means, how a conditional statement binds and how a slug is formed are the kernel's `guideline:standard-modules` § Facets; here a slug's aspect is the part before its value (`payload-format`, `api-front-door`, `handler-host`, `datastore`, `event-transport`, `paging-style`), and the value names the vendor's product where the aspect alone does not.

| Facet | Definition | Membership test |
| --- | --- | --- |
| `payload-format-json` | Request and response bodies, and event payloads, are serialized as JSON | Is this body or payload JSON? |
| `api-front-door-aws-api-gateway` | Requests reach a service's handlers through Amazon API Gateway | Does an API Gateway stage route this request to its handler? |
| `handler-host-aws-lambda` | Handlers run as AWS Lambda functions | Does this handler run as a Lambda function? |
| `datastore-dynamodb` | Items are persisted in Amazon DynamoDB tables | Does this component read or write a DynamoDB table? |
| `event-transport-eventbridge` | Events between services travel on an Amazon EventBridge bus | Is this event published to, or delivered from, an EventBridge bus? |
| `paging-style-cursor` | A collection is read page by page through an opaque cursor the service issues with each page | Does this endpoint page by a cursor it issued? |
| `paging-style-limit-offset` | A collection is read page by page by a page size and a count of items to skip | Does this endpoint page by `limit` and `offset`? |
