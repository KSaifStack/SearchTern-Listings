"""Plan and (only with an explicit flag) prune unreferenced feed assets.

Content-addressed assets are never overwritten and never deleted by
publication, which is what keeps an older manifest readable. The cost is that
storage grows by roughly one generation per changed publish. This module
computes which immutable assets no retained manifest references, reports them,
and deletes only when asked.

Safety rules, in order:

1. The two mutable manifests are never deletion candidates.
2. Only names that look content-addressed (``searchtern-``, ``listings-``) or
   candidate records (``candidate-``) are eligible.
3. Anything younger than the grace period is kept, so a publication in flight
   (and a reader that has not refreshed yet) is unaffected.
4. The assets of the live manifests and of the newest N retained candidates are
   always kept, so a rollback target still resolves.
5. Unknown age means keep: the release API is the only source of age here, and
   a missing value must never read as "old".

``plan`` is the default and performs no writes. ``--delete`` is required to
delete, and it refuses without ``--confirm-tag`` matching the tag.
"""

from __future__ import annotations

import argparse
import contextlib
import json
import os
import subprocess
import sys
import time
from datetime import UTC, datetime

import candidates

IMMUTABLE_PREFIXES = ("searchtern-", "listings-")
CANDIDATE_PREFIX = "candidate-"
PROTECTED = ("manifest.json", "feed-manifest.json")
DEFAULT_GRACE_DAYS = 0.25
DEFAULT_KEEP_CANDIDATES = 8
DEFAULT_CANDIDATE_KEEP_DAYS = 1.0


def _parse(value) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def asset_age_days(asset: dict, now: datetime) -> float | None:
    """Age from the release API, or None when the timestamp is unusable."""
    for key in ("created_at", "updated_at"):
        stamp = _parse(asset.get(key))
        if stamp is not None:
            return max(0.0, (now - stamp).total_seconds() / 86400)
    return None


def referenced_by_manifests(payloads) -> set[str]:
    """Asset names named by a shard manifest or a feed manifest."""
    names: set[str] = set()
    for payload in payloads:
        if not isinstance(payload, dict):
            continue
        for shard in payload.get("shards") or []:
            path = str((shard or {}).get("path") or "")
            if path:
                names.add(path.rsplit("/", 1)[-1])
        for entry in (payload.get("published") or {}).values():
            url = str((entry or {}).get("url") or "")
            if url:
                names.add(url.rsplit("/", 1)[-1])
    return names


def newest_records(records, keep_candidates: int = DEFAULT_KEEP_CANDIDATES) -> list[dict]:
    """The newest usable records, ordered by their own generation time.

    Callers list records in asset-name order, which sorts by tier before time,
    so the newest ``all`` record could otherwise lose its protection to an older
    ``light`` one. A record without a usable timestamp protects nothing.
    """
    stamped = []
    for record in records:
        stamp = _parse((record or {}).get("generated_at"))
        if stamp is None:
            continue
        stamped.append((stamp, record))
    stamped.sort(key=lambda item: item[0], reverse=True)
    return [record for _, record in stamped[:keep_candidates]]


def retained_assets(records, keep_candidates: int = DEFAULT_KEEP_CANDIDATES) -> set[str]:
    """Assets of the newest retained candidate records (rollback targets)."""
    names: set[str] = set()
    for record in newest_records(records, keep_candidates):
        names.update(str(name) for name in (record.get("assets") or {}))
    return {name for name in names if name}


