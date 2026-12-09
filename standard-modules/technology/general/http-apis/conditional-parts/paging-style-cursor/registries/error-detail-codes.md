## When Paging Is by Cursor

- Where an endpoint pages by cursor, a `cursor` the service did not issue, or can no longer honour, is `INVALID_FORMAT` on the `cursor` field.
- Where an endpoint pages by cursor, a `limit` above its documented maximum is `OUT_OF_RANGE` on the `limit` field.
