"""Durable candidate discovery: no completed generation becomes unreachable.

The failure these tests model is not a bad manifest; it is a finished generation
whose publish job never ran because GitHub replaced the pending concurrency
slot, cancelled the run, or the publish job failed after the assets were
uploaded. The record lives in the release, not in Actions state, so recovery can
be exercised with no runner and no artifact.
"""

import contextlib
import hashlib
import json
from pathlib import Path

import candidates
import release_assets
from test_release_assets import FakeRelease, make_pages


def record_for(root, pair, generated_at, tier="all"):
    pages = make_pages(root, pair=pair, generated_at=generated_at)
    payload = release_assets.write_candidate(
        str(pages), str(Path(pages) / "candidate"), tier=tier)
    return payload, pages


def promote_one(release, directory):
    """What the CLI does for one record: materialize, then the normal promote."""
    def promote(record):
        pages = candidates.materialize_manifests(record, str(Path(directory) / candidates.asset_name(record)))
        return release_assets.promote(
            record, pages, release.remote(), release.upload,
            current=release.current_manifest(),
            fetch_remote=release.remote,
            fetch_current=release.current_manifest,
            log=lambda *a: None,
        )
    return promote


def upload(release, pages):
    release_assets.upload_assets(str(pages), release.remote(), release.upload,
                                 fetch_remote=release.remote, log=lambda *a: None)


# ── record ───────────────────────────────────────────────────────────────────

def test_record_embeds_the_manifests_byte_for_byte(tmp_path):
    record, pages = record_for(tmp_path, b'["one"]', "2026-12-13T08:00:00Z")
    for name in ("manifest.json", "feed-manifest.json"):
        item = record["manifests"][name]
        assert item["text"].encode("utf-8") == (pages / name).read_bytes()
    assert record["assets"] and record["local_names"]
    assert (Path(pages) / "candidate" / candidates.asset_name(record)).is_file()


def test_record_name_is_content_addressed_and_idempotent(tmp_path):
    first, _ = record_for(tmp_path / "a", b'["one"]', "2026-12-13T08:00:00Z")
    same, _ = record_for(tmp_path / "b", b'["one"]', "2026-12-13T08:00:00Z")
    other, _ = record_for(tmp_path / "c", b'["two"]', "2026-12-13T08:00:00Z")
    assert candidates.asset_name(first) == candidates.asset_name(same)
    assert candidates.asset_name(first) != candidates.asset_name(other)
    assert candidates.asset_name(first).startswith("candidate-all-20261213T080000Z-")


def test_materialized_manifests_keep_their_recorded_digest(tmp_path):
    record, _ = record_for(tmp_path, b'["one"]', "2026-12-13T08:00:00Z")
    pages = candidates.materialize_manifests(record, str(tmp_path / "replay"))
    for name in ("manifest.json", "feed-manifest.json"):
        body = (Path(pages) / name).read_bytes()
        assert len(body) == record["manifests"][name]["bytes"]
        assert record["manifests"][name]["sha256"] == hashlib.sha256(body).hexdigest()


def test_a_tampered_record_is_refused(tmp_path):
    record, _ = record_for(tmp_path, b'["one"]', "2026-12-13T08:00:00Z")
    path = candidates.write_record(record, str(tmp_path / "ledger"))
    payload = json.loads(Path(path).read_text())
    payload["manifests"]["manifest.json"]["text"] = '{"generated_at": "2030-01-01T00:00:00Z"}'
    Path(path).write_text(json.dumps(payload))
    try:
        candidates.load_record(path)
    except candidates.CandidateError as exc:
        assert "digest mismatch" in str(exc)
    else:  # pragma: no cover
        raise AssertionError("a tampered record was accepted")


# ── selection ────────────────────────────────────────────────────────────────

