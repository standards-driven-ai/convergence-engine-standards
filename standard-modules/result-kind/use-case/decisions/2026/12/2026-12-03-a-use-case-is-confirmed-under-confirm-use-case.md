---
decision_uuid: 704040f5-633f-4896-8e53-21c1057cba66
decision_slug: 2026-12-03-a-use-case-is-confirmed-under-confirm-use-case
title: "A use case comes into force when a member holding confirm-use-case marks it"
record_schema_version: 1
scope: use-case
decided_on: 2026-12-03
concerns: [decision-records]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 3ffb5d9b-06a0-4e23-a55a-afc511061d7f, record_title: "Ratification is one mark, backed by a member's grant of a capability"}
  - {record_kind: decision, record_uuid: 23e42655-b1ef-4393-b86f-00c5767d0016, record_title: "Living records store a status named for its vocabulary; a sealed record's standing is computed"}
related_paths: [standard-modules/result-kind/use-case/definition.md, standard-modules/result-kind/use-case/record-kinds.yaml]
principles:
  - {record_kind: principle, record_uuid: bef23568-f832-4630-86f4-f58a1d3668a4, record_title: "Work Conforms to Standards"}
---

# A use case comes into force when a member holding confirm-use-case marks it

## Challenge Statement

A use case is the basis for building new behaviour, so it must be clear when one is in force. The kernel's sealed records come into force by one mark, made under a capability the kind's declaration names (`signed_by`). The use-case kind needed a capability, and Software Product had recorded the confirming role as an open gap.

## Decision

A use case comes into force by the kernel's `ratified` mark, made by a member holding the capability `confirm-use-case`, once it is on the default branch; it is put forward only when its checks pass and no open question blocks it, and who holds the capability is the group's to grant. The standard: `standard-modules/result-kind/use-case/definition.md` § Confirmation.

## Rationale

A verb-on-object capability fits the kernel's grants, and narrowing by `applies_within` lets a group grant it per engine or per result kind. Naming confirmation for the use case, rather than reusing `ratify-result`, lets a group grant the right to confirm use cases without the right to ratify every result.

**When to revisit:** when the kernel registers and grants capabilities, and a module's capability needs a home in that registry.

## Options Considered

### `confirm-use-case` (chosen)

**Advantages**

- Grants exactly the right to bring a use case into force.

**Disadvantages**

- A capability registered by a module, before the kernel defines how modules register them.

### The kernel's `ratify-result`, narrowed to the `use-case` result kind

**Advantages**

- No new capability.

**Disadvantages**

- Couples confirming use cases to ratifying results in general.

## Consequences

- `record-kinds.yaml` names `signed_by: confirm-use-case`.
- How the capability is registered waits on the kernel's grants work (`backlog:module-packaging`).

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
