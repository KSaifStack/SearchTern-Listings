"""Safe, digest-aware publication of the rolling feed release.

The feed is a rolling GitHub Release. Every tier regenerates the whole pair, so
most runs produce byte-identical ``searchtern.json`` and ``listings.json`` even
though a handful of rows moved. The old workflow uploaded 1.7 GB with
``gh release upload --clobber`` and then downloaded all of it back to verify:
the upload is the largest step in the pipeline and the download doubles it,
without ever comparing the bytes that were already published.

This module splits publication into two cheap stages:

1. ``upload`` compares each local artifact's SHA-256 and size with the asset
   metadata the Releases API returns (``digest`` and ``size``). Identical assets
   are skipped, changed assets are uploaded, and every uploaded asset must read
   back with the expected digest before it can be promoted.
2. ``promote`` compares the candidate's ``generated_at`` with the version that
   is currently published, refuses a stale or superseded candidate, then
   uploads the two small manifests last, after the large assets verify.

It never trusts an S3 ETag. A missing or malformed remote digest falls back to
downloading and hashing that one asset rather than assuming equality, and a
missing digest does not silently skip an upload.

Asset names are content-addressed (``searchtern-<16hex>.json``,
``listings-00000-<16hex>.json.gz``), so a publication never changes the bytes
behind a name an already-published manifest points at. Only the two small
manifests are mutable pointers, and they are written last, under a serialized
publisher. Nothing here deletes an asset: a candidate that loses the pointer
race keeps every byte its manifest needs.

The CLI is intentionally thin: all decisions live in pure functions so they can
be tested without a network or a release.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime

import candidates
import feed_manifest

DEFAULT_TAG = "feed-latest"
DEFAULT_REPO = "KSaifStack/SearchTern-Listings"
# The workflows run this from `Listings/`, while the feed is written to the
# repository-root `pages/`. Resolve it from the file, never from the cwd.
DEFAULT_PAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pages")

# Large assets plus the shard parts. The two manifests are deliberately absent:
# they are only written by ``promote``, after every asset they reference exists.
UPLOAD_ASSETS = ("searchtern.json", "listings.json")
SHARD_PATTERN = "shards/*.json.gz"
MANIFESTS = ("feed-manifest.json", "manifest.json")

CHUNK = 4 * 1024 * 1024

# Seconds to wait between re-reads of the release asset list after an upload.
# The list lags a successful upload, and four tier workflows write the same
# release concurrently, so one immediate read is not evidence of a failure.
VERIFY_DELAYS = (2, 5, 15)


class ReleaseError(RuntimeError):
    """The release is missing, malformed, or failed verification."""


# ── digests ──────────────────────────────────────────────────────────────────

def sha256_file(path: str, chunk: int = CHUNK) -> tuple[str, int]:
    """Return ``(hex sha256, byte size)`` for one file, streamed."""
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as handle:
        while True:
            block = handle.read(chunk)
            if not block:
                break
            digest.update(block)
            size += len(block)
    return digest.hexdigest(), size


def normalize_digest(value) -> str | None:
    """``sha256:<hex>`` (the API form) or a bare hex digest, or None.

    GitHub returned a ``sha256:`` prefixed digest for release assets. An ETag or
    any other algorithm is not a SHA-256 and must not be compared as one.
    """
    if not isinstance(value, str):
        return None
    text = value.strip().lower()
    if text.startswith("sha256:"):
        text = text.split(":", 1)[1]
    if len(text) != 64 or any(char not in "0123456789abcdef" for char in text):
        return None
    return text


def remote_assets(release_payload: dict) -> dict[str, dict]:
    """Index a Release API payload by asset name."""
    assets = {}
    for asset in release_payload.get("assets") or []:
        name = asset.get("name")
        if not isinstance(name, str) or not name:
            continue
        assets[name] = {
            "bytes": asset.get("size"),
            "digest": normalize_digest(asset.get("digest")),
        }
    return assets


# ── local artifacts ──────────────────────────────────────────────────────────

def published_name(local_name: str, sha256: str) -> str:
    """The immutable release name for one local artifact.

    Shards are already written with their digest in the name (``shards.py``),
    so they keep it; the pair is renamed here. Either way the published name is
    a function of the bytes, which is what makes a published generation
    immutable.
    """
    digest = str(sha256 or "").lower()
    if feed_manifest.content_named(local_name, digest):
        return local_name
    return feed_manifest.content_name(local_name, digest)


def collect_local(pages_dir: str, names=UPLOAD_ASSETS, shard_pattern=SHARD_PATTERN) -> dict[str, dict]:
    """Hash every artifact the release should contain."""
    local: dict[str, dict] = {}
    for name in names:
        path = os.path.join(pages_dir, name)
        if not os.path.isfile(path):
            continue
        digest, size = sha256_file(path)
        local[name] = {"path": path, "sha256": digest, "bytes": size}
    for path in sorted(glob.glob(os.path.join(pages_dir, shard_pattern))):
        name = os.path.basename(path)
        digest, size = sha256_file(path)
        local[name] = {"path": path, "sha256": digest, "bytes": size}
    return local


def published_from_local(local: dict[str, dict]) -> dict[str, dict]:
    """Re-key local artifacts by the immutable name they publish under."""
    published: dict[str, dict] = {}
    for local_name, item in local.items():
        name = published_name(local_name, item["sha256"])
        if name in published:
            raise ReleaseError(
                f"{local_name} and {published[name]['local']} both publish as {name}"
            )
        published[name] = {**item, "local": local_name}
    return published


def collect_published(pages_dir: str, names=UPLOAD_ASSETS,
                      shard_pattern=SHARD_PATTERN) -> dict[str, dict]:
    """Every artifact the release should contain, keyed by its published name."""
    return published_from_local(collect_local(pages_dir, names, shard_pattern))


def _read_json(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def require_manifest_references(pages_dir: str, published: dict[str, dict]) -> None:
    """Both manifests must name the assets this candidate publishes.

    Generation writes content-addressed names and publication derives them
    from the same bytes, so a disagreement means one of them is stale. Promoting
    it would point readers at an asset nobody uploaded, so refuse before any
    write instead of discovering it during verification.
    """
    by_local = {item["local"]: name for name, item in published.items()}
    problems = []
    feed = _read_json(os.path.join(pages_dir, "feed-manifest.json"))
    for logical, local_name in (("listings", "listings.json"),
                                ("searchtern", "searchtern.json")):
        url = str(((feed.get("published") or {}).get(logical) or {}).get("url") or "")
        if not url:
            continue
        expected = by_local.get(local_name)
        if expected and url.rsplit("/", 1)[-1] != expected:
            problems.append(
                f"feed-manifest published.{logical}.url does not name {expected}")
    shard_manifest = _read_json(os.path.join(pages_dir, "manifest.json"))
    for shard in shard_manifest.get("shards") or []:
        name = str((shard or {}).get("path") or "").rsplit("/", 1)[-1]
        if name and name not in published:
            problems.append(f"manifest.json references unpublished {name}")
    if problems:
        raise ReleaseError("candidate manifest references: " + ", ".join(problems))


def plan_uploads(local: dict[str, dict], remote: dict[str, dict]) -> list[dict]:
    """Decide per asset: ``skip``, ``upload``, or ``verify``.

    ``verify`` means the API has no usable digest, so the only safe cheap option
    is to download that asset and hash it. Skipping on a missing digest would
    accept unverified bytes; uploading on one would throw away the bytes that
    may already be correct.
    """
    plan = []
    for name, item in sorted(local.items()):
        published = remote.get(name)
        if published is None:
            plan.append({"name": name, "action": "upload", "reason": "missing"})
            continue
        if published.get("bytes") is not None and int(published["bytes"]) != int(item["bytes"]):
            plan.append({"name": name, "action": "upload", "reason": "size"})
            continue
        digest = published.get("digest")
        if digest is None:
            plan.append({"name": name, "action": "verify", "reason": "no-digest"})
            continue
        if digest != item["sha256"]:
            plan.append({"name": name, "action": "upload", "reason": "digest"})
            continue
        plan.append({"name": name, "action": "skip", "reason": "identical"})
    return plan


# ── publication ──────────────────────────────────────────────────────────────

def upload_assets(
    pages_dir: str,
    remote: dict[str, dict],
    upload,
    fetch_remote=None,
    download_and_hash=None,
    log=print,
    sleep=time.sleep,
) -> dict:
    """Skip identical assets, upload changed ones, then verify what landed.

    ``upload(name, path)``, ``fetch_remote()`` and ``download_and_hash(name)``
    are injected so tests exercise the failure paths without GitHub.
    """
    assets = collect_published(pages_dir)
    if not assets:
        raise ReleaseError(f"no feed assets found under {pages_dir}")

    summary = {"uploaded": [], "skipped": [], "verified": [], "bytes_uploaded": 0}
    for item in plan_uploads(assets, remote):
        name = item["name"]
        if item["action"] == "verify":
            if download_and_hash is None:
                # No downloader available: upload rather than trust unknown bytes.
                action = "upload"
                summary["verified"].append(name)
            else:
                actual = download_and_hash(name)
                action = "skip" if actual == assets[name]["sha256"] else "upload"
                summary["verified"].append(name)
        else:
            action = item["action"]

        if action == "skip":
            summary["skipped"].append(name)
            log(f"  {name}: identical, upload skipped ({item['reason']})")
            continue
        upload(name, assets[name]["path"])
        summary["uploaded"].append(name)
        summary["bytes_uploaded"] += int(assets[name]["bytes"])
        log(f"  {name}: uploaded ({item['reason']})")

    if fetch_remote is not None:
        # The asset list is eventually consistent and other tier workflows are
        # writing the same release at the same time, so a single immediate read
        # reports a just-uploaded asset as missing. Re-read with backoff before
        # declaring a publication broken: a false miss here skips the commit
        # step, which is how the README and country pages silently stopped
        # updating while generation itself kept succeeding.
        pending = list(summary["uploaded"])
        published: dict = {}
        for attempt in range(len(VERIFY_DELAYS) + 1):
            published = fetch_remote()
            pending = [name for name in pending
                       if not _matches(assets[name], published.get(name))]
            if not pending:
                break
            if attempt < len(VERIFY_DELAYS):
                sleep(VERIFY_DELAYS[attempt])
        # Only uploaded bytes need the API to prove them. A verified asset was
        # already hashed from a fresh download; the API may still have no
        # digest for it, and demanding one would fail a correct skip.
        for name in pending:
            _require_match(name, assets[name], published.get(name))
    return summary


def _matches(local: dict, published: dict | None) -> bool:
    """Whether the release already holds exactly these bytes."""
    if published is None:
        return False
    digest = published.get("digest")
    if digest is None or digest != local["sha256"]:
        return False
    return (published.get("bytes") is None
            or int(published["bytes"]) == int(local["bytes"]))


def _require_match(name: str, local: dict, published: dict | None) -> None:
    if published is None:
        raise ReleaseError(f"{name}: missing from the release after upload")
    digest = published.get("digest")
    if digest is None:
        raise ReleaseError(f"{name}: release did not report a digest after upload")
    if digest != local["sha256"]:
        raise ReleaseError(
            f"{name}: published digest {digest[:12]} != local {local['sha256'][:12]}"
        )
    if published.get("bytes") is not None and int(published["bytes"]) != int(local["bytes"]):
        raise ReleaseError(
            f"{name}: published size {published['bytes']} != local {local['bytes']}"
        )


# ── promotion ────────────────────────────────────────────────────────────────

def parse_timestamp(value) -> datetime | None:
    """Parse an ISO-8601 timestamp, returning UTC-aware or None."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip().replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=UTC)


