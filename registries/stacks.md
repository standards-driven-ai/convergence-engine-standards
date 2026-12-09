---
registry_uuid: 73c6f38a-be23-4b3a-a535-93a66f78f926
registry_slug: stacks
title: "Stacks"
record_schema_version: 1
standing: active
---

# Stacks

The sub-classification of the `technology` domain (`registry:domains`): the language, framework or platform a standard is tied to. A module of the `technology` domain names the stacks it is tied to in `classifications.stack`; with exactly one it sits in `technology/{stack}/`, with several or none in `technology/general/`. A stack carries its most specific value only: React depends on a language, and that dependence is a `requires` between modules, not a second stack. Why the domain's sub-classification is `stack`: `decision:2026-12-08-lines-of-work-are-admitted-as-domains-one-at-a-time`.

| Stack | Definition | Membership test |
| --- | --- | --- |
| `python` | The Python language, its standard library and its packaging and tooling | Does the standard state anything that holds only when the code is written in Python? |
| `typescript` | The TypeScript language, the JavaScript it compiles to, and its packaging and tooling | Does the standard state anything that holds only when the code is written in TypeScript or JavaScript? |
| `react` | The React user-interface library and the components, hooks and state built with it | Does the standard state anything that holds only when the interface is built with React? |
