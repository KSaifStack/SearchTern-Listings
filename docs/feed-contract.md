# Feed contract, version 1

Status: implemented by SearchTern-Listings and consumed by SearchTern. This is
the public baseline contract. A future private producer must emit the same
manifest and shard shape; `docs/private-feed-api.md` in SearchTern wraps it in
an authenticated API envelope.

Nothing in this document changes the digest semantics or the shard layout that
the current release already uses.

## 1. Generation

A **generation** is one immutable set of shards plus the manifest that names
them. Its identity is `generated_at`, an ISO-8601 timestamp with a UTC offset
(`2026-12-13T07:16:50Z` is the canonical form the producer writes).

- Two different generations must not share `generated_at`.
- A consumer compares generations by parsed time, never by asset name order.
- `generated_at` more than one hour in the future is rejected: that is a corrupt
  timestamp, not clock skew.
- The manifest is authoritative. Consumers must take shard names from it and
  must not construct them, list the release, or infer them from a previous
  generation.

## 2. Manifest

```json
{
  "schema_version": 1,
  "generated_at": "2026-12-13T07:16:50Z",
  "rows": 145917,
  "shards": [
    {
      "path": "shards/searchtern-00000-4f2a9c1d8b7e6a50.json.gz",
      "rows": 20000,
      "bytes": 16334521,
      "sha256_16": "4f2a9c1d8b7e6a50"
    }
  ]
}
```

| Field | Required | Meaning |
| --- | --- | --- |
| `schema_version` | no | Contract version. Absence means `1`, which is what the current public release predates. |
| `generated_at` | yes | Generation identity, ISO-8601 with offset. |
| `rows` | yes | Positive integer; must equal the sum of `shards[].rows`. |
| `shards` | yes | Non-empty array. Order is not significant. |
| `shards[].path` | yes | `shards/<asset-name>`. Release assets are flat, so only the basename is fetched. |
| `shards[].rows` | yes | Integer row count in that shard. |
| `shards[].bytes` | no | Compressed byte size. Checked when present and non-zero. |
| `shards[].sha256_16` | yes | Lowercase hex, first 16 characters of the SHA-256 of the **uncompressed** payload. |

Unknown manifest fields are ignored so additive fields do not break consumers.
A change to digest semantics, encoding, or the required job fields is a breaking
change and increments `schema_version`; a producer must not switch versions
until consumers support the new one.

## 3. Shards

- Encoding: gzip (RFC 1952), one UTF-8 JSON object per line, newline separated.
  A trailing newline is optional; blank lines are skipped.
- `sha256_16` is computed over the **inflated** bytes exactly as produced.
  Hashing the `.gz` bytes is wrong and every consumer rejects it.
- `bytes` is the **compressed** size. The two checks use different inputs.
- Content addressing: the shard asset name contains the first 16 hex characters
  of the SHA-256 of the compressed bytes. Names never change for unchanged
  bytes, and a changed shard is published under a new name. The manifest's
  `sha256_16` still covers the inflated payload.
- Shard rows are streamed. A consumer must not require the whole feed in memory.

## 4. Job rows

Required after normalization:

| Field | Rule |
| --- | --- |
| `company` | Non-empty string. |
| `role` | Non-empty string. |
| `link` | `http://` or `https://` absolute URL. |
| `location` | String; the consumer applies its own geography filter. |
| `date` | Plain day count (`"3"`) or an ISO date/timestamp; the consumer normalizes it. |

Optional: `job_type` (`internship`, `new_grad`; anything else is treated as
`internship`), `visa_sponsor` (`"true"`/`"false"`), `ats_type`, `description`.

A row failing the required rules is rejected and counted by the consumer; it
must not abort the shard. A shard whose row count disagrees with the manifest is
a failed generation, not a partial success.

## 5. Completion

A generation is complete only when all of these hold:

1. The manifest parses and validates as above.
2. Every shard named by the manifest is fetchable.
3. Each shard's compressed size matches `bytes` when declared.
4. Each shard's inflated digest matches `sha256_16`.
5. Each shard's decoded row count matches its manifest `rows`.

A consumer must never publish or activate a feed that failed any step. It must
not substitute the previous generation's shard for a missing one.

## 6. Failure behaviour

