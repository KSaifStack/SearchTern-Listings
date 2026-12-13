"""End-to-end: a generated directory becomes a durable, recoverable publication.

This is the producer half of the local chain. It uses the real upload, candidate
record, promotion and consistency code against an in-memory release, and starts
from the same ``pages/`` layout generation writes. The consumer half is
``backend/test_pipeline_e2e.py`` in SearchTern; the repositories are separate
installs, so each half is run in its own suite.

Recovery here replays records read back from the release, exactly as
``release_assets.py recover`` does with a downloaded candidate.
"""

import json
from pathlib import Path

import candidates
import release_assets
from test_release_assets import (
    FakeRelease,
    consume_feed_manifest,
    consume_manifest,
    make_pages,
    publish,
)


def download_records(release, live, directory) -> list[dict]:
    names = candidates.newest_names(
        [name for name in release.assets if name.startswith("candidate-")], live
    )
    records = []
    for name in names:
        path = Path(directory) / name
        path.write_bytes(release.assets[name])
        records.append(candidates.load_record(str(path)))
    return records


def promote_one(release, workdir):
    def promote(record):
        candidates.materialize_manifests(record, workdir)
        return release_assets.promote(
            record, workdir, release.remote(), release.upload,
            current=release.current_manifest(), fetch_remote=release.remote,
            fetch_current=release.current_manifest, log=lambda *a: None,
        )

    return promote


def test_a_generation_cancelled_before_promotion_is_recovered_from_its_record(tmp_path):
    """The whole recovery chain: files -> upload -> record -> crash -> promote."""
    pages = make_pages(tmp_path, generated_at="2026-12-13T08:00:00Z")
    release = FakeRelease()
    release_assets.upload_assets(
        str(pages), release.remote(), release.upload, fetch_remote=release.remote
    )
    record = release_assets.write_candidate(
        str(pages), str(Path(pages) / "candidate"), tier="light")
    release.upload(candidates.asset_name(record), Path(
        Path(pages) / "candidate" / candidates.asset_name(record)))

    # The run was cancelled here: every immutable asset exists, the record
    # exists, and neither mutable pointer moved.
    assert "manifest.json" not in release.assets
    assert "feed-manifest.json" not in release.assets
    assert not release.current_manifest()

    records = download_records(release, None, tmp_path)
    assert [candidates.asset_name(r) for r in records] == [candidates.asset_name(record)]
    result = candidates.recover(records, None, promote_one(release, tmp_path), log=lambda *a: None)
    assert result["promoted"] is True

    # Promotion wrote exactly the recorded pair, last.
    shard = consume_manifest(release, release.assets["manifest.json"])
    feed = consume_feed_manifest(release, release.assets["feed-manifest.json"])
    consistent, reason = release_assets.manifest_consistency(feed, shard)
    assert consistent, reason
    assert feed["generated_at"] == shard["generated_at"] == "2026-12-13T08:00:00Z"

    # Recovery is a replay, not a rewrite: the record and its assets survive.
    assert candidates.asset_name(record) in release.assets
    second = candidates.recover(records, "2026-12-13T08:00:00Z",
                                promote_one(release, tmp_path), log=lambda *a: None)
    assert second["promoted"] is False


def test_a_cancel_before_recording_leaves_the_previous_generation_live(tmp_path):
    """Nothing recoverable exists, but nothing published changed either."""
    first_dir = tmp_path / "first"
    first_dir.mkdir()
    pages = make_pages(first_dir, generated_at="2026-12-13T07:00:00Z")
    release = FakeRelease()
    publish(pages, release)

    second_dir = tmp_path / "second"
    second_dir.mkdir()
    second = make_pages(second_dir, pair=b'["new"]', generated_at="2026-12-13T08:00:00Z")
    release_assets.upload_assets(
        str(second), release.remote(), release.upload, fetch_remote=release.remote
    )

    live = release.current_manifest()
    records = download_records(release, live.get("generated_at"), tmp_path)
    assert records == []
    result = candidates.recover(records, live.get("generated_at"),
                                promote_one(release, tmp_path), log=lambda *a: None)
    assert result["promoted"] is False
    assert release.current_manifest()["generated_at"] == "2026-12-13T07:00:00Z"


def test_a_pair_torn_between_the_two_manifest_writes_is_repaired(tmp_path):
    first_dir = tmp_path / "first"
    first_dir.mkdir()
    pages = make_pages(first_dir, generated_at="2026-12-13T07:00:00Z")
    release = FakeRelease()
    publish(pages, release)

    second_dir = tmp_path / "second"
    second_dir.mkdir()
    second = make_pages(second_dir, pair=b'["new"]', generated_at="2026-12-13T08:00:00Z")
    release_assets.upload_assets(
        str(second), release.remote(), release.upload, fetch_remote=release.remote
    )
    record = release_assets.write_candidate(
        str(second), str(second_dir / "candidate"), tier="medium")
    release.upload(candidates.asset_name(record),
                   second_dir / "candidate" / candidates.asset_name(record))

    # Simulate the publisher dying after the first mutable manifest write.
    release.upload("feed-manifest.json", second / "feed-manifest.json")
    torn, _ = release_assets.manifest_consistency(
        json.loads(release.assets["feed-manifest.json"]), release.current_manifest())
    assert torn is False

    records = download_records(release, release.current_manifest()["generated_at"], tmp_path)
    result = candidates.recover(records, release.current_manifest()["generated_at"],
                                promote_one(release, tmp_path), log=lambda *a: None)
    assert result["promoted"] is True
    consistent, reason = release_assets.manifest_consistency(
        json.loads(release.assets["feed-manifest.json"]), release.current_manifest())
    assert consistent, reason
    assert release.current_manifest()["generated_at"] == "2026-12-13T08:00:00Z"


def test_two_candidates_recover_the_newest_complete_generation(tmp_path):
    release = FakeRelease()
    older_dir = tmp_path / "older"
    older_dir.mkdir()
    older = make_pages(older_dir, pair=b'["older"]', generated_at="2026-12-13T06:00:00Z")
    newer_dir = tmp_path / "newer"
    newer_dir.mkdir()
    newer = make_pages(newer_dir, pair=b'["newer"]', generated_at="2026-12-13T09:00:00Z")

    for pages, tier in ((older, "light"), (newer, "medium")):
        release_assets.upload_assets(
            str(pages), release.remote(), release.upload, fetch_remote=release.remote)
        record = release_assets.write_candidate(
            str(pages), str(Path(pages) / "candidate"), tier=tier)
        release.upload(candidates.asset_name(record),
                       Path(pages) / "candidate" / candidates.asset_name(record))

    records = download_records(release, None, tmp_path)
    # Newest first by encoded generation time, not by tier or asset name.
    assert [r["generated_at"] for r in records] == [
        "2026-12-13T09:00:00Z", "2026-12-13T06:00:00Z"]
    result = candidates.recover(records, None, promote_one(release, tmp_path),
                                log=lambda *a: None)
    assert result["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T09:00:00Z"
