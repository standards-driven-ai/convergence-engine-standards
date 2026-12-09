# HTTP APIs

The contract standards for a service's RESTful HTTP endpoints: how an endpoint is structured and named, and the shapes and closed vocabularies every endpoint shares. It extends `software-design-convergence-engine:guideline:data-contracts-and-validation` § HTTP contracts. Why: `decision:2026-12-08-http-endpoints-share-one-structure-envelope-and-error-vocabulary`. Each statement carries a permanent identifier, `http-apis#{words}`.

| Record | Title |
| --- | --- |
| `guideline:restful-endpoint-structure` | RESTful Endpoint Structure |
| `pattern:response-envelope` | The Response Envelope |
| `pattern:error-block` | The Error Block |
| `pattern:write-responses` | Write Responses |
| `pattern:path-segment-names` | HTTP Path Segment Names |
| `registry:http-status-codes` | HTTP Status Codes |
| `registry:error-types` | Error Types |
| `registry:error-detail-codes` | Error Detail Codes |

Conditional parts, in `conditional-parts/`: `payload-format-json` (JSON bodies and the envelope as a JSON object), `api-front-door-aws-api-gateway` (how gateway responses, preflight and an HTTP API's CORS configuration grant browser origins), `paging-style-cursor` and `paging-style-limit-offset` (the codes for paging input).