def test_pending_is_strictly_newer_and_newest_first(tmp_path):
    older, _ = record_for(tmp_path / "a", b'["a"]', "2026-12-13T08:00:00Z")
    newer, _ = record_for(tmp_path / "b", b'["b"]', "2026-12-13T10:00:00Z")
    live, _ = record_for(tmp_path / "c", b'["c"]', "2026-12-13T09:00:00Z")
    selected = candidates.pending([older, live, newer], "2026-12-13T09:00:00Z")
    assert [candidates.asset_name(r) for r in selected] == [candidates.asset_name(newer)]


def test_a_record_without_a_usable_timestamp_is_never_guessed_at(tmp_path):
    record, _ = record_for(tmp_path, b'["a"]', "2026-12-13T08:00:00Z")
    record["generated_at"] = "not-a-time"
    assert candidates.pending([record], None) == []


def test_records_are_ordered_by_generation_time_not_by_tier(tmp_path):
    older_all, _ = record_for(tmp_path / "all", b'["a"]', "2026-12-13T08:00:00Z", tier="all")
    newer_light, _ = record_for(tmp_path / "light", b'["l"]', "2026-12-13T10:00:00Z",
                                tier="light")
    names = [candidates.asset_name(older_all), candidates.asset_name(newer_light)]
    # Lexicographic sorting would pick "candidate-all-..." first and miss the
    # newer light generation; the encoded timestamp is the ordering key.
    assert candidates.newest_names(names) == [names[1], names[0]]
    assert candidates.newest_names(names, "2026-12-13T09:00:00Z") == [names[1]]
    assert candidates.newest_names(names, "2026-12-13T10:00:00Z") == []


def test_a_name_without_a_timestamp_is_never_selected(tmp_path):
    record, _ = record_for(tmp_path, b'["a"]', "2026-12-13T08:00:00Z")
    names = [candidates.asset_name(record), "candidate-all-notes.json"]
    assert candidates.newest_names(names) == [candidates.asset_name(record)]


# ── recovery scenarios ───────────────────────────────────────────────────────