def promotion_decision(candidate_generated_at, current_generated_at) -> tuple[bool, str]:
    """Whether this candidate may replace the published feed, and why.

    An unparseable candidate timestamp is refused: without it the publisher
    cannot prove the candidate is newer than what is live, and publishing a
    possibly older generation is worse than waiting for the next run. A
    candidate older than or equal to the current one is superseded/unchanged.
    """
    candidate = parse_timestamp(candidate_generated_at)
    if candidate is None:
        return False, "candidate has no usable generated_at"
    if current_generated_at not in (None, "") and parse_timestamp(current_generated_at) is None:
        # A published manifest without a usable timestamp cannot be ordered
        # against the candidate. Refuse rather than risk replacing a newer
        # feed with an older one; the next clean run resolves it.
        return False, "published manifest has no usable generated_at"
    current = parse_timestamp(current_generated_at)
    if current is not None:
        if candidate < current:
            return False, "superseded by a newer generation"
        if candidate == current:
            return False, "already published"
    return True, "newer"


def promote(
    candidate: dict,
    pages_dir: str,
    remote: dict[str, dict],
    upload,
    current: dict | None = None,
    fetch_remote=None,
    fetch_current=None,
    log=print,
) -> dict:
    """Promote a verified candidate by writing the manifests last.

    Refuses before any write when the candidate is not newer than ``current`` or
    when any referenced large asset is missing or does not match its recorded
    digest. The shard/pair assets must already be in the release; this function
    only writes ``feed-manifest.json`` and ``manifest.json``.

    ``fetch_current`` re-reads the pointer after the asset check: verifying a
    generation hashes hundreds of megabytes, long enough for another publisher
    to move the manifest, so the newest-candidate decision is made again at the
    last moment before any write.
    """
    allowed, reason = promotion_decision(
        candidate.get("generated_at"), (current or {}).get("generated_at")
    )
    if not allowed:
        log(f"  promotion refused: {reason}")
        return {"promoted": False, "reason": reason}

    recorded = candidate.get("assets") or {}
    missing = []
    for name, expected in sorted(recorded.items()):
        published = remote.get(name)
        if published is None:
            missing.append(f"{name} (missing)")
            continue
        digest = published.get("digest")
        if digest is None:
            # A missing API digest cannot prove the asset, so it is unsafe to
            # point the manifest at it. The upload stage records digests after
            # verifying, so a healthy run never reaches this branch.
            missing.append(f"{name} (no digest)")
            continue
        if digest != expected.get("sha256"):
            missing.append(f"{name} (digest mismatch)")
        elif published.get("bytes") is not None and int(published["bytes"]) != int(expected.get("bytes")):
            missing.append(f"{name} (size mismatch)")
    if missing:
        raise ReleaseError("cannot promote an incomplete asset set: " + ", ".join(missing))

    if fetch_current is not None:
        allowed, reason = promotion_decision(
            candidate.get("generated_at"), (fetch_current() or {}).get("generated_at")
        )
        if not allowed:
            log(f"  promotion refused after re-check: {reason}")
            return {"promoted": False, "reason": reason}

    # feed-manifest.json describes the generation for the repository surface;
    # manifest.json is what downstream ingestion reads. Write it last, so a
    # consumer can never see a manifest before its assets exist.
    for name in MANIFESTS:
        path = os.path.join(pages_dir, name)
        if not os.path.isfile(path):
            raise ReleaseError(f"candidate is missing {name}")
        upload(name, path)
        log(f"  {name}: promoted")

    if fetch_remote is not None:
        published = fetch_remote()
        for name in MANIFESTS:
            digest, size = sha256_file(os.path.join(pages_dir, name))
            _require_match(name, {"sha256": digest, "bytes": size}, published.get(name))
    return {"promoted": True, "reason": reason, "generated_at": candidate.get("generated_at")}


