"""Render the SearchTern showcase from the private API's current generation.

README pages and country pages are the only artifacts this stage writes. The
collector keeps ownership of ``listings.json``, ``searchtern.json`` and
``feed-manifest.json``, so the API never depends on anything produced here and
this stage can never feed rows back into the API.

Validation is fail-closed. The generation is checked in full — schema, identity,
completeness, every shard digest over its uncompressed payload, row counts and
URL/identity invariants — before a single file is staged, so a bad or partial
generation leaves the previous showcase byte-identical.

Privacy is fail-closed too. The feed is broader than the public baseline, so a
row is rendered only when `public_eligibility` can prove it is already public:
its identity or canonical apply URL must appear in the published baseline. A
lookback window is a product filter, not a provenance boundary, and an absent or
unreadable baseline refuses the run instead of rendering unproven rows.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import pathlib
import re
import sys
from datetime import UTC, datetime, timedelta
from urllib.parse import quote

import pandas as pd
import public_eligibility
from readme_utils import COUNTRY_NAMES

SCHEMA_VERSION = 1
CURRENT_PATH = "/v1/feed/current"
GENERATION_PATH = "/v1/feed/{generation}"
API_URL_VAR = "SEARCHTERN_PRIVATE_FEED_URL"
TOKEN_VAR = "SEARCHTERN_PRIVATE_FEED_TOKEN"
GENERATION_VAR = "SEARCHTERN_PRIVATE_FEED_GENERATION"
MIN_ROWS_VAR = "SEARCHTERN_SHOWCASE_MIN_ROWS"
DEFAULT_MIN_ROWS = 1000
WINDOW_VAR = "SEARCHTERN_SHOWCASE_WINDOW_DAYS"
# The collector renders the README from a 60-day window, so the showcase uses the
# same lookback. Without it the wider feed renders ~153 pages instead of the
# published 37, which is a product surface change nobody asked for.
DEFAULT_WINDOW_DAYS = 60
# Public artifacts may only carry rows that are provably in the public baseline.
BASELINE_VAR = public_eligibility.BASELINE_VAR
DEFAULT_BASELINE = public_eligibility.DEFAULT_BASELINE
REQUIRED_ROW_FIELDS = ("id", "company", "role", "location", "link", "date")
_HEX64 = re.compile(r"^[0-9a-f]{64}$")


class ShowcaseError(RuntimeError):
    """The generation cannot be rendered safely. Nothing was written."""


def _default_fetch(url, headers, timeout):
    import requests

    response = requests.get(url, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response.content


def _require(condition, message):
    if not condition:
        raise ShowcaseError(message)


def load_generation(api_url, token, generation=None, *, fetch=None, timeout=120,
                    max_shards=None):
    """Fetch and completely validate one generation. Returns rows, not files."""
    fetch = fetch or _default_fetch
    _require(bool(api_url), "a feed API URL is required")
    _require(bool(token), "a feed token is required")
    base = str(api_url).rstrip("/")
    endpoint = (
        base + GENERATION_PATH.format(generation=quote(str(generation), safe=""))
        if generation else base + CURRENT_PATH
    )
    raw = fetch(endpoint, {"Authorization": f"Bearer {token}", "Accept": "application/json"}, timeout)
    try:
        envelope = json.loads(raw)
    except ValueError as exc:
        raise ShowcaseError(f"feed response is not JSON: {exc}") from exc
    _require(isinstance(envelope, dict), "feed response is not an object")
    _require(envelope.get("schema_version") == SCHEMA_VERSION,
             f"unsupported schema_version {envelope.get('schema_version')!r}")
    _require(envelope.get("complete") is True,
             "generation is not complete; refusing a partial feed")
    generation_id = envelope.get("generation_id")
    _require(isinstance(generation_id, str) and generation_id.strip(),
             "feed response has no generation_id")
    if generation:
        _require(generation_id == generation,
                 "feed response returned a different generation than requested")
    manifest = envelope.get("manifest")
    _require(isinstance(manifest, dict), "feed response has no manifest object")
    downloads = envelope.get("downloads")
    _require(isinstance(downloads, dict), "feed response has no downloads map")
    shards = manifest.get("shards")
    _require(isinstance(shards, list) and shards, "manifest has no shards")

    rows = []
    seen = set()
    duplicates = 0
    observed_shards = 0
    for shard in shards:
        _require(isinstance(shard, dict), "manifest shard is not an object")
        path = shard.get("path")
        digest = shard.get("sha256")
        declared = shard.get("rows")
        _require(isinstance(path, str) and path, "manifest shard has no path")
        _require(isinstance(digest, str) and _HEX64.match(digest),
                 f"shard {path} has no valid sha256")
        _require(isinstance(declared, int), f"shard {path} has no row count")
        entry = downloads.get(path)
        _require(isinstance(entry, dict) and entry.get("url"),
                 f"no download URL for {path}")
        _require(entry.get("generation_id") == generation_id,
                 f"download for {path} does not belong to {generation_id}")
        url = str(entry["url"])
        _require(url.startswith("https://"), f"download for {path} is not https")
        if max_shards is not None and observed_shards >= max_shards:
            break
        body = gzip.decompress(fetch(url, {"User-Agent": "searchtern-showcase/1.0"}, timeout))
        _require(hashlib.sha256(body).hexdigest() == digest,
                 f"shard {path} does not match its digest")
        parsed = [json.loads(line) for line in body.decode("utf-8").splitlines() if line.strip()]
        _require(len(parsed) == declared,
                 f"shard {path} has {len(parsed)} rows, manifest declares {declared}")
        for row in parsed:
            _require(isinstance(row, dict), "a feed row is not an object")
            missing = [field for field in REQUIRED_ROW_FIELDS
                       if not str(row.get(field) or "").strip()]
            _require(not missing, f"feed row is missing {','.join(missing)}")
            link = str(row["link"]).strip()
            _require(link.startswith(("http://", "https://")),
                     f"feed row {row['id']} has a non-http link")
            identity = str(row["id"]).strip()
            if identity in seen:
                duplicates += 1
                continue
            seen.add(identity)
            rows.append(row)
        observed_shards += 1

    declared_rows = manifest.get("rows")
    _require(isinstance(declared_rows, int), "manifest has no row total")
    if max_shards is None:
        _require(len(rows) + duplicates == declared_rows,
                 f"downloaded {len(rows) + duplicates} rows, manifest declares {declared_rows}")
    return {
        "generation_id": generation_id,
        "generated_at": envelope.get("generated_at"),
        "rows": rows,
        "duplicate_identities": duplicates,
        "shards": observed_shards,
        "declared_rows": declared_rows,
    }


def build_frame(rows, infer_country=None, window_days=None, now=None):
    """Map API rows onto the columns the README and country renderers read.

    ``window_days`` applies the same lookback the collector's README uses, so the
    showcase describes the published surface instead of the whole feed. A row
    whose date cannot be parsed is kept, because guessing would drop a real
    posting for a formatting reason.
    """
    if window_days is not None:
        cutoff = (now or datetime.now(UTC)) - timedelta(days=int(window_days))
        kept = []
        for row in rows:
            try:
                posted = datetime.fromisoformat(str(row["date"]).replace("Z", "+00:00"))
                if posted.tzinfo is None:
                    posted = posted.replace(tzinfo=UTC)
            except ValueError:
                kept.append(row)
                continue
            if posted >= cutoff:
                kept.append(row)
        rows = kept
    if not rows:
        return pd.DataFrame(columns=["company", "role", "location", "date", "link"])
    frame = pd.DataFrame(rows)
    for column in ("company", "role", "location", "date", "link"):
        frame[column] = frame[column].astype(str)
    if infer_country is not None:
        frame["country_iso"] = frame["location"].map(
            lambda value: infer_country(value) or "")
    return frame


def render_showcase(frame, generation, output_dir=".", *, feed_digest=None, dry_run=False):
    """Render README and country pages. Never touches the feed artifacts."""
    if dry_run:
        return []
    import readme_generation

    return readme_generation.generate_readme(
        frame, output_dir=output_dir, generation=generation, feed_digest=feed_digest)


def _read_json(path):
    try:
        return json.loads(pathlib.Path(path).read_text())
    except (OSError, ValueError):
        return {}


def _page_count(root):
    root = pathlib.Path(root)
    return ((1 if (root / "README.md").is_file() else 0)
            + len(list((root / "pages").glob("README-*.md"))))


def compare_coverage(collector_dir=".", api_dir=None, api_report=None):
    """Collector publication against the API dataset, side by side.

    These two surfaces are deliberately not the same size: the collector README is
    a filtered 60-day surface, while the feed behind it is the superset. The report
    states the difference so nobody "fixes" it by discarding rows.
    """
    collector = pathlib.Path(collector_dir)
    manifest = _read_json(collector / "pages" / "feed-manifest.json")
    published = manifest.get("published") if isinstance(manifest.get("published"), dict) else {}
    searchtern = published.get("searchtern") if isinstance(published.get("searchtern"), dict) else {}
    listings = published.get("listings") if isinstance(published.get("listings"), dict) else {}
    collector_side = {
        "feed_rows": searchtern.get("rows") or manifest.get("rows"),
        "listings_rows": listings.get("rows"),
        "readme_pages": _page_count(collector),
        "country_pages": len(list((collector / "countries").glob("*.md"))),
        "generated_at": manifest.get("generated_at"),
    }
    api_side = {}
    if api_report:
        api_side = {
            "generation_id": api_report.get("generation_id"),
            "feed_rows": api_report.get("declared_rows"),
            "rows_in_window": api_report.get("rows"),
            "readme_pages": _page_count(api_dir) if api_dir else None,
            "country_pages": (len(list((pathlib.Path(api_dir) / "countries").glob("*.md")))
                              if api_dir else None),
        }
    return {
        "collector": collector_side,
        "api": api_side,
        "differences": {
            "readme_pages": (api_side.get("readme_pages") or 0)
                            - (collector_side["readme_pages"] or 0),
            "country_pages": (api_side.get("country_pages") or 0)
                             - (collector_side["country_pages"] or 0),
            "feed_rows": (api_side.get("feed_rows") or 0) - (collector_side["feed_rows"] or 0),
        },
        "note": ("Not a parity target: the collector README is a filtered 60-day surface and "
                 "the API feed is the superset behind it."),
    }


def run(*, output_dir=".", api_url=None, token=None, generation=None, fetch=None,
        infer_country=None, dry_run=False, max_shards=None, minimum_rows=None,
        window_days=None, allow_missing_countries=False, public_baseline=None,
        compare=False, collector_dir="."):
    """Validate a generation and render the showcase from it, or raise."""
    api_url = api_url or os.environ.get(API_URL_VAR)
    token = token or os.environ.get(TOKEN_VAR)
    generation = generation or os.environ.get(GENERATION_VAR) or None
    if minimum_rows is None:
        minimum_rows = int(os.environ.get(MIN_ROWS_VAR) or DEFAULT_MIN_ROWS)
    if window_days is None:
        window_days = int(os.environ.get(WINDOW_VAR) or DEFAULT_WINDOW_DAYS)
    if not api_url or not token:
        raise ShowcaseError(
            f"both {API_URL_VAR} and {TOKEN_VAR} are required for a showcase run")
    if infer_country is None and not allow_missing_countries:
        # Country pages used to be skipped silently when the inference import
        # failed, which made a partial showcase look like a complete one.
        raise ShowcaseError(
            "country inference is unavailable; refusing to render a showcase without "
            "country pages (pass allow_missing_countries=True to skip them deliberately)")

    # The allowlist is loaded before the feed is fetched: a run that cannot
    # prove public eligibility must not even download the private generation.
    baseline = public_eligibility.load(
        public_baseline or os.environ.get(BASELINE_VAR) or DEFAULT_BASELINE)

    loaded = load_generation(api_url, token, generation, fetch=fetch,
                             max_shards=max_shards)
    rows, boundary = public_eligibility.filter_rows(loaded["rows"], baseline)
    frame = build_frame(rows, infer_country=infer_country,
                        window_days=window_days)
    if "country_iso" in frame.columns:
        codes = [str(value).upper() for value in frame["country_iso"]]
        classified = sum(1 for code in codes if code in COUNTRY_NAMES)
    else:
        classified = 0
    report = {
        "status": "dry_run" if dry_run else "rendered",
        "generation_id": loaded["generation_id"],
        "generated_at": loaded["generated_at"],
        "rows": len(frame),
        "declared_rows": loaded["declared_rows"],
        "duplicate_identities": loaded["duplicate_identities"],
        "shards": loaded["shards"],
        "minimum_rows": minimum_rows,
        "window_days": window_days,
        "public_boundary": boundary,
        "outside_window": len(rows) - len(frame),
        "country_coverage": {
            "classified": classified,
            "unclassified": len(frame) - classified,
            "countries_with_pages": 0,
        },
        "written": [],
    }
    if len(frame) < minimum_rows:
        raise ShowcaseError(
            f"generation {loaded['generation_id']} has {len(frame)} rows, below the "
            f"{minimum_rows}-row floor; refusing to shrink the showcase")
    report["written"] = render_showcase(
        frame, loaded["generation_id"], output_dir,
        feed_digest=None, dry_run=dry_run)
    if not dry_run:
        report["country_coverage"]["countries_with_pages"] = len(
            list((pathlib.Path(output_dir) / "countries").glob("*.md")))
        if compare:
            report["comparison"] = compare_coverage(collector_dir, output_dir, report)
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Render the SearchTern README/country showcase from the private API")
    parser.add_argument("--output-dir", default=".")
    parser.add_argument("--generation", default=None,
                        help="pin a retained generation instead of the current one")
    parser.add_argument("--minimum-rows", type=int, default=None)
    parser.add_argument("--window-days", type=int, default=None,
                        help="README lookback window (default 60, matching the collector)")
    parser.add_argument("--compare", action="store_true",
                        help="also report collector coverage next to the API dataset")
    parser.add_argument("--collector-dir", default=".",
                        help="root of the published collector surface for --compare")
    parser.add_argument("--public-baseline", default=None,
                        help="published feed whose rows are the only ones allowed "
                             f"in public artifacts (default {DEFAULT_BASELINE})")
    parser.add_argument("--allow-missing-countries", action="store_true",
                        help="render without country pages instead of refusing")
    parser.add_argument("--dry-run", action="store_true",
                        help="fetch and validate, write nothing")
    args = parser.parse_args(argv)

    try:
        from generate_listings import _infer_country as infer_country  # noqa: PLC0415
    except Exception as exc:  # noqa: BLE001 - report it, never hide it
        infer_country = None
        if not args.allow_missing_countries:
            print(json.dumps({
                "status": "failed",
                "reason": (f"country inference unavailable ({type(exc).__name__}: {exc}); "
                           "pass --allow-missing-countries to skip country pages"),
            }))
            return 2

    try:
        report = run(output_dir=args.output_dir, generation=args.generation,
                     infer_country=infer_country, dry_run=args.dry_run,
                     minimum_rows=args.minimum_rows, window_days=args.window_days,
                     public_baseline=args.public_baseline,
                     compare=args.compare, collector_dir=args.collector_dir,
                     allow_missing_countries=args.allow_missing_countries)
    except (ShowcaseError, public_eligibility.PublicBoundaryError) as exc:
        print(json.dumps({"status": "failed", "reason": str(exc)}))
        return 1
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
