---
backlog_item_uuid: a2aba7e0-bd87-46b9-a3ca-b2a7704a022a
backlog_item_slug: design-system-standard-module
title: "A standalone design-system standard module"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-15
discovered_by: "The maintainer's request, routed by the steward, 2026-12-15"
trigger: "The next app design that defines a design system, or a second app that shares one"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: bb71f465-c833-4208-9be4-5afe76841309, record_title: "A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike"}
---

# A standalone design-system standard module

## What

A standard module, selected on its own, that guides creating an app's design system: its tokens (colour, type, spacing, motion), its components and their states, and the rules for using them. Where the app has brand guidelines, the design system follows them and cites them. A design system shared by several apps is an artifact of its own, kept and versioned apart from any one app's design, which each app's design cites.

## Why It Matters

Without a module, each design invents the shape of its design system, and a reviewer has no standard to check one against. A design system meant for several apps, kept inside one app's design, is copied into the others and drifts.

## Context to Resume

- **Requested by the maintainer** (2026-12-15), in steward request `01a27cc1-6a21-72aa-b14b-cdf3a0253245`.
- **Nothing here covers it yet.** Searched `standard-modules/`, `backlog/`, `guidelines/`, `decisions/` and `registries/` for "design system" and "brand guideline" on 2026-12-15: no match.
- **Placement is open.** `decision:2026-12-03-a-selectable-standard-is-a-module-marked-by-scope` makes a selectable standard a module. Where a module that only guides creating a design system sits, and in which domain, follows `guideline:classification-and-placement` § Directories, rule 2, and the membership test in `registry:domains`; designers outside software may select it too, which could call for a domain admitted by a root Decision (§ Domains). A shared design system as an artifact of its own may instead need a result kind, with its own record kind and checks, as `standard-modules/result-kind/` holds for other results. The Decision for this module rules which, or splits it into the two.
- **Brand guidelines are an input, not a part.** The module says how a design system cites them and what it does where an app has none; it does not define brand guidelines.
- **Defined target:** the module, behind its Decision, with a guideline for creating an app's design system from its inputs (brand guidelines where present); a definition of a shared design system as its own artifact: its home, how it is versioned, and how an app's design cites it at a version; a template; and checks with negative tests.
- **Known gap meanwhile:** each app's design defines its design system its own way, and a design system shared by several apps has no home of its own, so a design that needs one states where it keeps it and records that choice as an Assumption (the kernel's `guideline:assumptions-objections-and-waivers` § Assumptions).

## Intended Shape

One module under `standard-modules/` (or a guidance module and a result-kind module, if the Decision splits them), each with its Decision, its definition or guideline, a template and rule-based checks.
