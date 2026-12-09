## When the Payload Format Is JSON

- `http-apis#json-envelope-object` Where the body is JSON, the envelope is one JSON object; `success` is a JSON boolean, and an empty `metadata` is left out, never serialized as `{}`.
