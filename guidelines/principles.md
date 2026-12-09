---
guideline_uuid: 57172b03-6cb2-46bb-8741-b5fe98cc42e5
guideline_slug: principles
title: "Principles"
record_schema_version: 1
standing: active
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
related_records:
  - {record_kind: decision, record_uuid: 41ea393c-52c3-4ba0-8d93-40a3d38a3b58, record_title: "Principles are defined once, in principles modules, and named by every standard and Decision that rests on them"}
  - {record_kind: decision, record_uuid: 42a03b14-a7ac-424f-8e6b-30078006ea6c, record_title: "A principle set aside is named in the kernel's principles_set_aside"}
---

# Principles

How a principle is recorded, where it lives, how standards and Decisions name it, and how tensions between principles are declared. Read it before adding a principle, citing one, or setting one aside.

## A Principle and Its Home

- **One record per principle.** A principle is a `principle` record (the kernel's kind): a title, one statement of what is valued, and its reason; it holds no procedure.
- **Its home is a principles module from the start:** `standard-modules/general/principles/` when it holds in every line of work, or its domain's principles module (`standard-modules/technology/general/design-principles/` for `technology`). A standard's own module never holds a principle record, so no principle ever has to move. An engine's principles about its own conduct that no selectable standard uses stay in the engine's repository.
- **A principles module requires nothing but a broader principles module.** A standard that names a principle requires that principles module directly.

## Naming the Principles Something Rests On

- **Each part of a standard (rule, guideline, pattern) and each Decision names the principles it rests on**, in `principles`, by the kernel's reference object (kind, UUID and title).
- A sentence that restates a principle is replaced by the reference.
- In this repository, a Decision names at least one principle (lint, with `decisions_require_principles` in `.engine-lint.yaml`).

## Adding a Principle

- **A principle is added only after a closed question** asked against each existing one: is this the same value in other words?
- One principle slug twice in one lock is refused.
- When a principle is added, a second closed question is asked against each existing one: can following this ever require breaking that?

## Tensions

- **Tensions are declared once, between two principles.** A tension is one `tension` record naming both principles, kept in the narrowest principles module that holds or requires both.
- It states the posture it turns on and which principle leads under each of its states; one with no posture stays a warning until a Decision in the selecting repository settles it.
- An exception, a waiver or a Decision that sets a principle aside names it in the kernel's `principles_set_aside`, and lint lists each such pair that has no tension record (`TENSION_UNDECLARED`; the kernel's `guideline:writing-records` § Principles).
