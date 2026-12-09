---
decision_uuid: 92a7473d-e583-4b19-b988-61b98d05135f
decision_slug: 2026-12-03-general-layout-rules-come-out-of-the-language-guidance-before-release
title: "The general layout rules come out of the Python and TypeScript guidance before release"
record_schema_version: 1
scope: repository
decided_on: 2026-12-03
concerns: [standards-packages, documentation]
principles:
  - {record_kind: principle, record_uuid: 2b2ca66e-657c-465c-a12a-6513860300da, record_title: "Single Home per Fact"}
  - {record_kind: principle, record_uuid: 0a65e499-6850-40c0-8951-9321e22f6d17, record_title: "Share What Changes Together"}
ratified: {member_uuid: d34b098e-07cd-4331-9010-6bf509f0f0dc, capability: ratify-decision, ratified_on: 2026-12-08, stated_at: "2026-12-08T22:11:32Z"}
---

# The general layout rules come out of the Python and TypeScript guidance before release

## Challenge Statement

The Python and TypeScript guidance repeat the same layout rules in two syntaxes: the four folders, one public surface per use-case folder, imports pointing down, one home for vocabularies, and dependencies and the clock arriving as parameters. A third language would repeat them again, and the copies drift.

## Decision

- Before release, the general layout rules come out of the Python and TypeScript guidance into one general text beside the layered-functions standard, each rule numbered and marked by whether it needs the layers.
- It has two tiers: what every realization keeps (a stated mapping from each layer to a place; imports point down; one public surface) and the default folders, which a framework may replace with its own stated mapping.
- "Applies to" is declared in the text: the languages it has been shown to fit, and three questions a new language's author answers.
- A template for a new language module stays draft until a third, differently shaped language is filled in. That language is Rust.

## Rationale

Rules that hold in every language should be written once, and each language module should hold only its idioms. The Python and TypeScript guidance repeat five layout rules in two syntaxes; a third language would repeat them again, and every copy can drift. One general text removes the duplication and gives a new language a template rather than a copy. Doing it before release means the duplicated rules never ship; doing it after would cost about the same work, since the language standards are living files, and would make it the first item to cut if the release date were at risk, but the copies would ship and drift meanwhile.

Marking each rule by whether it needs the layers lets the two that stand alone be lifted out later. The two tiers keep what every realization must hold apart from default folders a framework may replace with its own stated mapping. Declaring "Applies to" in the text, with the languages it has been shown to fit and three questions a new language's author answers, makes its reach testable. A template written from two similar languages may not fit a differently shaped one, so it stays draft until a third has been filled in; Rust is a language the group intends to use and differs in shape from Python and TypeScript, so it is the test.

**When to revisit:** if filling in Rust shows the general text or the template does not fit a differently shaped language.

## Options Considered

### Pull them out before release (chosen)

One general text beside the layered-functions standard, with numbered rules, two tiers and a declared "Applies to", written before release.

**Advantages**

- One text from the first release; the duplicated rules never ship.
- A template for new languages, tested against a differently shaped language before it leaves draft.
- Rules that do not need the layers are marked, so they can be lifted out later.

**Disadvantages**

- Work before the launch date.
- Software Implementation's language guidance has to be rewritten to cite the general text.

### Pull them out after release

Ship the Python and TypeScript guidance as written and extract the general text later.

**Advantages**

- First to cut if the date is at risk, and costs about the same after release, since the language standards are living files.

**Disadvantages**

- The duplicated rules ship and may drift before they are merged.
- A third language added meanwhile would copy them again.

## Consequences

- Software Implementation's language guidance is rewritten to cite the general text.
- Rust is filled in against the template before the template leaves draft.

## Authors and Contributors

- **Authors:** `d34b098e-07cd-4331-9010-6bf509f0f0dc`
