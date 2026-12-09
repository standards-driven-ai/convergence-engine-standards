## When the Transport Is Amazon EventBridge

- `events-and-messaging#marker-eventbridge-fields` Where the transport is EventBridge, `event_source` is the envelope's `source`, `event_name` is its `detail-type`, and `event_payload` is its `detail`. The envelope's `id` is never stored as `event_uuid`.
