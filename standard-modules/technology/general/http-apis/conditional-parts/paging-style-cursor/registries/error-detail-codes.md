## When Paging Is by Cursor

- `http-apis#cursor-not-issued-invalid-format` Where an endpoint pages by cursor, a `cursor` the service did not issue, or can no longer honour, is `INVALID_FORMAT` on the `cursor` field.
- `http-apis#cursor-limit-out-of-range` Where an endpoint pages by cursor, a `limit` above its documented maximum is `OUT_OF_RANGE` on the `limit` field.
