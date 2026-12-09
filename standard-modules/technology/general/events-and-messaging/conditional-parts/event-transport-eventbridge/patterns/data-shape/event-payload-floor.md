## When the Transport Is Amazon EventBridge

- `events-and-messaging#floor-in-eventbridge-detail` Where the transport is EventBridge, the payload, floor included, is the envelope's `detail` object; the envelope's `id` is the transport's own and is never taken for `event_uuid`.