| Condition | Consumer behaviour |
| --- | --- |
| Manifest 404 | Potentially a publication in progress: retry with bounded backoff. GitHub replaces a release asset by deleting it first. |
| Persistent manifest 404 | Fail with the URL and attempt count. |
| Shard 404 | Permanent: the manifest names an asset that does not exist. |
| Timeout, reset, 5xx, 429 | Bounded retry with capped exponential backoff. |
| Checksum or size mismatch | Fail immediately; never retry a mismatch as a timeout. |
| Truncated body | Fail the attempt (declared `Content-Length` disagrees). |
| Row count mismatch | Fail the generation. |
| `generated_at` missing, unparseable, or future | Fail before any shard is downloaded. |

## 7. Release layout (public producer)

- Tag: `feed-latest`.
- Mutable pointers: `manifest.json` (shard manifest, written **last**) and
  `feed-manifest.json` (publication surface, written first).
- Immutable: `searchtern-<digest>.json`, `listings-<digest>.json`,
  `searchtern-NNNNN-<digest>.json.gz`, and durable
  `candidate-<tier>-<timestamp>-<digest>.json` records.
- Legacy stable-name assets (`searchtern.json`, `listings.json`,
  `searchtern-NNNNN.json.gz`) remain readable but are frozen at the generation
  before content addressing. Consumers must use the manifest, so they are not a
  fallback path.

## 8. Private production (additive, optional)

A private producer (searchtern-api) may emit the same manifest shape with three
additive fields. They are optional for this public contract and are ignored by
consumers that do not know them; the public release is unchanged and still uses
`generated_at` as its identity.

| Field | Meaning |
| --- | --- |
| `generation_id` | `gen1-` + full SHA-256 of the canonical descriptor. Immutable content identity, not a timestamp. |
| `shards[].sha256` | Full SHA-256 over the inflated payload; must agree with `sha256_16`. |
| `downloads[path].generation_id` | In the private API envelope, every signed download names its generation. |

A consumer of the private protocol must recompute the identity rather than
trust the envelope; a timestamp match is not sufficient. The normative
algorithm is in `searchtern-api/docs/generation-identity.md`. The public
producer does not need to emit these fields, and emitting them does not change
this contract's digest semantics or shard layout.

## 8a. How the API consumes this contract (2026-12-14)

`searchtern-api` used to read this release directly on every publication. It now **captures** the
baseline into its own object store and publishes from its own copy, so this release is a capture
input rather than a runtime dependency.

Two consequences the producer should know:

- A release that is deleted, retagged, or temporarily unreadable does not change what the API
  serves; only a capture reads the release.
- A release that is smaller than a previously accepted capture is **refused**, not adopted
  (95% of the recorded `high_water_rows`, unless the operator explicitly allows the shrink).
  A genuine upstream shrink therefore needs a deliberate decision, not a silent one.

Measured 2026-12-14 against `feed-latest` (`2026-12-13T07:16:50Z`, 145,917 rows): the capture
contains exactly the rows a direct import produces (135,590 on both sides, 0 rows only in either,
identical identity digest).

## 9. Version history

| Version | Change |
| --- | --- |
| 1 | Manifest + gzip JSONL shards; `sha256_16` over inflated bytes; `bytes` compressed; content-addressed shard names and durable candidates. |

## Private feed (searchtern-api) — contract v1

The private destination reuses the same row contract; only the packaging and
lifecycle differ. Target contract, as implemented in `searchtern-api`:

| Item | Value |
| --- | --- |
| Generation id | `gen1-` + SHA-256 of the canonical descriptor (generated_at, rows, schema_version, sorted shards) |
| Layout | `generations/<generation_id>/manifest.json` and `generations/<generation_id>/shards/<name>.json.gz` |
| Manifest | `schema_version`, `generated_at`, `rows`, `shards[{path, rows, bytes, sha256, sha256_16}]`, `generation_id` |
| Lifecycle | `candidate` → lock (owner token + monotonic fence) → upload with `ifAbsent` → read-back verify → `published` → pointer move → previous `superseded` |
| Pointer | one row; a candidate or collected generation can never be current |
| Retention | operator-run GC; current, pinned, and leased generations are never collected; collected ids are tombstones |

Producer obligations for an adapter:

1. Emit exactly the manifest fields above; shard `sha256` is over inflated bytes.
2. Name artifacts by content so a retry is idempotent and never replaces bytes a
   published manifest still points at.
3. Never promote an incomplete or older generation; keep the previous one live.
4. Preserve stable row ids and provenance so the API can reconcile updates and
   removals.

Precondition: this contract is final on both sides before an adapter is written.
The public `manifest.json` remains authoritative for the public destination and
is unchanged by the private path.

## Showcase from the private API (2026-12-14)

`Listings/api_showcase.py` renders the README and country pages from the private API's
*current* generation instead of the collector's run. It is a separate stage on purpose:

