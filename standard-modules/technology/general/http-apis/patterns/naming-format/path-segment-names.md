---
pattern_uuid: 8e724409-eee1-4353-a13b-403356a0f543
pattern_slug: path-segment-names
title: "HTTP Path Segment Names"
record_schema_version: 1
scope: http-apis
standing: active
pattern_type: naming-format
related_records:
  - {record_kind: decision, record_uuid: 80cf800f-b4f2-4161-b0be-02518cc094bb, record_title: "HTTP endpoints share one structure, one envelope and one closed vocabulary of statuses and errors"}
---

# HTTP Path Segment Names

## Applies To

Every name for a segment of an HTTP API path, and the names a path shares with fields. It is the HTTP form of `guideline:naming` § Spell Out What Aids Understanding and § Name the Concept, Not Today's Instance, which hold in general; it adds only how path segments are formed. Body field names and query parameters that name fields are `snake_case` and are not governed here.

## Shape

- `http-apis#specific-segments` A segment that names a resource is specific: it identifies the kind of resource without ambiguity, and makes plain that a sibling kind would be a different resource (`renewal-requests`, not `requests`, implies that `transfer-requests` would be separate; `catalogue-book-bookmarks`, not `bookmarks`).
- `http-apis#no-placeholder-words` A generic placeholder never stands as a resource segment: `requests`, `data`, `details`, `info`, `items`, `metrics`, or any unqualified word that could describe many resources.
- `http-apis#no-abbreviations-in-paths` A segment is never abbreviated (`props`, `cfg`, `mgmt`, `tx`, `pid`, or `info` standing for something longer).
- `http-apis#kebab-case-segments` A segment of several words is lowercase `kebab-case` (`/circulation-reports`). `camelCase`, `snake_case` and `PascalCase` never appear in a path.
- `http-apis#one-name-per-concept` `naming-rules#one-name-system-wide` holds across the API surface: a concept already named on one endpoint keeps that exact name on every endpoint that refers to it.
- `http-apis#purpose-over-backing` Segments and fields are named for their purpose in the domain, never for the infrastructure or provider behind them today (`download_url`, not `s3_url`; `/catalogue/publishers`, not `/catalogue/spreadsheet-uploads`), as `principle:vendor-independence` requires.
- `http-apis#compound-concept-one-segment` A compound concept is one hyphenated segment, not a namespace level with a sub-resource below it: `renewal-requests`, not `/renewal/requests`, since the extra level would present `renewal` as a resource.

Exempt: the version segment (`v1`), segments that are values rather than names (UUID path parameters, opaque cursors), and paths a third party fixes by contract, whose departure is documented beside the endpoint.

## Example

Conforming:

```text
/v1/member/renewal-requests
/v1/member/branches/{branch_uuid}/circulation-reports/annual
```

Not conforming: `/v1/member/requests`, `/v1/member/bookmarks`, `/v1/member/circulationReports`, `/v1/member/brs/{bid}`.

## Conformance Question

> Is every named segment of the path specific, unabbreviated, free of placeholder words and provider names, lowercase `kebab-case`, one segment per compound concept, and spelled exactly as the same concept is spelled elsewhere in the API?
