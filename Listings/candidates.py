"""Durable publication candidates, stored as immutable release assets.

A GitHub Actions concurrency group is not a work queue. The ``feed-publish``
group keeps one running and one pending job; a third run replaces the pending
one, and a cancelled generation job never reaches the publish job at all. The
per-run ``feed-candidate-<run_id>`` artifact is also deleted after a day.

So a completed generation can be left with every immutable asset uploaded, no
pointer moved, and no artifact left to prove it. This module makes the candidate
itself durable: ``release_assets.py candidate --record`` uploads a small
content-addressed record to the release, and ``recover`` replays the newest
record that is still ahead of the live manifest.

A record embeds the two manifests verbatim (they are a few KB) plus every asset
digest, so recovery needs nothing from the original runner: no artifact, no git
commit, no shared volume. Promotion still goes through the same verified
``release_assets.promote`` path; this module only decides *which* candidate to
try and in what order.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import UTC, datetime

CANDIDATE_PREFIX = "candidate-"
CANDIDATE_SUFFIX = ".json"
# Upper bound on records downloaded per recovery run. Names carry the generation
# timestamp, so only records newer than the live pointer are fetched; this cap
# is the pathological case (a long-pending backlog), not the normal path.
RECOVERY_LIMIT = 100
_NAME_STAMP = re.compile(r"-(\d{8}T\d{6}Z)-")


class CandidateError(RuntimeError):
    """A candidate record is missing, malformed, or not usable for promotion."""


def _parse(value) -> datetime | None:
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def canonical_bytes(record: dict) -> bytes:
    """Stable bytes for naming and hashing: sorted keys, no incidental spacing."""
    return json.dumps(record, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def build_record(payload: dict, pages_dir: str, created_at: str | None = None) -> dict:
    """Extend a candidate payload with the manifests a recovery run must replay.

    The manifests are stored as their exact text, not as reserialized JSON: the
    promotion path compares the bytes it writes with the digests recorded here,
    so a round-trip through ``json.load``/``json.dump`` must never be trusted to
    produce the same file.
    """
    manifests = {}
    for name in ("manifest.json", "feed-manifest.json"):
        path = os.path.join(pages_dir, name)
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
        except OSError as exc:
            raise CandidateError(f"candidate is missing {name}: {exc}") from exc
        try:
            text = raw.decode("utf-8")
            parsed = json.loads(text)
        except (UnicodeDecodeError, ValueError) as exc:
            raise CandidateError(f"{name} is not valid JSON: {exc}") from exc
        if not isinstance(parsed, dict):
            raise CandidateError(f"{name} is not an object")
        manifests[name] = {
            "text": text,
            "sha256": hashlib.sha256(raw).hexdigest(),
            "bytes": len(raw),
        }
    record = {
        **payload,
        "manifests": manifests,
        "created_at": created_at or datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
    }
    return record


def asset_name(record: dict) -> str:
    """``candidate-<tier>-<generated_at>-<record sha16>.json``.

    Content-addressed by the whole record, so re-recording the same candidate is
    the same asset name (an idempotent no-op upstream) and two different
    candidates can never overwrite each other.
    """
    tier = "".join(c if c.isalnum() or c in "-_" else "-"
                   for c in str(record.get("tier") or "unknown").lower()) or "unknown"
    stamp = str(record.get("generated_at") or "").strip()
    stamp = "".join(c for c in stamp.replace("-", "").replace(":", "")
                    if c.isalnum() or c in "TZ") or "unknown"
    digest = hashlib.sha256(canonical_bytes(record)).hexdigest()[:16]
    return f"{CANDIDATE_PREFIX}{tier}-{stamp}-{digest}{CANDIDATE_SUFFIX}"


def write_record(record: dict, out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, asset_name(record))
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(canonical_bytes(record).decode("utf-8"))
    return path


def load_record(path: str) -> dict:
    """Read and validate one record before it can be considered for promotion."""
    try:
        with open(path, encoding="utf-8") as handle:
            record = json.load(handle)
    except (OSError, ValueError) as exc:
        raise CandidateError(f"cannot read candidate {path}: {exc}") from exc
    if not isinstance(record, dict):
        raise CandidateError(f"candidate {path} is not an object")
    if parse_timestamp(record.get("generated_at")) is None:
        raise CandidateError(f"candidate {path} has no usable generated_at")
    if not isinstance(record.get("assets"), dict) or not record["assets"]:
        raise CandidateError(f"candidate {path} records no assets")
    manifests = record.get("manifests")
    if not isinstance(manifests, dict):
        raise CandidateError(f"candidate {path} embeds no manifests")
    for name in ("manifest.json", "feed-manifest.json"):
        item = manifests.get(name)
        if not isinstance(item, dict) or not isinstance(item.get("text"), str):
            raise CandidateError(f"candidate {path} is missing {name}")
        body = item["text"].encode("utf-8")
        if hashlib.sha256(body).hexdigest() != item.get("sha256"):
            raise CandidateError(f"candidate {path} {name} digest mismatch")
        if len(body) != item.get("bytes"):
            raise CandidateError(f"candidate {path} {name} size mismatch")
    return record


def parse_timestamp(value) -> datetime | None:
    return _parse(value)


def timestamp_from_name(name: str) -> datetime | None:
    """The generation time encoded in a record's asset name.

    Asset names are sorted by tier first, so sorting names to find the newest
    candidate would prefer ``candidate-all-...`` over ``candidate-light-...``
    even when the light generation is hours newer. Read the stamp instead.
    """
    match = _NAME_STAMP.search(str(name or ""))
    if not match:
        return None
    return _parse(match.group(1)[:4] + "-" + match.group(1)[4:6] + "-"
                  + match.group(1)[6:8] + "T" + match.group(1)[9:11] + ":"
                  + match.group(1)[11:13] + ":" + match.group(1)[13:15] + "Z")


def newest_names(names, live_generated_at=None, limit: int = RECOVERY_LIMIT) -> list[str]:
    """Records newer than ``live_generated_at``, newest first, capped.

    Filtering by the encoded timestamp before downloading keeps recovery to a
    handful of tiny requests even after weeks of accumulated records.
    """
    live = _parse(live_generated_at)
    stamped = []
    for name in names:
        stamp = timestamp_from_name(name)
        if stamp is None:
            continue
        if live is not None and stamp <= live:
            continue
        stamped.append((stamp, str(name)))
    stamped.sort(reverse=True)
    return [name for _, name in stamped[:limit]]


def materialize_manifests(record: dict, directory: str) -> str:
    """Write the embedded manifests so the normal promote path can read them."""
    os.makedirs(directory, exist_ok=True)
    for name, item in record["manifests"].items():
        body = item["text"].encode("utf-8")
        if hashlib.sha256(body).hexdigest() != item["sha256"]:
            raise CandidateError(f"{name} changed since the candidate was recorded")
        with open(os.path.join(directory, name), "wb") as handle:
            handle.write(body)
    return directory


def pending(records: list[dict], live_generated_at) -> list[dict]:
    """Newest-first records that are strictly newer than the live manifest.

    A record with an unusable timestamp is left out rather than guessed at: the
    whole ordering guarantee rests on ``generated_at``. A record whose
    ``generated_at`` equals the live one is already published.
    """
    live = parse_timestamp(live_generated_at)
    ahead = []
    for record in records:
        stamp = parse_timestamp((record or {}).get("generated_at"))
        if stamp is None:
            continue
        if live is not None and stamp <= live:
            continue
        ahead.append((stamp, record))
    # Two generations can share a timestamp; the record digest breaks the tie so
    # selection is deterministic across runs.
    ahead.sort(key=lambda item: (item[0], asset_name(item[1])), reverse=True)
    return [record for _, record in ahead]


def recover(records: list[dict], live_generated_at, promote_one, log=print) -> dict:
    """Promote the newest candidate that is still ahead of the live manifest.

    ``promote_one(record)`` returns ``release_assets.promote``'s summary. A
    candidate whose assets are incomplete raises (or reports an error) and the
    next older candidate is tried: one broken upload must not hide a complete
    generation behind it. A "superseded"/"already published" refusal means the
    live pointer moved while this run was working, so every older record is also
    behind it: stop rather than replay an old feed.
    """
    candidates = pending(records, live_generated_at)
    attempts = []
    for record in candidates:
        label = asset_name(record)
        try:
            result = promote_one(record)
        except Exception as exc:  # noqa: BLE001 - a broken candidate is skipped
            attempts.append({"candidate": label, "promoted": False, "error": str(exc)})
            log(f"  {label}: skipped ({exc})")
            continue
        reason = str(result.get("reason") or "")
        attempts.append({"candidate": label, **result})
        if result.get("promoted"):
            log(f"  {label}: promoted")
            return {"promoted": True, "candidate": label, "attempts": attempts}
        log(f"  {label}: refused ({reason})")
        if "superseded" in reason or "already published" in reason:
            break
    return {
        "promoted": False,
        "reason": "no pending candidate could be promoted",
        "attempts": attempts,
    }
