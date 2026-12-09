# The `merge-proposal` Result Kind

> **Draft.** The ruling it rests on is a Decision in this module's `decisions/` (§ Decisions Behind This Definition); a ratified Decision carries the mark, and none is in force until it reaches the default branch.

## Summary

A merge proposal is a proposal to merge a branch of code into a base branch, wherever it is hosted. A `merge-proposal` result is a reference to one merge proposal: the code stays in its repository, and the result points to the proposal and states what the code implements, what it was checked against, which checks were run on it with their outcomes, and the proposal's state. Every consumer can act on it without searching repositories.

## What It Is Not

- **Not the code.** The result names the code by repository, branch and commit; it carries none of it.
- **Not a host's own record.** A host's pull request, merge request or change proposal is a merge proposal, and the result describes any of them in the same fields (§ Hosts and Vendors).
- **Not a release.** Releasing what a merge proposal brings in belongs to whoever runs releases, and not every merge proposal is followed by one.
- **Not a merge.** The result states the proposal's state; producing it merges nothing.

## Who Makes and Uses It

- **Producers.** An engine that lists `merge-proposal` in its `produced_result_kinds`, for code implemented against a ratified design and for upkeep: a change made under a cited standard in force rather than against a design, such as a dependency update or a fix for drift from a standard. Supply by a person is not allowed (`module.yaml`, `supply_by_person_allowed`).
- **Consumers.** Operations reads it to know what will be, or has been, merged and which checks passed, before acting. The design side reads it to tie a gap or fault report to the implementation it concerns. Whoever reviews and merges reads it as the summary of what the proposal implements and against which standards. A steward may route it like any other result.
- **Checkers.** Anyone holding the result. Every check in § Checks runs on the result alone. The producer runs them before it hands a result over; a consumer that receives one assumes it passed them and does not run them again.

## The Result

A result is one YAML mapping in the shape below. It carries no record header: it is a reference, and the proposal it names identifies it.

### Shape

