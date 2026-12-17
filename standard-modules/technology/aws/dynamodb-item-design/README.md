# DynamoDB Item Design

How DynamoDB item schemas are designed, specified and keyed, for every table a service designs and owns. Tied to the `aws` ecosystem. Why: `decision:2026-12-08-dynamodb-item-schemas-are-designed-from-access-patterns`. Each statement carries a permanent identifier, `dynamodb-item-design#{words}`.

| Record | Title |
| --- | --- |
| `guideline:designing-item-schemas` | Designing DynamoDB Item Schemas |
| `pattern:item-schema-specification` | Item Schema Specification |
| `pattern:sort-key-shapes` | Sort-Key Shape Catalogue |
| `registry:sort-key-shapes` | Sort-Key Shapes |
| `guardrail:unbounded-collections-inside-one-item` | Unbounded Collections Inside One Item |

Selecting it puts `datastore-dynamodb` in force. Conditional parts, in `conditional-parts/`: `paging-style-cursor` and `paging-style-limit-offset` (how a paged read carries its position).
