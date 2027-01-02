# convergence-engine-standards

The official standards shared between convergence engines: what several engines adopt, as distinct from what every engine needs unchanged, which is the kernel's (`convergence-engine-kernel`, `guideline:repository-routing`). Engines select these standards and pin them at a version. No personal data belongs here.

A ratified Decision carries a ratification mark, and none is in force until it reaches the default branch (the kernel's `guideline:members-and-grants` § Ratifying a Record; `decision:2026-11-26-status-fields-are-named-per-vocabulary`).

## Modules

A standard module (module, for short) is a versioned bundle of standards with the guardrails, templates, programs and examples that go with them, and a manifest (the kernel's `registries/terms.md`, `module`). Its version is carried only by its release tag, `{module_slug}-{MAJOR.MINOR.PATCH}`. Each module lives in a directory named for its slug under `standard-modules/`, placed by the first line that fits (`guideline:classification-and-placement` § Directories): `result-kind/` for a module that defines a result kind; `{domain}/{ecosystem or general}/` for one tied to a line of work (`registries/domains.md`; today only `technology`, whose sub-classification is `registries/ecosystems.md`); `general/` for one that holds in every line of work.

| Module | Where | Defines |
| --- | --- | --- |
| [`use-case`](standard-modules/result-kind/use-case/definition.md) | `result-kind/` | The `use-case` result kind: what one actor needs to achieve with a product, how it behaves on the way, and how anyone can tell the behaviour is there |
| [`technical-design`](standard-modules/result-kind/technical-design/definition.md) | `result-kind/` | The `technical-design` result kind: the design of a product's system as a whole, precise enough that independent implementers build the same thing, with the files it owns |
| [`merge-proposal`](standard-modules/result-kind/merge-proposal/definition.md) | `result-kind/` | The `merge-proposal` result kind: a reference to one proposal to merge a branch of code into a base branch, wherever it is hosted, stating what it implements and what it was checked against |
| [`naming-rules`](standard-modules/general/naming-rules/guidelines/registry.md) | `general/` | How anything an engine or a standard creates is named, and how a name others will read is chosen; included by default when no other naming module is selected |
| [`principles`](standard-modules/general/principles/README.md) | `general/` | The principles that hold in every line of work, one record each |
| [`design-principles`](standard-modules/technology/general/design-principles/README.md) | `technology/general/` | The principles of designing and building software, one record each |
| [`http-apis`](standard-modules/technology/general/http-apis/README.md) | `technology/general/` | How a service's HTTP endpoints are structured and named, and the envelope, errors, status codes and write responses every endpoint shares |
| [`persisted-state`](standard-modules/technology/general/persisted-state/README.md) | `technology/general/` | The rules every persisted record, stored item, payload or generated file keeps, on any store: writes that cannot race, absence over sentinels, and, for stored data and messages, a schema version a reader checks |
| [`events-and-messaging`](standard-modules/technology/general/events-and-messaging/README.md) | `technology/general/` | How events published between services are named, what every payload carries, and how a consumer proves it has handled an event |
| [`dynamodb-item-design`](standard-modules/technology/aws/dynamodb-item-design/README.md) | `technology/aws/` | How DynamoDB item schemas are designed, specified and keyed, and the catalogue of sort-key shapes they choose from |
| [`lambda-functions`](standard-modules/technology/aws/lambda-functions/README.md) | `technology/aws/` | How AWS Lambda functions are invoked and released |
| [`technology-facets`](standard-modules/technology/general/technology-facets/README.md) | `technology/general/` | The facets of technology work that modules key conditional parts to, each defined once |

A principle is defined once, in a principles module, and named by every standard and Decision that rests on it (`guideline:principles`). A Decision about one module lives in that module's `decisions/`; one about standards as a whole lives in `decisions/` here; in both, under `{YYYY}/{MM}/` (`guideline:modules` § Where a Decision Lives).

## Guidelines About Standards as a Whole

The standards for how this repository's modules are held, classified, placed and cited live in `guidelines/` at the root, each backed by a root Decision; a module's own guidelines live in that module.

| Guideline | Title |
| --- | --- |
| [`guideline:modules`](guidelines/modules.md) | Modules, Slots and References |
| [`guideline:classification-and-placement`](guidelines/classification-and-placement.md) | Classification and Placement |
| [`guideline:principles`](guidelines/principles.md) | Principles |

A module that is made of guidelines, such as `naming-rules`, holds `module.yaml` and `guidelines/`, with its `registry.md`. A principles module holds `module.yaml`, `principles/` (one `principle` record each) and a navigation `README.md`. A module that defines a result kind holds:

| File | Holds |
| --- | --- |
| `module.yaml` | Its manifest, in the kernel's shape: identity, the result kind it defines, and what it provides (the kernel's `artifact-types/registry.md` § Module Manifest) |
| `definition.md` | The standard: summary, parts, checks and versioning |
| `record-kinds.yaml` | The record kind, as data, in the kernel's declaration format |
| `templates/` | The template a person fills in |
| `examples/` | One conforming example and one near miss, with the findings the near miss must produce, and any stored sources they cite |
| `checks/` | The rule-based checks as a tool, with its tests, and the adapter `engine-lint` runs where a repository lists the module's provider; where the definition has closed-question checks, their planners and conclusion, which the kernel's `engine-review closed-questions` runs |

A module whose result is not a Markdown record, such as `merge-proposal`, whose result is a YAML document, holds no `record-kinds.yaml`, and its `checks/` hold the rule-based checks as a tool alone (its `definition.md` § Running the Rule-Based Checks).

## Documentation index

| Need | Go to |
| --- | --- |
| How modules are held, classified, placed and cited | `guidelines/` |
| The use-case definition | `standard-modules/result-kind/use-case/definition.md` |
| The merge-proposal definition | `standard-modules/result-kind/merge-proposal/definition.md` |
| The naming rules | `standard-modules/general/naming-rules/guidelines/` |
| Checking a use case | `standard-modules/result-kind/use-case/checks/` (`use-case-check`) |
| The technical-design definition | `standard-modules/result-kind/technical-design/definition.md` |
| Checking a technical design | `standard-modules/result-kind/technical-design/checks/` (`technical-design-check`) |
| Checking a merge-proposal result | `standard-modules/result-kind/merge-proposal/checks/` (`merge-proposal-check`) |
| The principles standards rest on | `standard-modules/general/principles/`, `standard-modules/technology/general/design-principles/` |
| HTTP endpoint contracts | `standard-modules/technology/general/http-apis/` |
| Events between services | `standard-modules/technology/general/events-and-messaging/` |
| DynamoDB item schemas | `standard-modules/technology/aws/dynamodb-item-design/` |
| Lambda functions | `standard-modules/technology/aws/lambda-functions/` |
| The facets conditional parts are keyed to | `standard-modules/technology/general/technology-facets/` |
| Domains and ecosystems that place a module | `registries/domains.md`, `registries/ecosystems.md` |
| The rulings behind the standards, at the root and in each module | `decisions/registry.md` |
| Open items | `backlog/` |
| License | `REUSE.toml`, `LICENSE` |

## Contribution

In progress. Contributions are not open yet; the organization's [contributing guide](https://github.com/standards-driven-ai/.github/blob/main/CONTRIBUTING.md) says what is welcome now.

## License

Apache-2.0, declared for every file in `REUSE.toml`.
