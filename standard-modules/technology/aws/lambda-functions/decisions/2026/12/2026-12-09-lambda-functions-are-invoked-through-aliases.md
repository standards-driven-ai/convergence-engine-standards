---
decision_uuid: b8ad84e8-4f2f-4d4e-9de2-b7bf094166e1
decision_slug: 2026-12-09-lambda-functions-are-invoked-through-aliases
title: "Every invoker of a Lambda function invokes an alias, never a version"
record_schema_version: 1
scope: lambda-functions
decided_on: 2026-12-09
concerns: [standards-packages, vocabulary]
principles:
  - {record_kind: principle, record_uuid: bddd75fe-4982-4723-9b22-ca1ff81b193a, record_title: "Correct Design Over Shortcuts"}
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-09, stated_at: "2026-12-09T16:16:50Z"}
related_records:
  - {record_kind: decision, record_uuid: fe474dff-66f6-48c4-a6ba-d0650e8f0368, record_title: "The technology domain's sub-classification is the ecosystem, and AWS is registered as one"}
  - {record_kind: decision, record_uuid: df847286-65f2-4dd6-a712-08a1250dc7d0, record_title: "Technology standards keep a core that assumes no facet, and the facets they key conditional parts to are defined in one module"}
related_paths: [standard-modules/technology/aws/lambda-functions]
---

# Every invoker of a Lambda function invokes an alias, never a version

## Challenge Statement

A function invoked by its published version, or by its unpublished latest code, can only be released by changing every invoker: each front door, event rule and queue that names it. A release then lands invoker by invoker, traffic splits between old and new code without anyone choosing it, and a staged rollout cannot be expressed at all. The rule that prevents this could be stated in the RESTful contract standards, where a front door meets a function, but it holds whatever invokes the function and whether or not that module is selected: it is a rule about the Lambda service, so a standard module of the `aws` ecosystem must hold it, and the `http-apis` core must assume no host.

## Decision

- **The `lambda-functions` module holds the rules for invoking and releasing AWS Lambda functions,** in the `aws` ecosystem (`decision:2026-12-08-aws-is-registered-as-an-ecosystem`). Selecting it puts the `handler-host-aws-lambda` facet in force.
- **Every invoker invokes an alias** (`lambda-functions#invoke-through-alias`): a front door, an event rule, a queue or another service names a function alias, never a published version or the unpublished latest code. A release moves the alias.

## Rationale

An alias is the one name every invoker shares, so moving it changes what all of them run in one step, and Lambda's weighted aliases let that step be staged. Naming a version in each invoker spreads one fact (which code is live) across every invoker, which is the drift the principles forbid; naming the latest code removes the release step altogether.

The rule binds whenever handlers run on Lambda, whatever else is selected: by the placement test of the kernel's `guideline:standard-modules` § Facets, a statement that would still bind with `http-apis` left out belongs to the module governing the facet's product, not in a conditional part of another module. Stating it for every invoker, not only an API front door, follows from the same reasoning: the reason holds for each.

**When to revisit:** when Lambda gains a release mechanism that does not rest on aliases, or when a group runs functions that are never released twice.

## Options Considered

### An `aws`-ecosystem module for Lambda, holding the rule for every invoker (chosen)

**Advantages**

- One home for a rule about the Lambda service; selecting it is the same act as saying handlers run on Lambda.
- The `http-apis` core assumes no host.

**Disadvantages**

- A module with one guideline until more Lambda rules are adopted.

### A conditional part of `http-apis` for `handler-host-aws-lambda`

**Advantages**

- No new module.

**Disadvantages**

- The rule would bind only where `http-apis` is selected, though it holds for event rules and queues too.

### Leave the rule in the `http-apis` core

**Advantages**

- No move.

**Disadvantages**

- The core would assume a host, against the rule that a core assumes no facet.

## Consequences

- A front door, event rule or queue wired to a function names an alias.
- Further rules about Lambda (cold starts, concurrency limits, packaging) belong in this module when they are adopted.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
