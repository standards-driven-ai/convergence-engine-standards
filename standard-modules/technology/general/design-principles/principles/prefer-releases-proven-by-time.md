---
principle_uuid: 81103e5e-9dc7-46ef-840a-309f35ca8bd6
principle_slug: prefer-releases-proven-by-time
title: "Prefer Releases Proven by Time"
record_schema_version: 1
scope: design-principles
standing: active
---

# Prefer Releases Proven by Time

## Statement

A dependency release is adopted only after it has been public for a waiting period, 14 days, long enough for a compromised release to be caught; a security patch confirmed genuine and recorded with the change may skip the wait.

## Reason

Most compromised releases are found and withdrawn within days, so waiting avoids nearly all of them at small cost. A known vulnerability left open is a certain risk rather than a possible one, so a genuine security patch outweighs the wait.
