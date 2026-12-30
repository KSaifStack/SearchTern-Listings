"""Publication safety: immutable names, no partial manifest, no lost bytes."""
import gzip
import hashlib
import json
from pathlib import Path

import pytest
import release_assets

# ── fixtures ─────────────────────────────────────────────────────────────────

def make_pages(root, pair=b'["same"]', shards=("00000",),
               generated_at="2026-12-13T07:00:00Z"):
    """A generation directory laid out the way generation writes it."""
    pages = Path(root) / "pages"
    pages.mkdir(parents=True)
    (pages / "searchtern.json").write_bytes(pair)
    (pages / "listings.json").write_bytes(pair)
    shard_dir = pages / "shards"
    shard_dir.mkdir()
    entries = []
    for suffix in shards:
        raw = gzip.compress(b"{}\n", mtime=0)
        digest = hashlib.sha256(raw).hexdigest()[:16]
        name = f"listings-{suffix}-{digest}.json.gz"
        (shard_dir / name).write_bytes(raw)
        entries.append({"path": f"shards/{name}", "rows": 1, "bytes": len(raw),
                        "sha256_16": hashlib.sha256(b"{}\n").hexdigest()[:16]})
    (pages / "manifest.json").write_text(json.dumps({
        "generated_at": generated_at, "rows": len(entries), "shards": entries,
    }), encoding="utf-8")
    pair_digest = hashlib.sha256(pair).hexdigest()
    (pages / "feed-manifest.json").write_text(json.dumps({
        "generated_at": generated_at,
        "published": {
            logical: {
                "rows": 1,
                "bytes": len(pair),
                "sha256": pair_digest,
                "url": ("https://github.com/o/r/releases/download/t/"
                        f"{logical}-{pair_digest[:16]}.json"),
            }
            for logical in ("listings", "searchtern")
        },
    }), encoding="utf-8")
    return pages


class FakeRelease:
    """An in-memory release that refuses to change the bytes behind a name."""

    def __init__(self):
        self.assets = {}
        self.uploads = []
        self.fail_on = None
        self.fail_times = 0

    def remote(self):
        return release_assets.remote_assets({"assets": [
            {"name": name, "size": len(body),
             "digest": "sha256:" + hashlib.sha256(body).hexdigest()}
            for name, body in self.assets.items()
        ]})

    def upload(self, name, path):
        if self.fail_on == name and self.fail_times:
            self.fail_times -= 1
            raise RuntimeError(f"network died uploading {name}")
        body = Path(path).read_bytes()
        # The two manifests are the only mutable pointers in the protocol.
        if (name in self.assets and self.assets[name] != body
                and name not in release_assets.MANIFESTS):
            raise AssertionError(f"immutable asset {name} was overwritten")
        self.assets[name] = body
        self.uploads.append(name)

    def current_manifest(self):
        body = self.assets.get("manifest.json")
        return json.loads(body) if body else {}


def publish(pages, release, tier="medium"):
    candidate_dir = Path(pages) / "candidate"
    summary = release_assets.upload_assets(
        str(pages), release.remote(), release.upload, fetch_remote=release.remote)
    candidate = release_assets.write_candidate(str(pages), str(candidate_dir), tier)
    result = release_assets.promote(
        candidate, str(candidate_dir), release.remote(), release.upload,
        current=release.current_manifest(), fetch_remote=release.remote,
        fetch_current=release.current_manifest, log=lambda *a: None)
    return summary, candidate, result


def consume_manifest(release, body):
    """A consumer reading one manifest: every referenced asset must resolve."""
    manifest = json.loads(body)
    rows = 0
    for shard in manifest["shards"]:
        name = shard["path"].rsplit("/", 1)[-1]
        raw = release.assets[name]
        content = gzip.decompress(raw)
        assert hashlib.sha256(content).hexdigest()[:16] == shard["sha256_16"]
        if isinstance(shard.get("bytes"), int):
            assert len(raw) == shard["bytes"]
        rows += sum(1 for line in content.splitlines() if line.strip())
    assert rows == manifest["rows"]
    return manifest


def consume_feed_manifest(release, body):
    """A consumer reading the pair URLs: the bytes must match the digest."""
    payload = json.loads(body)
    for logical in ("listings", "searchtern"):
        entry = payload["published"][logical]
        raw = release.assets[entry["url"].rsplit("/", 1)[-1]]
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
        assert len(raw) == entry["bytes"]
    return payload


