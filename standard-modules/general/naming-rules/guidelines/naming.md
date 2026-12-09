---
guideline_uuid: f94257bb-f645-4d3b-bddb-30afdee623de
guideline_slug: naming
title: "Naming"
record_schema_version: 1
standing: draft
principles:
  - {record_kind: principle, record_uuid: 05198d04-9a62-48f7-9a6c-763a2ae70ead, record_title: "Names Describe Themselves"}
related_records:
  - {record_kind: decision, record_uuid: 7444230f-65b7-41fb-8a70-2b24a51fc777, record_title: "Naming rules are a default standards package"}
---

# Naming

The rules every name meets when an engine or a standard creates it: record kinds, identifiers, files, directories, registry values, configuration keys, data fields, commands, programs and terms of art. A session reads it before it introduces a name. It does not govern a person's own content, whose wording is theirs, and it does not restate the forms the kernel's tooling checks in every engine (the record header, identity fields, date and time suffixes, citation forms: the kernel's `artifact-types/registry.md` § The Record Header). How a name that others will read is chosen, and how hard a pass runs, is `guideline:choosing-a-name`.

Each statement carries a permanent identifier, written `naming-rules#{words}`, never renamed or reused; another module cites a statement only by it.

## The Self-Description Test

- `naming-rules#self-description` A name passes when a reader who has never seen it can say what it names, without asking anyone and without a glossary. If explaining a name takes a conversation, choose another name, however sound the concept behind it. A misleading name is renamed, never explained.

## Check the Established Meaning First

- `naming-rules#established-meaning` Before adopting a term, check what it already means in the field it comes from, at a source that owns that meaning, and record the source and the date read. Use the established term when its meaning fits the concept exactly. When it means something narrower, broader or different, choose a precise term of its own instead of stretching it. For example, "job profile" is an established term for the description of a role, so it would mislead as the name for a person's composed presentation; "career profile" says what the thing is.

## Name the Concept, Not Today's Instance

- `naming-rules#concept-not-instance` Give a concept a name that reaches as far as the concept does. A name tied to one activity, one platform or one mechanism dates as soon as the concept extends. Name the specific instance only where the thing really is specific: a procedure written only for one platform says so in its name.

## Spell Out What Aids Understanding

- `naming-rules#spell-out` Prefer the full words when they add understanding (`publication-plan`, not `pub-plan`). Verbosity that adds nothing is noise, which the next rule trims.

## Don't Repeat the Namespace

- `naming-rules#namespace` A name lives inside a namespace: a directory, a cited-kind prefix, a parent key. Drop the segments the namespace already supplies (`guidelines/naming.md`, not `guidelines/guideline-naming.md`); keep the segments the name needs to be unambiguous inside it. A data field keeps its entity qualifier even inside a record of that entity (`naming-rules#entity-qualified`).

## Names State What Is

- `naming-rules#state-what-is` Names and keys state facts, not instructions: `supported_formats`, not `export_formats`; `surfaces` lists where wording is approved, not `publish_to`. A key that sounds like a command misstates its authority.
- `naming-rules#no-baked-role` A name for a broad concept does not carry one role or mechanism that only some cases have (`is_suspended`, not `is_admin_suspended`).

## Group Related Keys Under a Parent

- `naming-rules#group-under-parent` Related settings or fields sit under one parent key that names the shared concept (`publication.policies`, `publication.default_policy`), rather than as prefixed siblings.

## Data Names

A data name is the name of a value that is stored, sent or logged: a field in a record, a column, a key in a message, a parameter of an interface.

- `naming-rules#one-name-system-wide` A data field keeps one name everywhere it travels: variables, files, stores, indexes, a warehouse, an interface. Renaming a field across distributed systems is costly, so the name is settled when the field is first named.
- `naming-rules#entity-qualified` A data name is qualified by what it holds (`order_uuid`, `decision_slug`, `fact_status`), never a bare `id`, `name` or `status`. Two fields share a name only when they hold the same kind of value; a field that holds values of several kinds takes a wider name of its own (`record_kind`, `record_ref`).
- `naming-rules#identifier-suffixes` The suffix of an identifier names the kind of identifier, from a closed list: `_uuid`, `_number`, `_code`, `_slug`, `_ref`. `_id` is not on the list. Adding a suffix to the list is a reviewed change to this guideline.
- `naming-rules#role-prefix` A role prefix is allowed, and the base name stays whole: `source_order_uuid`, `target_order_uuid`.
- `naming-rules#nested-maps-to-flat` A nested key maps to one flat name: `order.uuid` in a nested document is `order_uuid` in a flat store. Grouping settings under a parent key still holds (`naming-rules#group-under-parent`).
- `naming-rules#data-name-level` A data name is at least `shared`, never `local` (`guideline:choosing-a-name` § Levels). The test for `local`: does the value leave the function? If it is stored, sent or logged, it is not `local`. Whenever a change names a new kind of thing, the change states the level of each new name and review confirms it.

## Forms by Kind of Name

- `naming-rules#kebab-case` Slugs, files and directories are lowercase kebab-case.
- `naming-rules#configuration-keys` Configuration keys are lowercase snake_case, grouped by parent.
- `naming-rules#vocabulary-values` Vocabulary values are lowercase kebab-case, each owned by one registry.
- `naming-rules#check-ids` Check identifiers are UPPER_SNAKE_CASE.
- `naming-rules#commands-verb-first` Subcommands, tasks and context recipes are named verb first, in lowercase kebab-case, for the action they perform (`write-context`, `run-sql`, `review-model-pin`). A task that only forwards its arguments to one program is named for that program.
- `naming-rules#programs-by-capability` A program is named for the capability it provides (`engine-review`). It has subcommands for different kinds of work, and arguments for changing how one kind of work is done; it has subcommands only when it does several kinds of work, and keeps no default subcommand when one is added.
- `naming-rules#program-prefix` A program every engine ships unchanged is named `engine-…`. A program only one engine ships takes that engine's slug. A family word follows the prefix where several programs serve one family of work.
- `naming-rules#engine-repository` An engine's repository is named `{engine_slug}_convergence-engine`: the engine's slug, then an underscore separating it from the kind of system it is. Its README and `CLAUDE.md` take that name as their H1.

## Agents

- `naming-rules#agents-by-engine` An agent is named for the engine whose standards it runs under: a writing agent, a chef agent. Where its task matters, it is named with the task: a writing agent running disclosure review. Agents are never members and never parties.

## New Terms of Art

- `naming-rules#new-terms` Avoid introducing a term the repository does not already use. When one is unavoidable, define it where it first appears and add it to the repository's terms registry in the same change.

## Examples in These Rules

- `naming-rules#brand-examples` An example about the Standards-Driven AI brand may appear in an engine's or this repository's rules. Any other brand example, and any example that identifies a person, goes to a personal workspace, never into an engine or standards repository.

## When Conforming Would Mean Changing This Guideline

- `naming-rules#raise-do-not-work-around` Raise it with whoever ratifies this module's Decisions at once; never work around a naming rule.