def plan_prune(assets, protected_names, now: datetime,
               grace_days: float = DEFAULT_GRACE_DAYS,
               candidate_keep_days: float = DEFAULT_CANDIDATE_KEEP_DAYS) -> dict:
    """Classify release assets into delete / keep, with reasons.

    ``assets`` is the Releases API list. ``protected_names`` is every name a
    retained manifest or retained candidate record needs, plus the mutable
    manifests themselves.
    """
    protected = set(protected_names) | set(PROTECTED)
    delete, keep = [], []
    for asset in assets:
        name = str((asset or {}).get("name") or "")
        if not name:
            continue
        size = asset.get("size")
        size = int(size) if isinstance(size, int) else 0
        entry = {"name": name, "bytes": size}
        if name in protected:
            keep.append({**entry, "reason": "referenced by a retained manifest"})
            continue
        immutable = name.startswith(IMMUTABLE_PREFIXES)
        candidate = name.startswith(CANDIDATE_PREFIX) and name.endswith(".json")
        if not immutable and not candidate:
            keep.append({**entry, "reason": "not a managed asset"})
            continue
        age = asset_age_days(asset, now)
        if age is None:
            keep.append({**entry, "reason": "unknown age"})
            continue
        limit = candidate_keep_days if candidate else grace_days
        if age < limit:
            keep.append({**entry, "reason": f"within {limit:g}-day grace ({age:.1f}d)"})
            continue
        delete.append({**entry, "reason": f"unreferenced for {age:.1f}d"})
    delete.sort(key=lambda item: (item["name"]))
    return {
        "delete": delete,
        "keep": keep,
        "bytes_reclaimed": sum(item["bytes"] for item in delete),
    }


def plan_from_remote(release_payload: dict, records, now: datetime | None = None,
                     keep_candidates: int = DEFAULT_KEEP_CANDIDATES,
                     grace_days: float = DEFAULT_GRACE_DAYS,
                     candidate_keep_days: float = DEFAULT_CANDIDATE_KEEP_DAYS) -> dict:
    """Plan from one Release API payload plus the retained candidate records."""
    now = now or datetime.now(UTC)
    retained = newest_records(records, keep_candidates)
    # A candidate record embeds its manifests, so their references survive even
    # after the mutable pointer has moved on.
    payloads = []
    for record in retained:
        for item in (record.get("manifests") or {}).values():
            text = item.get("text")
            if isinstance(text, str):
                with contextlib.suppress(ValueError):
                    payloads.append(json.loads(text))
    protected = set(PROTECTED)
    protected |= referenced_by_manifests(payloads)
    protected |= retained_assets(records, keep_candidates)
    return plan_prune(release_payload.get("assets") or [], protected, now,
                      grace_days=grace_days, candidate_keep_days=candidate_keep_days)


# ── CLI ──────────────────────────────────────────────────────────────────────

