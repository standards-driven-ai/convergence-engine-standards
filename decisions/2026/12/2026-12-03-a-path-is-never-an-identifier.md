---
decision_uuid: 2f995835-9ad9-41a6-8b36-32f860b8ebe5
decision_slug: 2026-12-03-a-path-is-never-an-identifier
title: "A path is never an identifier, and a module is retired, never deleted"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [repository-structure, sourcing]
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
related_records:
  - {record_kind: decision, record_uuid: 7770cf16-e606-4987-8061-c3ab944db44e, record_title: "Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order"}
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
---

# A path is never an identifier, and a module is retired, never deleted

## Challenge Statement

Directories split as they grow, so a module's path changes over time. Any reference that stores a path, across repositories or in a pin, then points nowhere, and a test of a regrouping left a broken link behind. A module that is deleted leaves every workspace that selected it with "not found" and no reason.

## Decision

A module's identity is its UUID and slug, which never change; its path is only where it sits at one commit. References therefore carry the UUID and slug, and a stored path is trusted only beside the commit it was read at. Moving a pin finds every selected module again by slug and fails loudly when one is missing. A module that is no longer wanted is retired in place, naming its successor, rather than deleted, and no ledger of moves is kept because git already records each rename. The standard: `guideline:modules` § Paths and Identity.

## Rationale

Directories in this repository will split and regroup as it grows, so anything that identifies a module by where it sits will eventually point nowhere; a test of a regrouping already left a broken link behind. Identity therefore lives in what never changes, the UUID and the slug, and a path is treated as true only at the commit it was read at. With that, a regrouping is a rename that breaks no reference. The one step that could still lose a module silently, moving a pin to a commit where a module sits elsewhere, re-resolves every selected module by slug and fails loudly instead. Finding modules by walking for `module.yaml` keeps depth out of every contract, so the repository and the engines need not share one tree shape.

A ledger of moves would let old paths resolve, but it is one more file to keep in step and duplicates what git already records about a rename, while the UUID already answers which module is meant. Deleting a module would keep the tree tidy, but a workspace that selected it would get "not found" with no reason; retiring it in place, with its successor named, gives that workspace a reason and a way forward at the cost of retired modules staying in the tree.

**When to revisit:** if a consumer must locate modules without git, or if re-resolving by slug proves too slow at scale.

## Options Considered

### Paths never identify; retire in place (chosen)

Identity lives only in what never changes. A reference to a module carries its UUID and slug, never its path, and a path recorded anywhere is read as true only at the commit it was read at. A module is whatever directory holds a `module.yaml`, so regrouping directories is a rename that breaks no reference. Moving a pin re-resolves every selected module by slug and stops with an error when one cannot be found. A module is never deleted: it is retired where it sits, and its manifest names what replaces it.

**Advantages**

- Regrouping is harmless: a move is a rename that breaks no reference.
- The one step that could lose a module silently, a pin move, fails loudly instead.
- Depth is in no contract, so the tree can deepen as it grows.
- A workspace whose module was retired gets a reason and a successor, not "not found".

**Disadvantages**

- Retired modules stay in the tree.
- Until a program re-resolves on a pin move, it is a written step someone must follow.

### A ledger of moves

A committed file maps each old path to the new one.

**Advantages**

- Old paths resolve.

**Disadvantages**

- One more file to keep in step, duplicating what git records about a rename.
- It answers moves only; a removed module would still leave a workspace with "not found".

### Delete modules no longer wanted

A module that is replaced or abandoned is removed from the tree.

**Advantages**

- The tree holds only current modules.

**Disadvantages**

- A workspace that selected the module gets "not found" and no reason, and nothing names what replaces it.

## Consequences

- The kernel's pin-update procedure gains the re-resolve step.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
