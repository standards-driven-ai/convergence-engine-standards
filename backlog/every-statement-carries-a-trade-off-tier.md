---
backlog_item_uuid: 94fc3ecb-0655-41ad-9d5f-54583aa0a8a1
backlog_item_slug: every-statement-carries-a-trade-off-tier
title: "Every statement of these standards carries a trade-off tier"
record_schema_version: 1
scope: repository
backlog_item_status: open
categories: [gap]
discovered_on: 2026-12-31
discovered_by: "The kernel's worked test of the Assumptions lock, 2026-12-31"
trigger: "An agent asks about an overturn that a statement in no tier would have settled, or the owners take up tiering"
concerns: [standards-packages]
related_records:
  - {record_kind: decision, record_uuid: 4b392d66-dfef-4246-8bf0-02d345db0021, record_title: "Official standards shared between engines live in one open-source repository"}
---

# Every statement of these standards carries a trade-off tier

## What

Many guidelines here place no statement in a tier of the kernel's `registry:trade-off-tiers`; the HTTP APIs module's endpoint guideline places none. Under the kernel's Assumptions lock, an agent may overturn an Assumption and tell, rather than ask, only on a statement that is a fixed guarantee or a firm quality (the kernel's Decision on the lock, rule 11: convergence-engine-kernel `decisions/2026/12/2026-12-28-a-live-assumption-is-locked-and-overturning-it-is-asked.md`), so a statement in no tier always leads to an ask.

## Why It Matters

Each untiered statement costs the member an ask that a tier would have spared where the facts give one answer. A tier also tells every reader how firm a statement is, beyond the lock's use of it.

## Context to Resume

- The lock's worked test of 2026-12-31 found `http-apis#put-for-bounded-slots` untiered, so it asks even where the recorded facts give exactly one answer (the same kernel Decision, § Rationale, its worked test).
- Considered and set aside: treating every statement of an untiered guideline as a fixed guarantee, which would let an agent tell on statements their authors never ranked.
- The tiers are this repository's owners' to assign, since its standards are theirs (`decision:2026-11-25-official-standards-live-in-one-open-source-repository`; `guideline:modules` § Where a Standard Lives), and the kernel only reads them (the lock Decision's rule 11). The item was first recorded in the kernel's backlog and moved here, where its owners are.
- Open: whether lint here should report a statement with no tier.

## Intended Shape

Each statement of these guidelines carries a tier, assigned by the owners through this repository's own Changes; a statement that is guidance only says so. The kernel changes nothing: the lock already reads the tier.
