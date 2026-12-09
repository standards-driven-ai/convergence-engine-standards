# Events and Messaging

The standards producers and consumers of events share in every service: how events and their sources are named, the floor every payload carries, and how a consumer proves it has handled an event. It extends `software-design-convergence-engine:guideline:data-contracts-and-validation` § Events and messages. Why: `decision:2026-12-08-events-share-a-payload-floor-and-consumers-prove-handling`. Each statement carries a permanent identifier, `events-and-messaging#{words}`.

| Record | Title |
| --- | --- |
| `pattern:event-payload-floor` | The Event Payload Floor |
| `pattern:event-name-cardinality` | An Event Name States Its Payload's Cardinality |
| `pattern:event-source-names` | Event Source Names |
| `pattern:consumed-event-marker` | Consumed-Event Marker |
| `guideline:placing-the-idempotency-check` | Placing the Idempotency Check, and How Long a Marker Lives |

Conditional parts, in `conditional-parts/`: `datastore-dynamodb` (the consumed-event marker, its transaction and its claim in a DynamoDB table), `event-transport-eventbridge` (where the payload, source and marker fields sit in EventBridge's envelope).
