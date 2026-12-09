## When Paging Is by Cursor

- `dynamodb-item-design#cursor-from-last-key` Where an endpoint pages by cursor, the cursor a client receives is opaque to it and encodes the last key DynamoDB evaluated for every collection the page read (one per prefix under `dynamodb-item-design#separate-prefixes-for-paging`), so the next page resumes each query exactly where it stopped.