| Field | Sub-field | Holds | Always present |
| --- | --- | --- | --- |
| `repository` | `clone` | The repository's clone address | yes |
| | `workspace_reference` | The workspace's name for that repository | only where the workspace lists it |
| `proposal` | `id` | The host's identifier for the proposal (its number or id), as text | yes |
| | `address` | The proposal's web address | yes |
| `head` | `branch` | The head branch | yes |
| | `commit` | The one head commit the result describes, as a full commit hash | yes |
| `base` | `branch` | The base branch it would merge into | yes |
| | `commit` | The base commit it was checked against, as a full commit hash | yes |
| `implements` | | The work's basis, in exactly one of the two forms below | yes |
| `checked_against` | `kernel` | The kernel pin the producer states: its full commit, until the kernel is released by version (the kernel's `backlog:kernel-versioning`) | yes |
| | `standards` | Each standard module checked against, by its slug, mapped to its version, or to the full commit it is pinned at where it is selected by commit | yes; empty when none is selected |
| `checks` | `check` | One check run on the head commit, by name | yes, one entry per check, at least one |
| | `outcome` | `passed` or `failed` | yes |
| `state` | `status` | One of `draft`, `open`, `merged`, `closed` | yes |
| | `merge_commit` | The merge commit, as a full commit hash | only when `status` is `merged` |

No other field or sub-field appears. A full commit hash is the commit's whole hexadecimal name, 40 characters or 64, in lowercase; a version is `MAJOR.MINOR.PATCH`.

### `implements` for Design Work

| Sub-field | Holds | Always present |
| --- | --- | --- |
| `design_uuid` | The ratified technical design it builds against, by its UUID | yes |
| `read_at_commit` | The commit that design was read at, as a full commit hash: a merged commit on the first-parent line of the default branch of the repository that holds it, never a branch commit (the kernel's `guideline:versioning` § Citations) | yes |
| `fulfils` | The design's use cases or responsibilities it fulfils, by id | yes, at least one |

### `implements` for Upkeep

| Sub-field | Holds | Always present |
| --- | --- | --- |
| `standard` | The cited standard in force it is made under: its `reference` (`kind:slug`) and the `version` of the repository or standard module that holds it, or the full commit that module is pinned at where it is selected by commit | yes |
| `scope` | What it changes, in one line, such as a dependency update or a drift fix | yes |

### One Head Commit

- A result describes exactly one head commit, `head.commit`, and every check it lists was run on that commit. It never describes code it was not checked on.
- When new commits land on the head branch, the result is updated to the new head, with its checks run again on it.

### Hosts and Vendors

- A host's pull request, merge request or change proposal is a merge proposal. The kind's name is no host's term, so the result fits any host's unit of proposed code.
- No field name names a host's vendor. What a host calls its identifier goes in `proposal.id`, as text, and its web address in `proposal.address`; a host appears only in values, such as the clone address and the proposal's address.

## Checks

One family: rule-based checks, stated so a program implements them exactly, and built as a tool, `merge-proposal-check` (`checks/`, § Running the Rule-Based Checks). Each finding names the check and the field it is at, as a path such as `head.commit` or `checks[1].outcome` (counted from 0).

| Check | Fails when |
| --- | --- |
| `MERGE_PROPOSAL_FIELDS` | A field or sub-field marked always present is missing; a field or sub-field the shape does not name appears; a field that holds sub-fields is not a mapping; `checked_against.standards` is not a mapping; `checks` is not a list of at least one entry, or an entry is not a mapping of `check` and `outcome` |
| `MERGE_PROPOSAL_IMPLEMENTS` | `implements` is not a mapping; it holds neither form, sub-fields of both, or a sub-field of neither; a sub-field of its form is missing; `design_uuid` is not a UUID; `read_at_commit` is not a full commit hash; `fulfils` is not a list of at least one id; `standard` lacks `reference` or `version`, or holds anything else; `reference` is not `kind:slug`; `version` is neither a version nor a full commit hash; `scope` is not one line of text |
| `MERGE_PROPOSAL_VALUES` | A commit is not a full commit hash; `proposal.id`, a branch, `repository.clone`, `repository.workspace_reference` or a check's name is not text; `proposal.address` is not an `https://` or `http://` address; a standard module's slug is not words joined by hyphens, or its value is neither a version nor a full commit hash; a check's name repeats; an `outcome` is not `passed` or `failed`; `status` is not one of the four |
| `MERGE_PROPOSAL_STATE` | `status` is `merged` and `merge_commit` is missing; `merge_commit` is present and `status` is not `merged` |

Text means a string that is not empty. A check reports nothing about a field that another check has found missing or of the wrong form, so each defect is reported once.

### Running the Rule-Based Checks

`checks/` holds the tool, with its own tests: each conforming example produces no finding, the near miss exactly those in its `expected-findings.yaml`, and each check has positive and negative tests. From `standard-modules/result-kind/merge-proposal/checks/`:

```sh
uv run --frozen merge-proposal-check path/to/result.yaml
```

It takes one or more files, prints one finding per line, `{file}: {check} {field}: {reason}`, and exits 0 when there is no finding, 1 when there are findings, and 2 when a file cannot be read as one YAML mapping.

`engine-lint` does not run these checks. A result is a YAML document, and the kernel reads only Markdown records of a standard module's declared kinds and refuses a YAML kind a standard module declares, so this module declares no record kind and there are no records of it for a check provider to be handed (the kernel's `artifact-types/registry.md` § Standard Module Manifest, Check providers).

### What These Checks Leave to the Producer

Whether each listed check was in fact run on `head.commit`; whether `implements.read_at_commit` meets the kernel's read-at rule (§ `implements` for Design Work); whether the result was updated when the head moved; whether `implements` names the right design or standard; and whether the proposal exists at its address with the state stated. Only the producer, which ran the checks and opened the proposal, can tell.

## Versioning This Definition

This definition's version is carried only by the module's release tag, `merge-proposal-{MAJOR.MINOR.PATCH}`; no file in the module holds it. A technical design carries no stored version: git holds its history, so a result names the design by its UUID and the merged commit it was read at, and semver is kept for interfaces and packages (the kernel's `decision:2026-12-03-git-holds-version-history-and-semver-is-for-interfaces-and-packages`; `guideline:versioning` § Citations).

| Change | Before 1.0.0 | From 1.0.0 |
| --- | --- | --- |
| One a conforming result could fail: a required field or sub-field added; a field renamed or removed; a value's form narrowed; a check tightened | Minor | Major |
| One no conforming result could fail: an optional field added; a value's form widened; a check loosened | Minor | Minor |
| Wording, examples or template guidance, with no field, value or check changed | Patch | Patch |

- Each release lists its changes and names every one a conforming result could fail.
- A result does not yet record the version of this definition it follows; the kernel's `backlog:stamp-result-kind-versions` holds that.
- Once the kernel is released by version, `checked_against.kernel` gives way to the kernel's version under a new key name: a change a conforming result could fail.

## Examples

- **Conforming:** `examples/conforming/pair-a-round.yaml`, design work, and `examples/conforming/update-a-date-library.yaml`, upkeep. Each passes every check.
- **Near miss:** `examples/near-miss/pair-a-round.yaml`, the design-work example with six defects. `examples/near-miss/expected-findings.yaml` lists the findings it must produce, and no others.

All three are about a fictional tournament-pairing application. The UUIDs, commits and addresses in them name nothing real.

## Decisions Behind This Definition

Each ruling-sized choice is a Decision in this module's `decisions/`, listed in the repository's `decisions/registry.md`: that the merge-proposal result is a result kind with this shape, defined here.

## Template

`templates/merge-proposal.template.yaml`, for a producer to fill in. Keep exactly one form of `implements`, fill each `{…}`, and delete the template's `#` lines.
