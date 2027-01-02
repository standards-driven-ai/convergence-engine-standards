---
registry_uuid: 7dfe67e3-a606-43ca-8d90-f8c262447bc4
registry_slug: decisions
title: "Decision Registry"
record_schema_version: 1
standing: active
---

# Decision Registry

This repository's Decisions, in the kernel's Decision format (the kernel's `artifact-types/registry.md` § Decision). A Decision that would still bind if any one module were retired is about standards as a whole and lives in `decisions/` here, with `scope: repository`; a Decision that would fall with one module lives in that module's `decisions/`, with the module's slug as its `scope` (`decision:2026-12-08-decisions-about-standards-as-a-whole-live-at-the-root`). Every Decision is listed here. Create one with the kernel's `engine-record new decision --root <this repository> --slug … --title … --concern …`.

## About Standards as a Whole

| Decision | Title |
| --- | --- |
| `decision:2026-11-25-official-standards-live-in-one-open-source-repository` | Official standards shared between engines live in one open-source repository |
| `decision:2026-12-03-a-selectable-standard-is-a-module-marked-by-scope` | A selectable standard is a module marked by scope; a shared standard holds what every engine must read alike |
| `decision:2026-12-03-engines-name-slots-and-a-result-lists-its-standards` | Engines name slots and defaults; a project pins what it selects; a result lists its standards |
| `decision:2026-12-03-standards-are-classified-by-named-types-and-cross-overs-live-with-what-they-restrict` | Standards are classified by named types, a cross-over rule lives with the standard it restricts, and a module's directory follows a fixed order |
| `decision:2026-12-03-selectable-standards-in-engine-drafts-become-modules-before-merge` | Selectable standards in the engines' draft pull requests become modules before they merge |
| `decision:2026-12-03-general-layout-rules-come-out-of-the-language-guidance-before-release` | The general layout rules come out of the Python and TypeScript guidance before release |
| `decision:2026-12-03-a-path-is-never-an-identifier` | A path is never an identifier, and a module is retired, never deleted |
| `decision:2026-12-08-lines-of-work-are-admitted-as-domains-one-at-a-time` | Lines of work are admitted as domains one at a time; technology is the first, with stack as its sub-classification |
| `decision:2026-12-08-decisions-about-standards-as-a-whole-live-at-the-root` | Decisions about standards as a whole live at the repository's root; a Decision about one standard lives in its module |
| `decision:2026-12-08-principles-are-defined-once-and-named-by-what-rests-on-them` | Principles are defined once, in principles modules, and named by every standard and Decision that rests on them |
| `decision:2026-12-08-aws-is-registered-as-an-ecosystem` | The technology domain's sub-classification is the ecosystem, and AWS is registered as one |
| `decision:2026-12-09-a-principle-set-aside-is-named-in-the-kernels-principles-set-aside` | A principle set aside is named in the kernel's principles_set_aside |
| `decision:2026-12-09-a-cross-over-part-is-keyed-to-a-facet-instance` | A cross-over part is keyed to the facet instance under which its rule applies, never to a slot or a particular standard |

## In the `use-case` Module

`standard-modules/result-kind/use-case/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-11-29-a-use-case-starts-from-the-websites-format-with-two-improvements` | A use case starts from the website's format, with deferrals that say what reopens them, a source on every statement, a part for constraints, and forms a program can check |
| `decision:2026-12-03-the-definition-owns-every-check-run-on-the-file` | The definition owns every check that runs on the file; the producer keeps what only it can judge |
| `decision:2026-12-03-a-use-case-is-confirmed-under-confirm-use-case` | A use case comes into force when a member holding confirm-use-case marks it |
| `decision:2026-12-03-use-cases-are-sealed-and-the-definition-is-versioned` | A confirmed use case changes only by a new version, and the definition is versioned by what a conforming use case could fail |
| `decision:2026-12-06-a-question-that-changes-nothing-in-a-use-case-goes-to-the-backlog` | A use case carries only the questions that block it; one that changes nothing in it goes to the backlog |
| `decision:2026-12-09-a-use-case-names-its-product-and-is-superseded-never-versioned` | A use case names its product and may sit in its directory; a confirmed one is superseded, never versioned |

## In the `merge-proposal` Module

`standard-modules/result-kind/merge-proposal/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-09-the-merge-proposal-result-is-a-result-kind` | The merge-proposal result is a result kind, defined in a module every reader can select |

## In the `technical-design` Module

`standard-modules/result-kind/technical-design/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-09-a-technical-design-is-a-result-kind-whose-record-owns-its-folder` | A technical design is a result kind: one record, updated in place, owning the files in its folder |

## In the `naming-rules` Module

`standard-modules/general/naming-rules/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-11-24-naming-rules-are-a-default-standards-package` | Naming rules are a default standards package |

## In the `principles` Module

`standard-modules/general/principles/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-29-consistency-is-a-principle-of-its-own` | A term, field or rule means and applies the same everywhere, recorded as a principle of its own |

## In the `design-principles` Module

`standard-modules/technology/general/design-principles/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-08-validation-reports-every-failure-it-can-determine` | Validation keeps its fixed order and reports every failure it can determine in one response |

## In the `http-apis` Module

`standard-modules/technology/general/http-apis/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-08-http-endpoints-share-one-structure-envelope-and-error-vocabulary` | HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors |

## In the `events-and-messaging` Module

`standard-modules/technology/general/events-and-messaging/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling` | Events share a payload floor and named sources, and every consumer proves it handled an event |
| `decision:2027-01-01-an-event-type-has-one-meaning` | An event type has one meaning |

## In the `persisted-state` Module

`standard-modules/technology/general/persisted-state/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2027-01-01-general-rules-of-persisted-state-live-in-their-own-module` | The general rules of persisted state live in a module of their own, which the store and event modules cite |

## In the `dynamodb-item-design` Module

`standard-modules/technology/aws/dynamodb-item-design/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns` | DynamoDB item schemas are designed from their access patterns, with keys from one catalogue of shapes |
| `decision:2027-01-01-dynamodb-item-design-gives-the-rules-it-relied-on-a-home` | DynamoDB item design gives the rules it relied on a home of their own |

## In the `technology-facets` Module

`standard-modules/technology/general/technology-facets/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-09-facets-make-technology-standards-composable` | Technology standards keep a core that assumes no facet, and the facets they key conditional parts to are defined in one module |

## In the `lambda-functions` Module

`standard-modules/technology/aws/lambda-functions/decisions/`.

| Decision | Title |
| --- | --- |
| `decision:2026-12-09-lambda-functions-are-invoked-through-aliases` | Every invoker of a Lambda function invokes an alias, never a version |
