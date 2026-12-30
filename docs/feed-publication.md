# Feed publication protocol

The rolling `feed-latest` release is now written in two stages, so a run cannot
publish an incomplete or older generation and identical bytes are never moved
twice. Large assets are **content-addressed**: the name carries the digest of
the bytes, so publication never changes what an already-published name returns.
This describes the implementation in `Listings/release_assets.py` and the
workflows that call it. It has not been executed against the live release.

The producer-side manifest and shard contract that consumers implement is
versioned separately in [`feed-contract.md`](feed-contract.md); this document
covers how that contract is produced and recovered.

## Workflow map

| Workflow | Cron (UTC) | Budget | Generation |
| --- | --- | ---: | --- |
| `update-light.yml` | `7 * * * *` | 20 min | light |
| `update-medium.yml` | `23 */2 * * *` | 30 min | medium |
| `update-heavy.yml` | `41 */2 * * *` | 45 min | heavy |
| `update-all.yml` | `11 */4 * * *` | 75 min | all tiers |
| `update-ecr.yml` | `27 */4 * * *` | 55 min | light + `--ecr` |
| `update-priority.yml` | `4,19,34,49 * * * *` | 20 min | commit-only fast lane |

Offsets avoid minute `00`. Generation groups are `feed-gen-<tier>` and never
shared, so the priority lane cannot queue behind a full-feed build. Publication
uses one shared group, `feed-publish`, with `cancel-in-progress: false`.

The Early Career Radar crawl runs only when `generate_listings.py --ecr` is
passed. Every other tier reads `Listings/cache/tier_ecr.parquet`. Before this
change the crawl ran whenever the medium tier was selected, which is why every
medium run since 2026-11-30 was cancelled at 40 minutes and `all` at 90.

## Asset names

Every large asset is published under a name derived from its bytes:

| Local artifact | Published name |
| --- | --- |
| `pages/searchtern.json` | `searchtern-<first 16 hex of sha256>.json` |
| `pages/listings.json` | `listings-<first 16 hex>.json` |
| `pages/shards/searchtern-00000-<digest>.json.gz` | unchanged |

The pair is renamed at publication. Shards are already written with their
compressed digest in the name by `shards.publish`, so the shard manifest's
`path` names the published asset directly and downstream keeps flattening the
basename.

## Which manifest is authoritative

There are two mutable pointers, and they are not a transaction:

| Asset | Role | Written | Consumer |
| --- | --- | --- | --- |
| `manifest.json` | **authoritative** generation pointer | last | downstream `release_feed` ingestion |
| `feed-manifest.json` | repository-surface description (pair URLs, README) | first | site README, operator tooling |

`manifest.json` is authoritative because it is the pointer ingestion reads and
it is written last. `feed-manifest.json` is derived compatibility output; it is
written first so a reader who follows a pair URL still reaches bytes that
exist. A partial promotion (feed manifest written, shard manifest not) leaves the
surface one generation ahead; it never leaves `manifest.json` pointing at
missing assets.

`release_assets.py status` downloads both, reports `generated_at` and SHA-256,
and exits non-zero when they disagree. A disagreement means the last promotion
was torn; `release_assets.py recover` (or any later successful promote) replays
the newest recorded candidate and repairs the pair. Do not "fix" it by writing
only `manifest.json`.

GitHub has no atomic asset replace: `gh release upload --clobber` deletes the
old asset and uploads the new one, so a reader can observe a short 404 on the
pointer. Downstream treats a manifest 404 as publication-in-progress and retries
it; a 404 on a shard is still permanent. The old *bytes* are never replaced
because every large asset is content-addressed.

Only `feed-manifest.json` and `manifest.json` are mutable pointers. Consequences:

- an upload can never replace bytes a published manifest still points at;
- an old manifest stays usable, byte-for-byte, for as long as its assets exist;
- identical content deduplicates: the same shard bytes keep one name across
  generations;
- nothing in the publication path deletes an asset, so a candidate that loses
  the pointer race keeps everything its manifest needs.

