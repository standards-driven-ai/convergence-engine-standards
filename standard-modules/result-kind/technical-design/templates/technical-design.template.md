---
technical_design_uuid: {a version-4 UUID from the kernel's tool: engine-record mint-uuid standing}
technical_design_slug: {the system's name in words joined by hyphens, equal to the design's folder name}
title: "{Product}: Technical Design of the System"
product_slug: {the product's slug, equal to the directory under products/}
record_schema_version: 1
written_on: {YYYY-MM-DD}
made_under:
  - {engine_slug: {the engine that produced the design}, engine_uuid: {its UUID}, commit: {the merged commit it ran at}}
  - {module_slug: {a standard module the design applies}, module_uuid: {its UUID}, commit: {the full commit the lock pins it at, a merged commit}}
# Template guidance, never kept in a design: delete every line starting `#` here. Add a field below only when it applies.
# realized_use_cases: every use case the design realizes, each read at a commit (its own, or read_at_commit below)
#   - {record_kind: use_case, record_uuid: {UUID}, record_title: "{title}", read_at_commit: {full commit}}
# read_at_commit: {the merged commit every citation was read at, unless a citation names its own}
# owned_files: every other file in the design's folder, as a repository path
#   - products/{product_slug}/designs/{technical_design_slug}/{path inside the folder}
# supersedes:
#   - {record_kind: technical_design, record_uuid: {the UUID of the design this one replaces}, record_title: "{its title}"}
# related_records:
#   - {record_kind: {kind}, record_uuid: {UUID}, record_title: "{title}"}
---

# {Product}: Technical Design of the System

{One paragraph: what the system is, and the use cases it is built from. Optionally a table of the files the design owns, each by its path inside the folder and the part it serves.}

## 1. Inputs

{Each use case designed, by its UUID, with the acceptance criteria covered. With no use case yet (a product's first design, holding its stack): Not applicable: {why}.}

## 2. Responsibilities

{Each named kind of work, defined once and assigned to one layer. A part that does not apply holds one paragraph: Not applicable: {why it does not apply to this system}.}

## 3. Responsibility Inventory

{Each responsibility: its type and parameters, layer, what it takes and returns, typed errors, call edges and language-neutral id.}

## 4. Execution Order and Timing

{The order of effects, failure precedence across several effects, waiting, concurrency and background work.}

## 5. Where Managers Sit

{Transaction, error and retry handling, named on the use-case function that holds each.}

## 6. Data

{Record shapes, their owner, schema version, and what is derived rather than stored; an owned file named by its path in backticks, `item-schemas/{table}/{PATTERN}.md`.}

## 7. Contracts

{Every external contract, written contract first; an owned file named by its path in backticks, `contracts/{service}.v1.openapi.yaml`.}

## 8. Validation

{For each boundary, the rules in their fixed order and the typed error each failure raises.}

## 9. User Experience and Interface

{Screens and states, interaction, keyboard and focus, and how a supplied visual identity is realized; or Not applicable: {why}.}

## 10. Infrastructure

{The platform resources, how each is configured and how they connect, naming no infrastructure-as-code tool.}

## 11. Migration Plan

{The pattern, steps, order against deploys, invariants, verification and when to stop; or Not applicable: {why}.}

## 12. Test Specifications

{Language-neutral test cases with ids, each citing the criterion it proves; an owned file named by its path in backticks.}

## 13. Deferred Scope

{Each deferral the design adds, in the form below; with none, replace this part's body with None.}

### DS-1: {What is deferred}

- **Target:** {What it would do, precisely enough that nobody has to work it out again.}
- **Reopens when:** {The condition that brings it back.}
- **Gap meanwhile:** {What is missing until then.}

## 14. Open Questions

### Q-1: {A point the inputs and standards do not settle. With none, replace this part's body with None.}

- **Affects:** {the parts, by number, or the identifiers the answer could change}
- **Proposal:** {what the design does meanwhile, which implementation follows}
- **Settles it:** {who or what answers it}

## 15. System Context

{The actors and outside systems, and every interface that crosses the boundary, each pointing to its contract in part 7.}

## 16. Quality Targets

{Each quality as a measurable target, with how the design meets it and how it is measured.}

## 17. Capacity and Cost

{The expected load and growth, the resources it needs, and what drives the cost.}

## 18. Dependencies and Their Failures

{Each outside system, platform service and named package: what it is relied on for, how it fails, and what the system then does.}

## 19. Security and Privacy

{Trust boundaries, threats in each category of the named threat model and what answers each, who may do what, and each kind of personal data held.}

## 20. Observability

{Logs, metrics and traces with their fields, and the conditions that raise an alert.}

## 21. Rollout and Rollback

{The release order, how old and new versions coexist, any switch, and the condition and steps for rolling back.}

## 22. Design Choices

{Each significant choice the standards do not already make, with the alternatives weighed; or None.}

## 23. Risks and Accepted Debt

{Each known risk and each debt taken on knowingly, with what would retire it; or None.}

## 24. Glossary

{Each domain term the design uses, defined once.}

## 25. Stack

{For each layer: the choice, the inputs it rested on, the rule that produced it, the assumptions that must stay true, and the review at selection.}