# ── candidate file ───────────────────────────────────────────────────────────

def write_candidate(pages_dir: str, out_dir: str, tier: str) -> dict:
    """Record the candidate's identity and asset digests for the publish job.

    The publish job only downloads this small file plus the two manifests: a
    fresh runner cannot see the generation job's filesystem, and shipping 1.7 GB
    through an Actions artifact would cost more than the release upload it is
    supposed to replace. The manifests already name the content-addressed
    assets, so promote copies them verbatim.
    """
    manifest_path = os.path.join(pages_dir, "manifest.json")
    try:
        with open(manifest_path, encoding="utf-8") as handle:
            manifest = json.load(handle)
    except (OSError, ValueError) as exc:
        raise ReleaseError(f"cannot read {manifest_path}: {exc}") from exc

    local = collect_local(pages_dir)
    if "searchtern.json" not in local or "listings.json" not in local:
        raise ReleaseError("candidate did not produce both feed artifacts")
    assets = published_from_local(local)
    require_manifest_references(pages_dir, assets)

    os.makedirs(out_dir, exist_ok=True)
    for name in MANIFESTS:
        source = os.path.join(pages_dir, name)
        if not os.path.isfile(source):
            raise ReleaseError(f"candidate is missing {name}")
        with open(source, "rb") as src, open(os.path.join(out_dir, name), "wb") as dst:
            dst.write(src.read())

    payload = {
        "tier": tier,
        "generated_at": manifest.get("generated_at"),
        "rows": manifest.get("rows"),
        "assets": {
            name: {"sha256": item["sha256"], "bytes": item["bytes"]}
            for name, item in sorted(assets.items())
        },
        "local_names": {item["local"]: name for name, item in assets.items()},
    }
    # The embedded manifests are what makes a candidate recoverable after the
    # runner, the Actions artifact, and the pending concurrency slot are gone.
    record = candidates.build_record(payload, pages_dir)
    with open(os.path.join(out_dir, "publish-candidate.json"), "w", encoding="utf-8") as handle:
        json.dump(record, handle, indent=2, sort_keys=True)
    candidates.write_record(record, out_dir)
    return record