The stable `searchtern.json` / `listings.json` assets from before this change
are neither rewritten nor deleted. They stay readable at their old bytes and are
no longer updated. Anything hardcoding those URLs should move to
`published.<name>.url` in `feed-manifest.json`, or to `manifest.json` for shards;
the site README links this generation's content-addressed pair.

### Legacy consumer contract

Every reference found at HEAD, and what happens to it:

| Reference | Consumer | After this change |
| --- | --- | --- |
| `README.md` machine-readable links | site visitors | generated from `feed_digest`; content-addressed after the first new publish |
| `pages/feed-manifest.json` pair URLs | repository surface | rewritten by generation with content URLs |
| `.../feed-latest/manifest.json` | downstream `release_feed` | authoritative pointer; unchanged contract except content-addressed shard paths (already flattened) |
| `.../feed-latest/searchtern.json`, `listings.json` | any external hardcoded client | **frozen** at the last pre-change bytes (`2026-12-13T07:16:50Z`); no longer current |
| `.../pages/searchtern.json` | nothing (retired) | 404 on `main`; removed from downstream sources |

Migration for a hardcoded client: fetch `manifest.json`, read `generated_at`,
then read shards from `shards[].path` basenames. Do not construct a stable pair
URL. A 479 MB compatibility copy was **not** uploaded: the old pair is frozen,
and the documented manifest path costs nothing. Until the first new publish, the
committed README/feed-manifest still show the old stable URLs; that is a stale
generated artifact, not the protocol.

## Stage 1 — upload (`release_assets.py upload`)

1. Hash each local artifact (pair and shards) with SHA-256 and derive its
   published name.
2. Read the release's asset metadata from the Releases API (`size`, `digest`).
3. Per asset:
   - remote missing → upload;
   - size differs → upload;
   - API digest equals local SHA-256 → **skip, no download**;
   - API digest differs → upload;
   - API digest absent/unusable → download that one asset and hash it; skip only
     if it matches, otherwise upload.
4. After upload, re-read the API and require every uploaded asset's `sha256:`
   digest and size to match the local bytes.

ETags are never treated as SHA-256. A failed post-upload check fails the run
before any manifest is promoted. An existing content-addressed asset is skipped
when its digest matches its name. The only time an upload replaces an existing
object is when that object's reported digest contradicts the digest in its own
name (a corrupt or partial earlier object): the upload repairs the name's
promise rather than changing a valid generation's bytes.

The CLI resolves `pages/` from the repository, not from the current directory,
because workflows invoke it from `Listings/`.

## Stage 2 — candidate (`release_assets.py candidate`)

Refuses a candidate whose manifests do not name the assets it is about to
publish (`require_manifest_references`), so a stale generation cannot promote a
manifest pointing at a name nobody uploaded.

Writes a small directory:

- `publish-candidate.json` — tier, `generated_at`, row count, the SHA-256 and
  size of every asset keyed by published name, and the local-name mapping;
- `manifest.json` — the shard manifest downstream ingestion reads;
- `feed-manifest.json` — the repository-surface generation description.

The record also embeds both manifests verbatim and is uploaded as an immutable
release asset (`candidate-<tier>-<generated_at>-<sha16>.json`) when the workflow
passes `--record`. That is the durable queue: Actions artifacts expire after a
day, and the `feed-publish` group can replace a pending run, but the record
remains in the release. The local artifact is still uploaded for the normal
path, so a publish job needs neither the record nor the artifact exclusively.

## Stage 2b — recovery (`release_assets.py recover`)

Every publish job runs `recover` before its own promotion. It downloads the
newest `RECOVERY_LIMIT` records, orders them by `generated_at` (the record
digest breaks ties), and tries the newest candidate that is strictly newer than
the live pointer. Incomplete candidates are skipped so a broken upload cannot
hide a complete generation behind it; a "superseded"/"already published"
refusal stops the loop because the pointer has moved past every older record.

