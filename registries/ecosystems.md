---
registry_uuid: 73c6f38a-be23-4b3a-a535-93a66f78f926
registry_slug: ecosystems
title: "Ecosystems"
record_schema_version: 1
standing: draft
---

# Ecosystems

The sub-classification of the `technology` domain (`registry:domains`): the ecosystem, the body of products and conventions a module's core governs (a language, a framework, a platform). A module of the `technology` domain names the ecosystems its core is tied to in `classifications.ecosystem`; with exactly one it sits in `technology/{ecosystem}/`, with several or none in `technology/general/`. Only the core is judged: a conditional part never classifies its module. An ecosystem classifies and places a module and is never in force; a condition in force is a facet (`registry:facets`). An ecosystem carries its most specific value only: React depends on a language, and that dependence is a `requires` between modules, not a second ecosystem. Why the domain has a sub-classification: `decision:2026-12-08-lines-of-work-are-admitted-as-domains-one-at-a-time`; why it is the ecosystem: `decision:2026-12-08-aws-is-registered-as-an-ecosystem`.

| Ecosystem | Definition | Membership test |
| --- | --- | --- |
| `python` | The Python language, its standard library and its packaging and tooling | Does the standard state anything that holds only when the code is written in Python? |
| `typescript` | The TypeScript language, the JavaScript it compiles to, and its packaging and tooling | Does the standard state anything that holds only when the code is written in TypeScript or JavaScript? |
| `react` | The React user-interface library and the components, hooks and state built with it | Does the standard state anything that holds only when the interface is built with React? |
| `aws` | Amazon Web Services: its managed services (Lambda, API Gateway, DynamoDB, EventBridge, SQS, SNS, S3, Step Functions, CloudWatch and the others), its accounts and organizations, IAM, and the configuration and policy languages those services use | Does the standard state anything that holds only when the system runs on AWS? |