# ── pointer consistency ──────────────────────────────────────────────────────

def manifest_consistency(feed_manifest_payload, shard_manifest_payload) -> tuple[bool, str]:
    """Whether the two mutable manifests describe one generation.

    ``feed-manifest.json`` is the repository-surface description; the shard
    ``manifest.json`` is what downstream ingestion reads. Promotion writes the
    feed manifest first and the shard manifest last, so a torn promotion can
    leave the surface one generation ahead. Comparing ``generated_at`` detects
    that state instead of assuming the pair is atomic.
    """
    feed_payload = feed_manifest_payload or {}
    shard_payload = shard_manifest_payload or {}
    if not feed_payload and shard_payload:
        # Releases published before the two-manifest protocol have only the
        # shard manifest. That is a known legacy state, not a torn promotion:
        # promotion writes the feed manifest, it never deletes it.
        if parse_timestamp(shard_payload.get("generated_at")) is None:
            return False, "manifest.json has no usable generated_at"
        return True, "legacy release: feed-manifest.json is not published yet"
    feed = parse_timestamp(feed_payload.get("generated_at"))
    shard = parse_timestamp(shard_payload.get("generated_at"))
    if shard is None:
        return False, "manifest.json is missing or has no usable generated_at"
    if feed is None:
        return False, "feed-manifest.json has no usable generated_at"
    if feed == shard:
        return True, "both manifests describe the same generation"
    newer = "feed-manifest.json" if feed > shard else "manifest.json"
    return False, (
        f"{newer} is ahead of the other manifest; the last promotion was torn "
        "and must be replayed"
    )


