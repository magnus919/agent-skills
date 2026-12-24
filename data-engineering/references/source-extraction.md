# Evidence of complete extraction

Start with a completed source contract. Decide if the consumer needs every transition or the final state. Capture source version, scope, expected population, projection, retry budget and owner. Keep credentials and continuation URLs out of logs.

## API

1. Pin tenant, filters, requested fields and API version to the initial request. Use a documented consistent view or change token. Offset paging over a changing list may skip or duplicate rows. If the service offers no stable cut, overlap recent reads and reconcile with a full export. Report remaining uncertainty.
2. Follow opaque continuations exactly within the approved service. Under [AIP-158](https://google.aip.dev/158), even zero rows can precede another page. Stop on the documented terminal signal. Hold on repeated tokens or exhaustion of the agreed page, byte or time budget.
3. Stage each page with identity and checksum. Atomically record its next continuation with durable capture evidence. After a crash, deduplicate any repeated page and record by source identity and version. Distinguish the page token from the completed round's sync token.
4. For [Graph throttling](https://learn.microsoft.com/en-us/graph/throttling), inspect each subresponse, honor retry delays and retry only safe failed items. Bound exponential backoff with jitter by the remaining deadline. Stop on permanent scope errors. On [delta reset](https://learn.microsoft.com/en-us/graph/delta-query-overview), rebootstrap in isolation and compare before replacing published data.

## Files

Use the producer inventory and a separate observed inventory from reading pinned object versions. Verify the producer's authority independently. Require completion marker, required parts, byte counts, checksums, parsed logical counts and trailer totals. Detect truncation before publication. Treat duplicate events as hints to inspect the same version. Never derive both inventories from the same listing. [S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/notification-how-to-event-types-and-destinations.html) can reorder notifications. [Redshift](https://docs.aws.amazon.com/redshift/latest/dg/loading-data-files-using-manifest.html) has a separate mandatory-file flag.

## Databases and connectors

For parallel scans share a consistent snapshot across ranges, include null partitions explicitly, and verify disjoint exhaustive bounds. Limit scan concurrency by observed source lag and lock pressure. Route mutable tables to the CDC guide. Compare managed connectors such as Fivetran, self-hosted Airbyte and custom dlt or Python readers on source-specific deletion proof, state export, reset behavior, rate limits, schema changes and ability to replay a failed partition. Test before choosing. Verify actual connector versions against these contracts. Sources reviewed 2026-12-24.