def local_for(pages):
    return release_assets.collect_local(str(pages))


def published_for(pages):
    return release_assets.collect_published(str(pages))


def remote_from(assets):
    return {name: {"bytes": item["bytes"], "digest": item["sha256"]}
            for name, item in assets.items()}


def name_for(assets, local_name):
    return next(name for name, item in assets.items() if item["local"] == local_name)


# ── content addressing ───────────────────────────────────────────────────────

def test_published_names_carry_the_digest_of_their_bytes(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    for name, item in assets.items():
        assert item["sha256"][:16] in name, (name, item)
    searchtern = name_for(assets, "searchtern.json")
    assert searchtern.startswith("searchtern-") and searchtern.endswith(".json")
    shard_local = next(n for n in local_for(pages) if n.startswith("listings-0"))
    assert name_for(assets, shard_local).endswith(".json.gz")


def test_pair_and_shards_are_named_from_the_published_bytes(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    for name, item in assets.items():
        digest = item["sha256"][:16]
        assert digest in name, (name, item)
        assert name == release_assets.published_name(item["local"], item["sha256"])


def test_a_renamed_shard_keeps_its_existing_digest_name(tmp_path):
    assert release_assets.published_name(
        "listings-00000-abcdef0123456789.json.gz", "abcdef0123456789" + "0" * 48
    ) == "listings-00000-abcdef0123456789.json.gz"


def test_pair_names_disagreeing_with_the_manifest_are_refused(tmp_path):
    pages = make_pages(tmp_path)
    feed = json.loads((pages / "feed-manifest.json").read_text())
    feed["published"]["searchtern"]["url"] = (
        "https://github.com/o/r/releases/download/t/searchtern.json")
    (pages / "feed-manifest.json").write_text(json.dumps(feed), encoding="utf-8")
    with pytest.raises(release_assets.ReleaseError, match="does not name searchtern-"):
        release_assets.write_candidate(str(pages), str(pages.parent / "candidate"), tier="all")


def test_a_manifest_naming_an_unpublished_shard_is_refused(tmp_path):
    pages = make_pages(tmp_path)
    manifest = json.loads((pages / "manifest.json").read_text())
    manifest["shards"][0]["path"] = "shards/listings-00000.json.gz"
    (pages / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    with pytest.raises(release_assets.ReleaseError, match="unpublished listings-00000.json.gz"):
        release_assets.write_candidate(str(pages), str(pages.parent / "candidate"), tier="all")


def test_candidate_records_the_published_name_for_every_asset(tmp_path):
    pages = make_pages(tmp_path)
    payload = release_assets.write_candidate(str(pages), str(pages.parent / "candidate"),
                                             tier="all")
    assets = published_for(pages)
    assert set(payload["assets"]) == set(assets)
    assert payload["local_names"]["searchtern.json"] == name_for(assets, "searchtern.json")


# ── planning ─────────────────────────────────────────────────────────────────

def test_identical_asset_is_skipped_by_api_digest(tmp_path):
    assets = published_for(make_pages(tmp_path))
    plan = {item["name"]: item
            for item in release_assets.plan_uploads(assets, remote_from(assets))}
    name = name_for(assets, "searchtern.json")
    assert plan[name]["action"] == "skip"
    assert plan[name]["reason"] == "identical"
    assert all(item["action"] == "skip" for item in plan.values())


def test_changed_bytes_upload_only_that_asset(tmp_path):
    assets = published_for(make_pages(tmp_path))
    remote = remote_from(assets)
    listings = name_for(assets, "listings.json")
    remote[listings]["digest"] = "0" * 64
    plan = {item["name"]: item for item in release_assets.plan_uploads(assets, remote)}
    assert plan[listings]["action"] == "upload"
    assert plan[name_for(assets, "searchtern.json")]["action"] == "skip"


def test_missing_asset_and_size_change_are_uploads(tmp_path):
    assets = published_for(make_pages(tmp_path))
    remote = remote_from(assets)
    searchtern = name_for(assets, "searchtern.json")
    listings = name_for(assets, "listings.json")
    remote.pop(searchtern)
    remote[listings]["bytes"] += 1
    plan = {item["name"]: item for item in release_assets.plan_uploads(assets, remote)}
    assert plan[searchtern]["reason"] == "missing"
    assert plan[listings]["reason"] == "size"


def test_missing_digest_is_verified_not_trusted(tmp_path):
    assets = published_for(make_pages(tmp_path))
    remote = remote_from(assets)
    searchtern = name_for(assets, "searchtern.json")
    remote[searchtern]["digest"] = None
    plan = {item["name"]: item for item in release_assets.plan_uploads(assets, remote)}
    assert plan[searchtern]["action"] == "verify"
    assert plan[searchtern]["reason"] == "no-digest"


def test_etag_is_not_a_sha256():
    assert release_assets.normalize_digest('W/"abc123"') is None
    assert release_assets.normalize_digest("md5:abc") is None
    assert release_assets.normalize_digest("sha256:" + "A" * 64) == "a" * 64


# ── upload ───────────────────────────────────────────────────────────────────

def test_matching_digest_never_downloads_the_asset(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    downloads = []
    summary = release_assets.upload_assets(
        str(pages), remote_from(assets),
        upload=lambda *a: pytest.fail("must not upload"),
        download_and_hash=lambda name: downloads.append(name) or assets[name]["sha256"],
    )
    assert downloads == []
    assert summary["uploaded"] == []


def test_missing_digest_falls_back_to_downloading_and_skips_when_equal(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    remote = remote_from(assets)
    name = name_for(assets, "searchtern.json")
    remote[name]["digest"] = None
    summary = release_assets.upload_assets(
        str(pages), remote,
        upload=lambda *a: pytest.fail("identical bytes must not be uploaded"),
        download_and_hash=lambda _name: assets[name]["sha256"],
    )
    assert name in summary["verified"]
    assert name in summary["skipped"]


def test_missing_digest_with_different_bytes_uploads(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    remote = remote_from(assets)
    name = name_for(assets, "searchtern.json")
    remote[name]["digest"] = None
    uploaded = []
    summary = release_assets.upload_assets(
        str(pages), remote, upload=lambda n, path: uploaded.append(n),
        download_and_hash=lambda _name: "f" * 64,
    )
    assert uploaded == [name]
    assert summary["bytes_uploaded"] == assets[name]["bytes"]


def test_every_uploaded_asset_must_read_back_with_the_same_digest(tmp_path):
    pages = make_pages(tmp_path)
    assets = published_for(pages)
    remote = remote_from(assets)
    remote[name_for(assets, "listings.json")]["digest"] = "0" * 64
    published = remote_from(assets)
    published[name_for(assets, "listings.json")]["digest"] = "1" * 64
    with pytest.raises(release_assets.ReleaseError, match="published digest"):
        release_assets.upload_assets(
            str(pages), remote, upload=lambda *a: None,
            fetch_remote=lambda: published)


# ── immutability (items 1 and 2) ─────────────────────────────────────────────

def test_publishing_a_new_generation_never_changes_old_bytes(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    old_names = set(release.assets)

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    summary, _candidate, result = publish(second, release)

    assert result["promoted"] is True
    assert old_names <= set(release.assets), "an old asset was removed or renamed"
    # The pair changed, so it must have been uploaded under new names; the
    # old pair bytes are still readable under their old names.
    assert name_for(published_for(second), "searchtern.json") in summary["uploaded"]
    for name in old_names:
        if name.endswith(".json") and name not in release_assets.MANIFESTS:
            assert hashlib.sha256(release.assets[name]).hexdigest()[:16] in name


def test_an_old_manifest_stays_usable_throughout_a_new_publication(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    old_manifest = release.assets["manifest.json"]
    old_feed_manifest = release.assets["feed-manifest.json"]
    consume_manifest(release, old_manifest)
    consume_feed_manifest(release, old_feed_manifest)

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    candidate_dir = Path(second) / "candidate"
    # Stage 1: upload the new pair and shards. Nothing about the old
    # generation may change.
    release_assets.upload_assets(str(second), release.remote(), release.upload,
                                 fetch_remote=release.remote)
    consume_manifest(release, old_manifest)
    consume_feed_manifest(release, old_feed_manifest)
    assert release.assets["manifest.json"] == old_manifest

    # Stage 2: the first manifest is promoted; downstream still reads the old
    # one, and every asset it points at is still there.
    candidate = release_assets.write_candidate(str(second), str(candidate_dir), tier="all")
    wrote = []

    def upload_until_manifest_json(name, path):
        if name == "manifest.json":
            consume_manifest(release, old_manifest)
        release.upload(name, path)
        wrote.append(name)

    result = release_assets.promote(
        candidate, str(candidate_dir), release.remote(), upload_until_manifest_json,
        current=release.current_manifest(), fetch_current=dict,
        log=lambda *a: None)
    assert result["promoted"] is True
    assert wrote == ["feed-manifest.json", "manifest.json"]
    consume_manifest(release, old_manifest)
    consume_manifest(release, release.assets["manifest.json"])


def test_no_publication_ever_deletes_an_asset(tmp_path):
    release = FakeRelease()
    for index, moment in enumerate(("08:00:00", "09:00:00", "10:00:00")):
        pages = make_pages(tmp_path / f"gen{index}", pair=f'["gen{index}"]'.encode(),
                           generated_at=f"2026-12-13T{moment}Z")
        publish(pages, release)
    # Three generations of pair, one shard: identical shard bytes dedupe to a
    # single immutable name, which is the point of naming by content.
    published = [n for n in release.assets if n not in release_assets.MANIFESTS]
    assert len(published) == 7
    assert len([n for n in published if n.startswith("searchtern-")]) == 3


# ── promotion ordering and refusal ───────────────────────────────────────────

def candidate_for(pages, generated_at="2026-12-13T08:00:00Z", drop_timestamp=False):
    out = Path(pages) / "candidate"
    payload = release_assets.write_candidate(str(pages), str(out), tier="medium")
    if drop_timestamp:
        payload.pop("generated_at", None)
    else:
        payload["generated_at"] = generated_at
    return payload


def promote(pages, candidate, remote, current, fetch_current=None):
    uploaded = []
    result = release_assets.promote(
        candidate, str(Path(pages) / "candidate"), remote,
        upload=lambda name, path: uploaded.append(name),
        current=current, fetch_current=fetch_current, log=lambda *a: None)
    return result, uploaded


def test_newer_candidate_promotes_manifests_last(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)),
                               {"generated_at": "2026-12-13T07:00:00Z"})
    assert result["promoted"] is True
    assert uploaded == ["feed-manifest.json", "manifest.json"]


def test_older_candidate_is_superseded_and_writes_nothing(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages, "2026-12-13T06:00:00Z")
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)),
                               {"generated_at": "2026-12-13T07:00:00Z"})
    assert result == {"promoted": False, "reason": "superseded by a newer generation"}
    assert uploaded == []


def test_equal_candidate_is_already_published(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)),
                               {"generated_at": candidate["generated_at"]})
    assert result["promoted"] is False
    assert result["reason"] == "already published"
    assert uploaded == []


def test_unorderable_current_manifest_blocks_promotion(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)),
                               {"generated_at": "not a timestamp"})
    assert result["promoted"] is False
    assert "no usable generated_at" in result["reason"]
    assert uploaded == []