def test_a_completed_generation_with_no_publish_run_is_recovered(tmp_path):
    release = FakeRelease()
    live, live_pages = record_for(tmp_path / "live", b'["live"]', "2026-12-13T08:00:00Z")
    upload(release, live_pages)
    promote_one(release, tmp_path)(live)
    assert release.current_manifest()["generated_at"] == "2026-12-13T08:00:00Z"

    # Generation finished and recorded, then its publish job was cancelled.
    pending, pending_pages = record_for(tmp_path / "pending", b'["pending"]',
                                         "2026-12-13T09:00:00Z")
    upload(release, pending_pages)

    summary = candidates.recover(
        [pending], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T09:00:00Z"


def test_a_replacement_cannot_hide_the_newest_completed_candidate(tmp_path):
    """A running, B pending, C replaces B: both records stay recoverable."""
    release = FakeRelease()
    a, a_pages = record_for(tmp_path / "a", b'["a"]', "2026-12-13T08:00:00Z")
    b, b_pages = record_for(tmp_path / "b", b'["b"]', "2026-12-13T09:00:00Z")
    c, c_pages = record_for(tmp_path / "c", b'["c"]', "2026-12-13T10:00:00Z")
    upload(release, a_pages)
    promote_one(release, tmp_path)(a)
    for pages in (b_pages, c_pages):
        upload(release, pages)

    summary = candidates.recover(
        [b, c], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T10:00:00Z"


def test_a_priority_candidate_can_win_while_a_full_publisher_is_active(tmp_path):
    release = FakeRelease()
    active, active_pages = record_for(tmp_path / "active", b'["active"]',
                                      "2026-12-13T09:00:00Z", tier="all")
    upload(release, active_pages)
    promote_one(release, tmp_path)(active)

    priority, priority_pages = record_for(tmp_path / "priority", b'["priority"]',
                                          "2026-12-13T09:10:00Z", tier="light")
    upload(release, priority_pages)
    summary = candidates.recover(
        [active, priority], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T09:10:00Z"


def test_an_old_candidate_finishing_late_cannot_replace_a_newer_one(tmp_path):
    release = FakeRelease()
    newer, newer_pages = record_for(tmp_path / "newer", b'["newer"]',
                                    "2026-12-13T10:00:00Z")
    older, older_pages = record_for(tmp_path / "older", b'["older"]',
                                    "2026-12-13T09:00:00Z")
    for pages in (newer_pages, older_pages):
        upload(release, pages)
    # Completion order is reversed on purpose: the older record is replayed
    # after the newer one is already live.
    promote_one(release, tmp_path)(newer)
    summary = candidates.recover(
        [older, newer], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is False
    assert release.current_manifest()["generated_at"] == "2026-12-13T10:00:00Z"


def test_an_interrupted_upload_is_skipped_in_favour_of_a_complete_candidate(tmp_path):
    release = FakeRelease()
    broken, broken_pages = record_for(tmp_path / "broken", b'["broken"]',
                                      "2026-12-13T10:00:00Z")
    # The shard upload never finished, so the newest record cannot promote.
    complete, complete_pages = record_for(tmp_path / "complete", b'["complete"]',
                                          "2026-12-13T09:30:00Z")
    upload(release, complete_pages)
    summary = candidates.recover(
        [broken, complete], None, promote_one(release, tmp_path),
        log=lambda *a: None)
    assert summary["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T09:30:00Z"
    assert len(summary["attempts"]) == 2


def test_the_same_candidate_promoted_twice_is_a_no_op(tmp_path):
    release = FakeRelease()
    record, pages = record_for(tmp_path, b'["one"]', "2026-12-13T09:00:00Z")
    upload(release, pages)
    promote_one(release, tmp_path)(record)
    live = release.assets["manifest.json"]
    summary = candidates.recover(
        [record, record], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is False
    assert release.assets["manifest.json"] == live


def test_a_torn_pointer_is_repaired_by_the_next_recorded_candidate(tmp_path):
    release = FakeRelease()
    first, first_pages = record_for(tmp_path / "first", b'["first"]',
                                    "2026-12-13T08:00:00Z")
    upload(release, first_pages)
    promote_one(release, tmp_path)(first)
    live = release.assets["manifest.json"]

    second, second_pages = record_for(tmp_path / "second", b'["second"]',
                                      "2026-12-13T09:00:00Z")
    upload(release, second_pages)
    release.fail_on, release.fail_times = "manifest.json", 1
    with contextlib.suppress(RuntimeError):
        promote_one(release, tmp_path)(second)
    assert release.assets["manifest.json"] == live

    release.fail_on, release.fail_times = None, 0
    summary = candidates.recover(
        [first, second], release.current_manifest()["generated_at"],
        promote_one(release, tmp_path), log=lambda *a: None)
    assert summary["promoted"] is True
    assert release.current_manifest()["generated_at"] == "2026-12-13T09:00:00Z"


# ── pointer consistency ──────────────────────────────────────────────────────

def test_matching_manifests_are_consistent():
    ok, reason = release_assets.manifest_consistency(
        {"generated_at": "2026-12-13T09:00:00Z"},
        {"generated_at": "2026-12-13T09:00:00Z"})
    assert ok is True and "same generation" in reason


def test_a_torn_pair_is_detected_in_both_directions():
    feed, shard = "2026-12-13T09:00:00Z", "2026-12-13T08:00:00Z"
    ok, reason = release_assets.manifest_consistency(
        {"generated_at": feed}, {"generated_at": shard})
    assert ok is False and "feed-manifest.json is ahead" in reason
    ok, reason = release_assets.manifest_consistency(
        {"generated_at": shard}, {"generated_at": feed})
    assert ok is False and "manifest.json is ahead" in reason


def test_a_missing_shard_manifest_is_not_consistent():
    ok, reason = release_assets.manifest_consistency(
        {"generated_at": "2026-12-13T09:00:00Z"}, {})
    assert ok is False and "manifest.json is missing" in reason


def test_the_legacy_single_manifest_release_is_not_called_torn():
    ok, reason = release_assets.manifest_consistency(
        {}, {"generated_at": "2026-12-13T09:00:00Z"})
    assert ok is True and "legacy release" in reason
