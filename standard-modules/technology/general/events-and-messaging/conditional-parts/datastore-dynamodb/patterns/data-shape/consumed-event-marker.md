## When the Consumer's Store Is DynamoDB

- `events-and-messaging#marker-dynamodb-key` Where the consumer's store is DynamoDB, the sort key (or the whole key, as the table's key scheme has it) is `CONSUMED_EVENT#<event_uuid>`; the partition key follows the consumer's table design (`guideline:designing-item-schemas`).
- `events-and-messaging#marker-dynamodb-transaction` Where the consumer's store is DynamoDB, the marker and the consumer's effects in DynamoDB tables of the same account and Region are one `TransactWriteItems` call, the marker a `Put` with the condition `attribute_not_exists` on its key. A call cancelled with `ConditionalCheckFailed` as the marker's cancellation reason is the duplicate of `events-and-messaging#marker-duplicate-exits`; a cancellation for any other reason propagates. One call holds at most 100 actions and 4 MB in all, across tables of one account and Region, and never two actions on one item (AWS, "TransactWriteItems" (Amazon DynamoDB API Reference), https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_TransactWriteItems.html, read 2026-12-09); effects beyond that cannot share it, and take the claim of `events-and-messaging#claim-marker`.
- `events-and-messaging#claim-dynamodb-writes` Where the consumer's store is DynamoDB, the claim is a `PutItem` with the condition `attribute_not_exists` on the key, or `handling_status` `claimed` and `claim_expires_at` before now. Marking it handled is an `Update` that sets `handling_status` and `consumed_at` and removes `claim_expires_at`, inside the `TransactWriteItems` call of the effects that share it, or alone; releasing it is a `DeleteItem`. Both carry the condition that `claim_expires_at` still equals the value the claim wrote. `claim_expires_at` is held as epoch seconds, as `expires_at` is, so the conditions compare numbers.
- `events-and-messaging#marker-dynamodb-expiry` Where the consumer's store is DynamoDB, `expires_at` is held as epoch seconds and is the attribute the table's time-to-live setting names, so the store removes expired markers itself (AWS, "Computing time to live (TTL) in DynamoDB", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/time-to-live-ttl-before-you-start.html, read 2026-12-09).
- `events-and-messaging#marker-dynamodb-opaque-payload` Where the consumer's store is DynamoDB, `event_payload` is the exception `events-and-messaging#marker-payload-opaque` sanctions to `dynamodb-item-design#structured-fields-only`, and to no other field.

A marker in a DynamoDB table, in JSON:

```json
{
  "pk": "BRANCH#3f6a1c2e-8b4d-4e7f-9a0b-5c1d2e3f4a5b",
  "sk": "CONSUMED_EVENT#a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36",
  "event_uuid": "a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36",
  "event_source": "acme.circulation",
  "event_name": "library.hold.created",
  "handling_status": "handled",
  "consumed_at": "2025-11-18T09:42:02Z",
  "event_payload": "{\"event_uuid\":\"a9c4e2f0-6b1d-4d3a-8e7f-0b2c5d9e1f36\",\"schema_version\":1,\"occurred_at\":\"2025-11-18T09:42:00Z\",\"hold_uuid\":\"e2b7d4a1-3c5f-4e6a-9b8d-7f0e1a2c3b45\"}",
  "expires_at": 1780497002
}
```