| Artifact | Produced by |
| --- | --- |
| `README.md`, `pages/README-N.md`, `countries/*.md` | `api_showcase` (API dataset) |
| `pages/listings.json`, `pages/searchtern.json`, `pages/feed-manifest.json` | the collector's `publish_generation` (unchanged) |

That split is the circular-ingestion guard: the API never reads anything this stage
writes, and this stage never writes a feed the API imports.

**Public eligibility (fail-closed, 2026-12-14)**

The feed is broader than the public baseline, so this stage may only render rows it
can prove are already public. `Listings/public_eligibility.py` is a positive
allowlist: a row is eligible when its `id` **or** its canonical apply URL appears in
the published baseline (`pages/searchtern.json`, override with
`SEARCHTERN_PUBLIC_BASELINE`). A lookback window is a product filter, not a
provenance boundary, and an API token proves access, not publicness.

- A missing, unreadable, empty, or identity-less baseline raises
  `PublicBoundaryError`; the run refuses rather than rendering unproven rows.
- A row with neither an identity nor a usable apply URL is excluded and counted as
  `excluded_unproven`; a row absent from the baseline is counted as
  `excluded_private_only`.
- `Listings/test_public_boundary.py` plants a private-only sentinel and asserts it is
  absent from the README, from country pages, and from every file the stage writes.

**Run it**

```bash
SEARCHTERN_PRIVATE_FEED_URL=https://searchtern-api.ksaifeldawlla.workers.dev \
SEARCHTERN_PRIVATE_FEED_TOKEN=... \
SEARCHTERN_PUBLIC_BASELINE=pages/searchtern.json \
python api_showcase.py --output-dir .          # --dry-run to validate only
```

Optional: `SEARCHTERN_PRIVATE_FEED_GENERATION` pins a retained generation, and
`SEARCHTERN_SHOWCASE_MIN_ROWS` (default 1000) is the floor below which the run is refused
rather than shrinking the showcase.

**What is validated before a single file is written:** `schema_version=1`, `complete=true`,
the requested generation id matches the served one, every download record names the same
generation, every download URL is https, every shard's `sha256` matches its **uncompressed**
payload, every shard's row count matches the manifest, the total matches, each row has
`id`/`company`/`role`/`location`/`date`/`link`, and every link is http(s). Duplicate identities
are counted and dropped. A failure raises before rendering, so the previous showcase stays
byte-identical.

**Measured against production (2026-12-14), generation `gen1-b351757b…`:** 133,203 rows,
7 shards, 0 duplicate identities, 75,040 rows surviving the renderer's own filters, 153 README
pages, 30 country pages, and no `listings.json`/`feed-manifest.json` written.

**Decision 2026-12-14: the 37-page surface stays with the collector, and this stage stays
unactivated.** A README lookback was implemented (`SEARCHTERN_SHOWCASE_WINDOW_DAYS`, default 60)
and measured against `gen1-b351757b…`: it removes 29,297 of 133,203 rows and still renders **151**
README pages (30 country pages, no feed artifacts written), versus 153 pages with no window. The
published 37 pages are not a date-window artifact — they come from the collector's narrower README
query and source mix, which the API dataset does not carry. A lookback therefore cannot reproduce
that surface, so the API dataset is not a drop-in replacement for the collector's README, and this
stage is not wired into publication. The window stays in place as a guard: it prevents the stage
from ever publishing more than the feed holds behind the lookback, and the row floor still fails
closed.

### Comparison report (2026-12-14)

`python api_showcase.py --compare` adds a `comparison` block, so the two surfaces can be looked at
side by side without being conflated. Measured against the published collector surface and API
generation `gen1-b351757bc39…`:

| | Collector publication | API dataset |
| --- | --- | --- |
| feed rows | 99,490 | 133,203 |
| rows inside the 60-day window | — | 103,906 |
| README pages | 37 | 151 |
| country pages | 11 | 30 |

That is +114 README pages, +19 country pages and
+33,713 feed rows — the API is the superset, not a copy of the published surface.

**Country classification is now measured, not assumed.** Of 103,906 windowed rows,
93,837 carry a recognised country code and **10,069** do not, which is
why the API showcase reaches 30 country pages while the collector publishes 11.
Rows without a recognisable country still render in the README; they are simply not attributed to a
country page.

**Country rendering no longer fails silently.** If country inference cannot be imported, the stage
refuses to run (exit 2) instead of producing a showcase that quietly has no country pages;
`--allow-missing-countries` is the explicit opt-in. Every run reports `country_coverage`
(`classified`, `unclassified`, `countries_with_pages`).
