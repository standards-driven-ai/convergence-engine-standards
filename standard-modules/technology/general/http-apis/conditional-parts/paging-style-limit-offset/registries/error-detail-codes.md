## When Paging Is by Limit and Offset

- `http-apis#limit-offset-out-of-range` Where an endpoint pages by limit and offset, a `limit` above its documented maximum, or an `offset` past its documented bound, is `OUT_OF_RANGE` on that field.
- `http-apis#limit-offset-invalid-format` Where an endpoint pages by limit and offset, a `limit` or `offset` that is negative or not an integer is `INVALID_FORMAT` on that field.