This covers: a publish job cancelled after assets uploaded, a pending publisher
replaced by a newer run, a generation whose publish job never started, a torn
promotion, and the same candidate being replayed twice. It never promotes an
older generation over a newer live one: `promote` compares against the live
manifest again immediately before writing.

## Stage 3 — promote (`release_assets.py promote`)

The publish job is serialized. It downloads the candidate artifact and:

1. Refuses if the candidate's `generated_at` is missing or unparseable.
2. Refuses if the currently published `manifest.json` has an unparseable
   `generated_at` (cannot order the two).
3. Refuses if the candidate is older (superseded) or equal (already published).
4. Refuses if any referenced asset is missing, has no digest, or has a different
   digest or size.
5. Re-reads the live `manifest.json` and refuses again if another publisher
   moved the pointer while this candidate was verifying hundreds of megabytes
   (`fetch_current`).
6. Uploads `feed-manifest.json` first, then `manifest.json` last.
7. Verifies both against the API digest.

A refusal is a green run that prints `"promoted": false` with the reason. The
previous feed stays live.

## Failure matrix

| Event | Upload stage | Promote stage | Live feed |
| --- | --- | --- | --- |
| identical generation | skips everything | refuses "already published" | unchanged |
| one shard changed | uploads that shard | promotes | new |
| upload interrupted | post-upload verify fails | not reached | previous |
| old run finishes after a newer one | uploads may happen | refuses "superseded" | newer |
| API omits a digest | downloads and hashes that asset | refuses if a referenced asset still lacks one | previous |
| promotion cancelled | n/a | `cancel-in-progress: false` | previous or complete new |
| promotion dies after `feed-manifest.json` | n/a | next run promotes | previous `manifest.json`, whole |
| another publisher moves the pointer mid-verify | its own uploads only | refuses after re-check | the other generation |
| live `manifest.json` unreadable | n/a | treated as absent and replaced | new (corrupt pointer repaired) |
| generation timeout | not reached | not reached | previous |

## Operator checks

```bash
# Does every asset report a digest?
gh api repos/KSaifStack/SearchTern-Listings/releases/tags/feed-latest \
  --jq '.assets[] | [.name,.size,(.digest // "NO-DIGEST")] | @tsv'

# Do the names carry the digest they claim? Empty output means yes.
gh api repos/KSaifStack/SearchTern-Listings/releases/tags/feed-latest \
  --jq '.assets[] | select(.name|test("^[a-z]+-[0-9a-f]{16}\\.json")) |
        [.name, .digest] | @tsv' \
  | awk -F'\t' '{ split($1,a,"-"); d=substr(a[2],1,16); if (index($2,d)==0) print $0 }'

# What would a run skip? (hashes locally; no upload)
cd Listings && python release_assets.py upload --pages ../pages   # dry read of plan in logs
```

```bash
# Are the two mutable manifests describing one generation?
python Listings/release_assets.py status

# What would a crashed/replaced publish run recover?
python Listings/release_assets.py recover   # safe: refuses when nothing is newer
```

There is no `--dry-run` for upload; the upload command is safe on an unchanged
tree because every asset matches and is skipped, but it still calls the upload
path for any changed file. Run it only from a workflow or when publication is
intended.

## Retention (`retention.py`)

Assets are never deleted by publication, so storage grows by roughly one
generation per changed publish (~730 MB). `retention.py` classifies release
assets against the retained records:

- the two mutable manifests are always kept;
- assets referenced by a retained candidate's embedded manifests are kept;
- the newest `--keep-candidates` (default 12) records' assets are kept, which is
  the rollback window;
- assets younger than `--grace-days` (default 7) are kept, covering a reader
  that has not refreshed;
- unknown age means keep;
- candidate records have their own `--candidate-keep-days` (default 30);
- only names that look content-addressed (`searchtern-`, `listings-`) or are
  candidate records are eligible at all.

