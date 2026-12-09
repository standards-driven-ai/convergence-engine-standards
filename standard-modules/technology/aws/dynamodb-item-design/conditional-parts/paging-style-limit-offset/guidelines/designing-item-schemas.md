## When Paging Is by Limit and Offset

- `dynamodb-item-design#offset-reads-through` Where an endpoint pages by limit and offset, the service reads from the start of the collection and skips `offset` items, since DynamoDB has no offset, so the cost of a page grows with its offset. The endpoint documents a maximum offset (`registry:error-detail-codes`, `OUT_OF_RANGE` beyond it) that keeps that cost bounded.