# ── CLI ──────────────────────────────────────────────────────────────────────

def _run(command: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(command, check=True, capture_output=True, text=True)


def _release_payload(repo: str, tag: str) -> dict:
    result = _run(["gh", "api", f"repos/{repo}/releases/tags/{tag}"])
    return json.loads(result.stdout or "{}")


def release_uploader(repo: str, tag: str, run=None, clobber=MANIFESTS):
    """An ``upload(name, path)`` that publishes ``path`` *as* ``name``.

    ``gh release upload`` takes the asset name from the file's basename and has
    no ``--name`` flag, so uploading the generator's path published
    ``searchtern.json`` while every manifest referenced
    ``searchtern-<digest>.json``. The upload succeeded and the verification then
    failed against a name nobody had written. Stage a copy that carries the
    requested name instead; identical bytes are what the digest covers, so the
    content-addressed name stays truthful.
    """
    runner = run or _run

    def upload(name: str, path: str) -> None:
        try:
            _send(name, path)
        except subprocess.CalledProcessError as exc:
            # Never clobber a content-addressed name. The name is a function of
            # the bytes, so an asset that already exists is already the right
            # content, and `--clobber` deletes it out from under whichever
            # other tier workflow is uploading the same generation. That race
            # is what makes a run report "missing from the release after
            # upload" for bytes it just wrote.
            if not _already_exists(exc):
                raise

    def command_for(name: str, path: str) -> list[str]:
        command = ["gh", "release", "upload", tag, path]
        # The manifests are the only mutable names: they are the pointer, and a
        # promotion must replace them. Everything else is content-addressed, so
        # replacing it would delete bytes that are already correct.
        if name in clobber:
            command.append("--clobber")
        return command + ["--repo", repo]

    def _send(name: str, path: str) -> None:
        if os.path.basename(path) == name:
            runner(command_for(name, path))
            return
        with tempfile.TemporaryDirectory(prefix="searchtern-upload-") as directory:
            staged = os.path.join(directory, name)
            shutil.copyfile(path, staged)
            runner(command_for(name, staged))

    return upload


def _already_exists(exc: subprocess.CalledProcessError) -> bool:
    """Whether an upload failed only because the asset is already published."""
    text = " ".join(str(part or "") for part in (
        getattr(exc, "stderr", ""), getattr(exc, "stdout", ""), exc,
    )).lower()
    return "already_exists" in text or "already exists" in text


def _cli_upload(repo: str, tag: str, pages_dir: str) -> int:
    upload = release_uploader(repo, tag)

    def download_and_hash(name: str) -> str:
        import tempfile

        with tempfile.TemporaryDirectory(prefix="searchtern-verify-") as directory:
            _run(["gh", "release", "download", tag, "--pattern", name,
                  "--dir", directory, "--clobber", "--repo", repo])
            return sha256_file(os.path.join(directory, name))[0]

    summary = upload_assets(
        pages_dir,
        remote_assets(_release_payload(repo, tag)),
        upload,
        fetch_remote=lambda: remote_assets(_release_payload(repo, tag)),
        download_and_hash=download_and_hash,
    )
    print(json.dumps(summary, indent=2))
    return 0


def _published_manifest(repo: str, tag: str) -> dict:
    """The manifest currently live, or ``{}`` when none is readable."""
    import tempfile

    with tempfile.TemporaryDirectory(prefix="searchtern-current-") as directory:
        try:
            _run(["gh", "release", "download", tag, "--pattern", "manifest.json",
                  "--dir", directory, "--clobber", "--repo", repo])
        except subprocess.CalledProcessError:
            # No published manifest yet: the first candidate may promote.
            return {}
        try:
            with open(os.path.join(directory, "manifest.json"), encoding="utf-8") as handle:
                payload = json.load(handle)
        except (OSError, ValueError) as exc:
            # Refusing forever would deadlock every future run on one corrupt
            # pointer; a verified candidate replacing it is the recovery path.
            print(f"warning: live manifest is unreadable ({exc}); it will be replaced",
                  file=sys.stderr)
            return {}
        return payload if isinstance(payload, dict) else {}


def _cli_promote(repo: str, tag: str, candidate_path: str, pages_dir: str) -> int:
    with open(candidate_path, encoding="utf-8") as handle:
        candidate = json.load(handle)

    upload = release_uploader(repo, tag)

    summary = promote(
        candidate,
        pages_dir,
        remote_assets(_release_payload(repo, tag)),
        upload,
        current=_published_manifest(repo, tag),
        fetch_remote=lambda: remote_assets(_release_payload(repo, tag)),
        fetch_current=lambda: _published_manifest(repo, tag),
    )
    print(json.dumps(summary, indent=2))
    # A refused candidate is a deliberate outcome (superseded or unchanged),
    # not a failed run: the workflow stays green and the summary says why.
    return 0


def _cli_record_candidate(repo: str, tag: str, out_dir: str, record: dict) -> str:
    """Upload the small record as an immutable asset, once.

    No ``--clobber``: the name is content-addressed, so a second upload of the
    same candidate is already correct and a different candidate has a different
    name.
    """
    name = candidates.asset_name(record)
    if name in remote_assets(_release_payload(repo, tag)):
        return name
    _run(["gh", "release", "upload", tag, os.path.join(out_dir, name),
          "--repo", repo])
    return name


def _cli_recover(repo: str, tag: str, log=print) -> int:
    """Replay the newest recorded candidate that is ahead of the live pointer."""
    import tempfile

    live = _published_manifest(repo, tag)
    names = candidates.newest_names(
        (str(asset.get("name")) for asset in _release_payload(repo, tag).get("assets") or []
         if str(asset.get("name") or "").startswith(candidates.CANDIDATE_PREFIX)
         and str(asset.get("name") or "").endswith(candidates.CANDIDATE_SUFFIX)),
        live.get("generated_at"),
    )
    if not names:
        print(json.dumps({"promoted": False, "reason": "no candidate records"}))
        return 0

    upload = release_uploader(repo, tag)

    with tempfile.TemporaryDirectory(prefix="searchtern-recovery-") as directory:
        records = []
        for name in names:
            try:
                _run(["gh", "release", "download", tag, "--pattern", name,
                      "--dir", directory, "--clobber", "--repo", repo])
                records.append(candidates.load_record(os.path.join(directory, name)))
            except (subprocess.CalledProcessError, candidates.CandidateError) as exc:
                print(f"warning: skipping candidate {name}: {exc}", file=sys.stderr)

        def promote_one(record: dict) -> dict:
            gen_dir = os.path.join(directory, "gen-" + candidates.asset_name(record))
            candidates.materialize_manifests(record, gen_dir)
            return promote(
                record,
                gen_dir,
                remote_assets(_release_payload(repo, tag)),
                upload,
                current=live,
                fetch_remote=lambda: remote_assets(_release_payload(repo, tag)),
                fetch_current=lambda: _published_manifest(repo, tag),
                log=log,
            )

        summary = candidates.recover(records, live.get("generated_at"),
                                     promote_one, log=log)
    print(json.dumps(summary, indent=2, default=str))
    return 0


def _download_manifest(repo: str, tag: str, name: str, directory: str) -> bytes:
    _run(["gh", "release", "download", tag, "--pattern", name,
          "--dir", directory, "--clobber", "--repo", repo])
    with open(os.path.join(directory, name), "rb") as handle:
        return handle.read()


def _cli_status(repo: str, tag: str) -> int:
    """Report both mutable pointers and whether they describe one generation."""
    import tempfile

    with tempfile.TemporaryDirectory(prefix="searchtern-status-") as directory:
        bodies = {}
        for name in MANIFESTS:
            try:
                bodies[name] = _download_manifest(repo, tag, name, directory)
            except subprocess.CalledProcessError:
                bodies[name] = b""
    payloads = {}
    for name, body in bodies.items():
        try:
            payloads[name] = json.loads(body) if body else {}
        except ValueError:
            payloads[name] = {}
    consistent, reason = manifest_consistency(payloads.get("feed-manifest.json"),
                                              payloads.get("manifest.json"))
    report = {
        "consistent": consistent,
        "reason": reason,
        "manifests": {
            name: {
                "generated_at": payloads.get(name, {}).get("generated_at"),
                "sha256": hashlib.sha256(bodies[name]).hexdigest() if bodies[name] else None,
                "bytes": len(bodies[name]),
            }
            for name in MANIFESTS
        },
    }
    print(json.dumps(report, indent=2))
    return 0 if consistent else 1


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Publish feed release assets safely.")
    parser.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY") or DEFAULT_REPO)
    parser.add_argument("--tag", default=DEFAULT_TAG)
    sub = parser.add_subparsers(dest="command", required=True)

    upload = sub.add_parser("upload", help="skip identical assets and upload changed ones")
    upload.add_argument("--pages", default=DEFAULT_PAGES)

    candidate = sub.add_parser("candidate", help="write the small publish-candidate file")
    candidate.add_argument("--pages", default=DEFAULT_PAGES)
    candidate.add_argument("--out", required=True)
    candidate.add_argument("--tier", required=True)
    candidate.add_argument("--record", action="store_true",
                           help="upload the candidate record as an immutable asset")

    promote_cmd = sub.add_parser("promote", help="promote a verified candidate, manifests last")
    promote_cmd.add_argument("--candidate", required=True)
    promote_cmd.add_argument("--pages", required=True)

    sub.add_parser("recover", help="promote the newest recorded candidate ahead of live")
    sub.add_parser("status", help="compare the two mutable manifests")

    args = parser.parse_args(argv)
    try:
        if args.command == "upload":
            return _cli_upload(args.repo, args.tag, args.pages)
        if args.command == "candidate":
            payload = write_candidate(args.pages, args.out, args.tier)
            summary = {"candidate": payload["generated_at"],
                       "assets": len(payload["assets"]),
                       "record": candidates.asset_name(payload)}
            if args.record:
                summary["record"] = _cli_record_candidate(
                    args.repo, args.tag, args.out, payload)
            print(json.dumps(summary))
            return 0
        if args.command == "recover":
            return _cli_recover(args.repo, args.tag)
        if args.command == "status":
            return _cli_status(args.repo, args.tag)
        return _cli_promote(args.repo, args.tag, args.candidate, args.pages)
    except (ReleaseError, candidates.CandidateError, subprocess.CalledProcessError) as exc:
        print(f"release publication failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