`plan` (or no subcommand) is the default and deletes nothing. `--delete` requires
`--confirm-tag` equal to `--tag`. Each deletion resolves the asset id from a
fresh release payload immediately before deleting, so a concurrent publication
cannot have its new asset removed by an old plan. Assets are read from the
paginated release-assets endpoint, not only the embedded array, so a release
with more than one page cannot hide assets from the plan. The newest retained
candidates are ordered by their encoded generation time, not by tier name. No production pruning is run
by this task; the command is tested against synthetic release payloads only.

Projected growth at the current cadence (light hourly, medium/heavy every 2h,
all/ECR every 4h) is at most ~15 candidates/day, but only changed content adds
bytes. Measured pre-change transfer was 733 MB uploaded per successful run.
Retaining 12 candidates plus a 7-day grace bounds the release to tens of GB,
not hundreds; the dry-run report is the number to budget from before enabling
`--delete`.

## Secrets and permissions

- Workflows use the repository-scoped `GITHUB_TOKEN`; no new secret exists.
- `permissions: contents: write` is already required for the release and the
  cache commits.
- No Cloudflare/R2 credential is used for upstream feed publication. Large
  objects still live in GitHub Releases.

## Freshness targets

These are targets, not observed results. The operational observation window is
still outstanding; the historical baseline is 21 consecutive cancellations of
`medium` and `all`, so the first post-merge runs are the measurement.

| Stage | Target | Basis |
| --- | --- | --- |
| priority feed | ≤ 30 min | 15-minute cron + 5–9 min runtime, one missed tick tolerated |
| light tier | ≤ 2 h | hourly cron + 7–10 min runtime |
| medium/heavy tier | ≤ 4 h | 2-hourly cron + measured 8–42 min runtime |
| all feed | ≤ 8 h | 4-hourly cron + 75 min budget |
| ECR cache | ≤ 12 h | 4-hourly cron, first crawl unmeasured |
| manifest published | same as the tier target | publication is serialized and seconds long |
| downstream catalog | ≤ 2 h after manifest | publisher poll interval + build time |
| replica activation | ≤ 2 min after pointer | `CATALOG_REFRESH_SECONDS` (60s) + one poll |

`generated_at` in the manifest is the generation timestamp. `source_checked_at`
per ATS lives in `source_stats.json`/`health.json`; a recent generation built
from an ATS checked days ago is still stale for that source. Do not use a job's
posting date as source freshness.

## Scheduling reliability and the watchdog decision

GitHub cron is best-effort. Measured in the baseline: up to 49 minutes late and
dropped slots at the top of the hour, plus the pending-run replacement rule.
Offsets and per-tier groups remove the self-inflicted starvation; they do not
make GitHub dispatch on time.

A dispatcher is **justified** for `medium`, `heavy` and `all`, where one missed
slot already exceeds the freshness target. It is not built here (no token, no
Worker, no secret). When it is built:

1. Read the published `manifest.json`; compute age from `generated_at`, never
   from the fact that a scheduler fired.
2. Query the Actions API for the target workflow's running/queued runs; dispatch
   only when none exists and the age exceeds the tier target.
3. `workflow_dispatch` with the tier input; use a GitHub App installation token
   limited to Actions:write on this repository, never a broad PAT.
4. Record the decision and the run id; back off on 403/429; treat a duplicate
   dispatch as harmless because promotion refuses equal/older candidates.
5. Alert when two consecutive recovery attempts do not move the pointer.

Until that exists, the recovery mechanism is the per-tier cron itself plus
`recover` in every publish job; a missed `light` tick is covered by the next
hour, and `all`/ECR staleness is visible in `manifest.json` age and downstream
`feed_state: stale`.

## CI

`.github/workflows/lint.yml` runs ruff, pytest, and actionlint 1.7.12 on every
push to `main`, every pull request, and manual dispatch. The actionlint version
is pinned in the download command so a new release cannot redden an unrelated
change.

## Not done

- A Worker/App dispatcher for GitHub scheduler delay (design above; no infra or
  credential created).
- An operational observation window after the workflows first run on the
  default branch.
- Production retention execution (dry-run only; no release was pruned).
- First full ECR crawl timing (needs an isolated run; the 55-minute budget is a
  projection).