def _run(command: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(command, check=True, capture_output=True, text=True)


def paginate_assets(fetch_page, per_page: int = 100, max_pages: int = 100) -> list[dict]:
    """Read every asset page from the release-assets endpoint.

    The release object embeds an ``assets`` array, but the assets endpoint is
    the documented, paginated source. Retention that only saw the first page
    would treat later assets as absent, so they would keep nothing protected
    and never be reclaimed.
    """
    assets: list[dict] = []
    for page in range(1, max_pages + 1):
        batch = fetch_page(page, per_page)
        if not isinstance(batch, list):
            break
        assets.extend(item for item in batch if isinstance(item, dict))
        if len(batch) < per_page:
            break
    return assets


def asset_id(assets, name: str):
    """Resolve an asset id by name from a freshly read listing, or ``None``."""
    for asset in assets or []:
        if isinstance(asset, dict) and asset.get("name") == name:
            return asset.get("id")
    return None


def _release_payload(repo: str, tag: str) -> dict:
    result = _run(["gh", "api", f"repos/{repo}/releases/tags/{tag}"])
    payload = json.loads(result.stdout or "{}")
    release_id = payload.get("id")
    if not release_id:
        return payload
    try:
        assets = paginate_assets(lambda page, per_page: json.loads(_run([
            "gh", "api",
            f"repos/{repo}/releases/{release_id}/assets?per_page={per_page}&page={page}",
        ]).stdout or "[]"))
    except (subprocess.CalledProcessError, ValueError):
        # The embedded array is still a usable answer; do not fail a dry run.
        return payload
    if assets:
        payload["assets"] = assets
    return payload


def _candidate_names(payload: dict) -> list[str]:
    news = candidates.newest_names(
        (str(asset.get("name")) for asset in payload.get("assets") or []
         if str(asset.get("name") or "").startswith(CANDIDATE_PREFIX)
         and str(asset.get("name") or "").endswith(".json")),
        limit=10_000,
    )
    return news


def _download_candidates(repo: str, tag: str, directory: str, limit: int) -> list[dict]:
    records = []
    for name in _candidate_names(_release_payload(repo, tag))[:limit]:
        try:
            _run(["gh", "release", "download", tag, "--pattern", name,
                  "--dir", directory, "--clobber", "--repo", repo])
            records.append(candidates.load_record(os.path.join(directory, name)))
        except (subprocess.CalledProcessError, candidates.CandidateError) as exc:
            print(f"warning: skipping candidate {name}: {exc}", file=sys.stderr)
    return records


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Plan safe feed-asset pruning.")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY")
                        or "KSaifStack/SearchTern-Listings")
    parser.add_argument("--tag", default=os.environ.get("SEARCHTERN_RELEASE_TAG")
                        or "feed-latest")
    parser.add_argument("--grace-days", type=float, default=DEFAULT_GRACE_DAYS)
    parser.add_argument("--candidate-keep-days", type=float,
                        default=DEFAULT_CANDIDATE_KEEP_DAYS)
    parser.add_argument("--keep-candidates", type=int, default=DEFAULT_KEEP_CANDIDATES)
    parser.add_argument("--delete", action="store_true",
                        help="actually delete the planned assets (default: dry run)")
    parser.add_argument("--confirm-tag", default="",
                        help="required with --delete; must equal --tag")
    parser.add_argument("--json", action="store_true", help="machine-readable plan")
    parser.add_argument("command", nargs="?", choices=("plan",), default="plan",
                        help="only 'plan' exists; deletion is opt-in via --delete")
    args = parser.parse_args(argv)

    if args.delete and args.confirm_tag != args.tag:
        print("refusing to delete without --confirm-tag matching --tag", file=sys.stderr)
        return 2

    import tempfile

    with tempfile.TemporaryDirectory(prefix="searchtern-retention-") as directory:
        records = _download_candidates(args.repo, args.tag, directory,
                                       args.keep_candidates)
        payload = _release_payload(args.repo, args.tag)
    plan = plan_from_remote(payload, records, keep_candidates=args.keep_candidates,
                            grace_days=args.grace_days,
                            candidate_keep_days=args.candidate_keep_days)
    if args.json:
        print(json.dumps(plan, indent=2))
    else:
        print(f"delete {len(plan['delete'])} assets, "
              f"reclaim {plan['bytes_reclaimed']} bytes (dry run={not args.delete})")
        for item in plan["delete"]:
            print(f"  {item['name']}: {item['reason']} ({item['bytes']} bytes)")
        print(f"keep {len(plan['keep'])} assets")

    if not args.delete:
        return 0
    # Delete by the ids from the listing the plan was built from. Re-reading the
    # whole paginated release for every asset made pruning O(n^2) API calls and
    # could exhaust the rate limit before freeing a capped release. Only an id
    # not present in the original listing triggers a refresh.
    ids = {
        str(asset.get("name")): asset.get("id")
        for asset in (payload.get("assets") or [])
        if isinstance(asset, dict)
    }

    def delete_one(item: dict) -> str:
        identifier = ids.get(item["name"])
        if identifier is None:
            fresh = _release_payload(args.repo, args.tag)
            identifier = asset_id(fresh.get("assets") or [], item["name"])
        if identifier is None:
            return f"  {item['name']}: already gone"
        for attempt in range(1, 5):
            try:
                _run(["gh", "api", "-X", "DELETE",
                      f"repos/{args.repo}/releases/assets/{identifier}"])
                return f"deleted {item['name']}"
            except subprocess.CalledProcessError as exc:
                text = " ".join(str(part or "") for part in (
                    getattr(exc, "stderr", ""), getattr(exc, "stdout", ""), exc,
                )).lower()
                if "404" in text or "not found" in text:
                    return f"  {item['name']}: already gone"
                transient = any(marker in text for marker in (
                    "rate limit", "secondary rate", "abuse", "429", "500",
                    "502", "503", "504", "timeout", "timed out", "connection",
                ))
                if transient and attempt < 4:
                    time.sleep(2 * attempt)
                    continue
                raise RuntimeError(
                    f"delete {item['name']} failed: {text.strip() or exc}"
                ) from exc
        raise RuntimeError(f"delete {item['name']} failed after retries")

    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=4) as pool:
        for message in pool.map(delete_one, plan["delete"]):
            print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