def test_candidate_without_a_timestamp_is_refused(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages, drop_timestamp=True)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)), {})
    assert result["promoted"] is False
    assert "no usable generated_at" in result["reason"]
    assert uploaded == []


def test_missing_published_manifest_allows_the_first_publication(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)), {})
    assert result["promoted"] is True
    assert uploaded == ["feed-manifest.json", "manifest.json"]


def test_incomplete_asset_set_cannot_be_promoted(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    assets = published_for(pages)
    remote = remote_from(assets)
    shard_local = next(n for n in local_for(pages) if n.startswith("listings-0"))
    remote.pop(name_for(assets, shard_local))
    with pytest.raises(release_assets.ReleaseError, match="incomplete asset set"):
        promote(pages, candidate, remote, {"generated_at": "2026-12-13T07:00:00Z"})


def test_asset_with_changed_digest_blocks_promotion(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    assets = published_for(pages)
    remote = remote_from(assets)
    remote[name_for(assets, "searchtern.json")]["digest"] = "9" * 64
    with pytest.raises(release_assets.ReleaseError, match="digest mismatch"):
        promote(pages, candidate, remote, {"generated_at": "2026-12-13T07:00:00Z"})


def test_asset_without_a_digest_blocks_promotion(tmp_path):
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    assets = published_for(pages)
    remote = remote_from(assets)
    remote[name_for(assets, "searchtern.json")]["digest"] = None
    with pytest.raises(release_assets.ReleaseError, match="no digest"):
        promote(pages, candidate, remote, {"generated_at": "2026-12-13T07:00:00Z"})


# ── adversarial: interrupted upload ──────────────────────────────────────────

def test_interrupted_upload_leaves_the_live_manifest_usable_and_resumes(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    live = release.assets["manifest.json"]

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    assets = published_for(second)
    victim = name_for(assets, "searchtern.json")
    release.fail_on = victim
    release.fail_times = 1
    with pytest.raises(RuntimeError, match="network died"):
        release_assets.upload_assets(str(second), release.remote(), release.upload,
                                     fetch_remote=release.remote)

    assert release.assets["manifest.json"] == live
    consume_manifest(release, live)
    assert victim not in release.assets

    # Recovery: the next upload re-plans and sends only what is missing.
    before = len(release.uploads)
    summary = release_assets.upload_assets(str(second), release.remote(), release.upload,
                                           fetch_remote=release.remote)
    assert summary["uploaded"] == [victim]
    assert len(release.uploads) == before + 1
    assert release.assets["manifest.json"] == live
    consume_manifest(release, live)


# ── adversarial: stale manifests ─────────────────────────────────────────────

def test_a_stale_candidate_cannot_replace_a_newer_live_manifest(tmp_path):
    release = FakeRelease()
    fresh = make_pages(tmp_path / "gen1", pair=b'["new"]',
                       generated_at="2026-12-13T10:00:00Z")
    publish(fresh, release)
    live = release.assets["manifest.json"]

    stale = make_pages(tmp_path / "gen2", pair=b'["old"]',
                       generated_at="2026-12-13T09:00:00Z")
    summary, candidate, result = publish(stale, release)

    assert result["promoted"] is False
    assert "superseded" in result["reason"]
    assert release.assets["manifest.json"] == live
    assert summary["uploaded"], "the stale run still uploaded immutable assets"
    consume_manifest(release, live)


def test_an_unreadable_live_manifest_does_not_deadlock_publication(tmp_path):
    """A corrupt pointer must be replaceable, or every future run refuses."""
    pages = make_pages(tmp_path)
    candidate = candidate_for(pages)
    result, uploaded = promote(pages, candidate, remote_from(published_for(pages)),
                               release_assets._read_json("/nonexistent/manifest.json"))
    assert result["promoted"] is True
    assert uploaded == ["feed-manifest.json", "manifest.json"]


def test_a_timestamp_that_is_not_iso_8601_is_refused():
    assert release_assets.parse_timestamp("not a timestamp") is None
    assert release_assets.parse_timestamp("") is None
    allowed, reason = release_assets.promotion_decision(
        "2026-12-13T09:00:00Z", "garbage")
    assert allowed is False
    assert "published manifest has no usable" in reason


# ── adversarial: concurrent publishers ───────────────────────────────────────

def test_a_publisher_overtaken_while_verifying_writes_nothing(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    first_candidate = candidate_for(first, "2026-12-13T08:00:00Z")
    stale_current = release.current_manifest()
    old_manifest = release.assets["manifest.json"]

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    publish(second, release)
    live = release.assets["manifest.json"]

    result, uploaded = promote(
        first, first_candidate, remote_from(published_for(first)),
        current=stale_current, fetch_current=release.current_manifest)
    assert result["promoted"] is False
    assert "already published" in result["reason"] or "superseded" in result["reason"]
    assert uploaded == []
    assert release.assets["manifest.json"] == live
    # The loser's assets are still there, so nothing it needed was lost.
    consume_manifest(release, live)
    consume_manifest(release, old_manifest)


def test_a_replacement_cannot_lose_a_pending_candidates_assets(tmp_path):
    release = FakeRelease()
    pending = make_pages(tmp_path / "pending", pair=b'["pending"]',
                         generated_at="2026-12-13T09:00:00Z")
    # The pending generation uploads but has not promoted yet.
    release_assets.upload_assets(str(pending), release.remote(), release.upload,
                                 fetch_remote=release.remote)
    pending_manifest = release_assets.write_candidate(
        str(pending), str(Path(pending) / "candidate"), tier="all")
    pending_assets = set(pending_manifest["assets"])
    assert pending_assets <= set(release.assets)

    # A newer generation publishes over it.
    newer = make_pages(tmp_path / "newer", pair=b'["newer"]',
                       generated_at="2026-12-13T10:00:00Z")
    publish(newer, release)

    for name in pending_assets:
        assert name in release.assets, f"{name} was lost by a replacement"
    # And the pending candidate can still promote if it becomes the newest.
    result = release_assets.promote(
        pending_manifest, str(Path(pending) / "candidate"), release.remote(),
        release.upload, current={"generated_at": "2026-12-13T08:30:00Z"},
        log=lambda *a: None)
    assert result["promoted"] is True
    consume_manifest(release, release.assets["manifest.json"])


# ── adversarial: recovery from a torn promotion ──────────────────────────────

def test_a_promotion_that_dies_between_manifests_keeps_the_old_feed_live(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    live = release.assets["manifest.json"]

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    summary, candidate, _ = publish(second, release)
    live = release.assets["manifest.json"]

    release.fail_on = "manifest.json"
    release.fail_times = 1
    with pytest.raises(RuntimeError, match="network died"):
        release_assets.promote(
            {**candidate, "generated_at": "2026-12-13T10:00:00Z"},
            str(Path(second) / "candidate"), release.remote(), release.upload,
            current={"generated_at": "2026-12-13T09:00:00Z"},
            fetch_current=lambda: {"generated_at": "2026-12-13T09:00:00Z"},
            log=lambda *a: None)

    # Downstream still reads the previous manifest, which is whole.
    assert release.assets["manifest.json"] == live
    consume_manifest(release, live)

    # The next run repairs the surface by promoting a newer candidate.
    result = release_assets.promote(
        {**candidate, "generated_at": "2026-12-13T10:00:00Z"},
        str(Path(second) / "candidate"), release.remote(), release.upload,
        current={"generated_at": "2026-12-13T09:00:00Z"},
        fetch_current=lambda: {"generated_at": "2026-12-13T09:00:00Z"},
        log=lambda *a: None)
    assert result["promoted"] is True
    consume_manifest(release, release.assets["manifest.json"])


def test_a_failed_asset_check_leaves_the_pointer_untouched_and_recovery_works(tmp_path):
    release = FakeRelease()
    first = make_pages(tmp_path / "gen1", pair=b'["first"]',
                       generated_at="2026-12-13T08:00:00Z")
    publish(first, release)
    live = release.assets["manifest.json"]

    second = make_pages(tmp_path / "gen2", pair=b'["second"]',
                        generated_at="2026-12-13T09:00:00Z")
    candidate = candidate_for(second, "2026-12-13T10:00:00Z")
    assets = published_for(second)
    # The shard never landed, so the candidate is incomplete.
    partial = remote_from(assets)
    partial.pop(name_for(assets, next(n for n in local_for(second)
                                     if n.startswith("listings-0"))))
    with pytest.raises(release_assets.ReleaseError, match="incomplete asset set"):
        release_assets.promote(candidate, str(Path(second) / "candidate"), partial,
                               release.upload, current=release.current_manifest(),
                               log=lambda *a: None)
    assert release.assets["manifest.json"] == live

    release_assets.upload_assets(str(second), release.remote(), release.upload,
                                 fetch_remote=release.remote)
    result = release_assets.promote(
        candidate, str(Path(second) / "candidate"), release.remote(), release.upload,
        current=release.current_manifest(), fetch_current=release.current_manifest,
        log=lambda *a: None)
    assert result["promoted"] is True
    consume_manifest(release, release.assets["manifest.json"])


# ── candidate file ───────────────────────────────────────────────────────────

def test_candidate_records_every_asset_digest_and_the_manifests(tmp_path):
    pages = make_pages(tmp_path)
    payload = release_assets.write_candidate(str(pages), str(pages.parent / "candidate"),
                                             tier="all")
    assert payload["tier"] == "all"
    assert payload["generated_at"] == "2026-12-13T07:00:00Z"
    out = pages.parent / "candidate"
    assert (out / "manifest.json").is_file()
    assert (out / "feed-manifest.json").is_file()
    assert (out / "publish-candidate.json").is_file()


def test_the_default_pages_directory_is_the_repository_pages_not_the_cwd():
    assert release_assets.DEFAULT_PAGES.endswith("pages")
    assert release_assets.DEFAULT_PAGES != "pages"


def test_candidate_refuses_a_manifest_pointing_at_absent_artifacts(tmp_path):
    pages = make_pages(tmp_path)
    (pages / "listings.json").unlink()
    with pytest.raises(release_assets.ReleaseError, match="both feed artifacts"):
        release_assets.write_candidate(str(pages), str(pages.parent / "candidate"), tier="light")


# ── the published name is the one the manifest references ────────────────────

def test_upload_publishes_the_requested_name_not_the_local_basename(tmp_path):
    """`gh release upload` takes an asset name from the file's basename and has
    no --name flag, so uploading the local path published `searchtern.json`
    while every manifest referenced `searchtern-<digest>.json`."""
    source = tmp_path / "searchtern.json"
    source.write_bytes(b'["rows"]')
    commands = []

    def run(command):
        commands.append(command)
        staged = Path(command[4])
        # The uploaded file carries the requested name and the exact bytes.
        assert staged.name == "searchtern-deadbeefdeadbeef.json"
        assert staged.read_bytes() == b'["rows"]'
        assert staged != source

    upload = release_assets.release_uploader("o/r", "feed-latest", run=run)
    upload("searchtern-deadbeefdeadbeef.json", str(source))

    assert len(commands) == 1
    assert commands[0][:4] == ["gh", "release", "upload", "feed-latest"]
    assert commands[0][-2:] == ["--repo", "o/r"]


def test_upload_uses_the_original_path_when_names_already_match(tmp_path):
    source = tmp_path / "manifest.json"
    source.write_bytes(b"{}")
    commands = []
    upload = release_assets.release_uploader("o/r", "t", run=commands.append)
    upload("manifest.json", str(source))
    # The manifests are the pointer, so promotion must replace them. Content-
    # addressed names are never clobbered, or one tier deletes another's bytes.
    assert commands == [["gh", "release", "upload", "t", str(source),
                         "--clobber", "--repo", "o/r"]]


def test_content_addressed_publication_publishes_the_names_its_manifests_use(tmp_path):
    """The regression: every asset name in the release is the content-addressed
    name the promoted manifests reference, so a consumer resolves each one."""
    pages = make_pages(tmp_path)
    release = FakeRelease()

    release_assets.upload_assets(
        str(pages), release.remote(), release.upload, fetch_remote=release.remote)
    candidate = release_assets.write_candidate(str(pages), str(pages / "c"), "light")
    result = release_assets.promote(
        candidate, str(pages), release.remote(), release.upload,
        current={}, fetch_remote=release.remote, log=lambda *a: None)

    assert result["promoted"] is True
    published = release_assets.collect_published(str(pages))
    # No asset landed under a local basename the manifests never reference.
    assert set(release.assets) == set(published) | {"manifest.json", "feed-manifest.json"}
    consume_manifest(release, release.assets["manifest.json"])
    consume_feed_manifest(release, release.assets["feed-manifest.json"])


# ── publication must survive a lagging asset list and a concurrent uploader ───

def test_verification_rereads_the_release_before_failing(tmp_path):
    """One immediate read after upload is not evidence of a failed publication.

    The assets endpoint is eventually consistent and four tier workflows write
    the same release, so a run that read once would fail on bytes it had just
    uploaded and skip the commit step that refreshes the README.
    """
    import release_assets

    pages = make_pages(tmp_path)
    remote = remote_from(published_for(pages))
    reads = []

    def fetch():
        reads.append(1)
        return {} if len(reads) == 1 else dict(remote)

    slept = []
    summary = release_assets.upload_assets(
        str(pages), {}, lambda name, path: None,
        fetch_remote=fetch, sleep=slept.append,
    )
    assert len(reads) == 2, "verification must re-read rather than trust one miss"
    assert slept and slept[0] > 0
    assert summary["uploaded"], summary


def test_upload_never_clobbers_a_content_addressed_asset(tmp_path):
    """`--clobber` deletes bytes another tier workflow is publishing.

    An existing content-addressed asset is already the correct content, so the
    upload must not ask GitHub to replace it, and the 422 that results is a
    success rather than a failed publication.
    """
    import subprocess

    import release_assets

    commands = []

    def runner(command):
        commands.append(command)
        raise subprocess.CalledProcessError(1, command, stderr="HTTP 422 already_exists")

    upload = release_assets.release_uploader("owner/repo", "feed-latest", run=runner)
    source = tmp_path / "listings.json"
    source.write_bytes(b"rows")
    upload("listings-0123456789abcdef.json", str(source))

    assert commands, "expected an upload attempt"
    assert all("--clobber" not in " ".join(command) for command in commands)
    assert commands[0][-3:] == ["--repo", "owner/repo"] or "--repo" in commands[0]
