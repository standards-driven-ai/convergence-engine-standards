---
backlog_item_uuid: bff376ff-1398-4108-baa3-6ac96b21d4b1
backlog_item_slug: use-case-source-types-for-briefs-scope-documents-and-regulations
title: "Use-case source types for a brief, a scope document held elsewhere and an outside regulation"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-09
discovered_by: "A use-case session routed by a steward, 2026-12-09"
trigger: "The kernel's backlog:source-records defines its source forms, or the next use case cites a source none of the three types fits"
concerns: [vocabulary, sourcing]
related_records:
  - {record_kind: decision, record_uuid: c937f7f4-05e4-4613-b5a2-db561bc52894, record_title: "A use case starts from the website's format, with deferrals that say what reopens them, a source on every statement, a part for constraints, and forms a program can check"}
related_paths: [standard-modules/result-kind/use-case/definition.md]
---

# Use-case source types for a brief, a scope document held elsewhere and an outside regulation

## What

The `use-case` definition (`standard-modules/result-kind/use-case/definition.md` § Sources, version 0.1.0) allows three source types: `request`, `supplied-result` and `ruling`. The first use cases written under it cited three sources that fit none of them cleanly:

- **A brief:** a product brief of suggestions and preferences, not a request for one use case and not a ruling.
- **A settled-scope document held elsewhere:** a list of what is known and what is open, kept by the product's owners outside the workspace.
- **An outside regulation:** a published rule set from an external body that the product must follow.

The session typed the brief as a `request` and the other two as `ruling`.

## Why It Matters

A wrong type misstates how far a source may be relied on: a regulation is not a member's ruling, and a brief's suggestions are not a request the member made. Sessions also type the same kind of source differently, and no check judges the type: `USE_CASE_SOURCES` confirms only that it is one of the three, and `USE_CASE_SOURCE_SUPPORTS` asks only whether the source says what the statement says, so a mistyped source passes both.

## Context to Resume

- **Routed here** by the steward from the Software Product engine, which recorded the gap as its backlog item `source-types-beyond-request-supplied-result-and-ruling`, `backlog_item_uuid` `4893012b-95d9-4f27-9ea8-11df8b0e90c4` (`backlog/source-types-beyond-request-supplied-result-and-ruling.md` in `software-product-convergence-engine`, proposed in its pull request 6, "Record the intake gaps from the first routed use cases", https://github.com/standards-driven-ai/software-product-convergence-engine/pull/6, an open draft when read on 2026-12-15). The source types are this module's vocabulary, so the change is made here; that engine tracks the dependency. Once that request merges, the item is cited at the merged commit (the kernel's `guideline:versioning` § Citations, rule 2).
- **Depends on the kernel's `backlog:source-records`** (§ What, items 1 and 6: what a source is as stored, and how far it may be relied on). The use-case source type says what role the source plays for the use case. The two should be defined together so neither restates the other.
- **Defined target:** § Sources covers at least a brief or other member-supplied guidance, a document of settled scope held elsewhere, and an external regulation or standard, each with what it is and is not, how far a statement may rest on it, its locator forms and an invented example; or a ruling that these fit an existing type, with the rule for telling them apart written into the definition. Either way, behind a Decision of this module, and the definition's version moves as § Versioning This Definition and `decision:2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned` require.
- **Known gap meanwhile:** such a source cannot be typed correctly. A statement that rests only on it becomes an open question for the member, and a session that must type the source to proceed records the choice as an Assumption (the kernel's `guideline:assumptions-objections-and-waivers` § Assumptions).

## Intended Shape

A revision of the definition's § Sources, with its Decision. Its release waits on the gate in § Versioning This Definition: no second version is released until results pin their kind's version. The engines that cite the definition then pin it.
