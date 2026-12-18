"""Retention: dry-run by default, only positively unreferenced assets.

The release keeps every old generation readable, which means it also keeps every
old generation's bytes. These tests pin the classification rules: the two
mutable pointers and anything a retained manifest references are never deleted,
young or unknown-age assets are kept, and a shared asset survives because *some*
retained generation still needs it.
"""

import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import release_assets
import retention
from test_release_assets import make_pages

NOW = datetime(2026, 12, 13, 12, tzinfo=UTC)


def asset(name, days_old, size=1000):
    created = NOW - timedelta(days=days_old)
    return {"name": name, "size": size,
            "created_at": created.strftime("%Y-%m-%dT%H:%M:%SZ")}


def record_for(root, pair, generated_at, tier="all"):
    pages = make_pages(root, pair=pair, generated_at=generated_at)
    return release_assets.write_candidate(
        str(pages), str(Path(pages) / "candidate"), tier=tier)


def test_manifest_references_shards_and_pair_urls(tmp_path):
    pages = make_pages(tmp_path)
    shard = json.loads((pages / "manifest.json").read_text())
    feed = json.loads((pages / "feed-manifest.json").read_text())
    names = retention.referenced_by_manifests([shard, feed])
    assert shard["shards"][0]["path"].rsplit("/", 1)[-1] in names
    assert feed["published"]["searchtern"]["url"].rsplit("/", 1)[-1] in names


def test_protected_and_young_assets_are_kept():
    assets = [
        asset("manifest.json", 0, 2000),
        asset("feed-manifest.json", 0, 1000),
        asset("searchtern-aaaa.json", 1, 10),
        asset("candidate-all-20261213T080000Z-bbbb.json", 1, 10),
    ]
    plan = retention.plan_prune(assets, set(), NOW, grace_days=7,
                                candidate_keep_days=30)
    assert plan["delete"] == []
    assert plan["bytes_reclaimed"] == 0


def test_only_old_unreferenced_managed_assets_are_deleted():
    assets = [
        asset("searchtern-aaaa.json", 30, 100),
        asset("listings-bbbb.json", 30, 200),
        asset("searchtern-cccc.json", 30, 300),  # referenced below
        asset("candidate-all-20261101T000000Z-dddd.json", 40, 5),
        asset("notes.txt", 90, 999),
    ]
    plan = retention.plan_prune(assets, {"searchtern-cccc.json"}, NOW,
                                grace_days=7, candidate_keep_days=30)
    deleted = {item["name"] for item in plan["delete"]}
    assert deleted == {"searchtern-aaaa.json", "listings-bbbb.json",
                       "candidate-all-20261101T000000Z-dddd.json"}
    assert plan["bytes_reclaimed"] == 305
    kept = {item["name"]: item["reason"] for item in plan["keep"]}
    assert "retained manifest" in kept["searchtern-cccc.json"]
    assert kept["notes.txt"] == "not a managed asset"


def test_unknown_age_is_kept_rather_than_assumed_old():
    assets = [{"name": "searchtern-aaaa.json", "size": 10}]
    plan = retention.plan_prune(assets, set(), NOW)
    assert plan["delete"] == []
    assert plan["keep"][0]["reason"] == "unknown age"


def test_a_shared_asset_survives_while_any_retained_manifest_needs_it(tmp_path):
    old = record_for(tmp_path / "old", b'["same"]', "2026-12-13T06:00:00Z")
    new = record_for(tmp_path / "new", b'["same"]', "2026-12-13T08:00:00Z")
    shared = set(old["assets"]) & set(new["assets"])
    assert shared, "fixture should share the unchanged pair assets"
    payload = {"assets": [asset(name, 30) for name in old["assets"]]}
    # Only the *older* record is retained: the shared bytes must still be kept.
    plan = retention.plan_from_remote(payload, [old], NOW, keep_candidates=1,
                                      grace_days=7)
    protected = {item["name"] for item in plan["keep"]}
    assert shared <= protected
    assert plan["delete"] == []


def test_retained_candidate_limit_decides_what_is_protected(tmp_path):
    records = []
    for hour, pair in ((6, b'["a"]'), (7, b'["b"]'), (8, b'["c"]')):
        records.append(record_for(tmp_path / str(hour), pair,
                                  f"2026-12-13T0{hour}:00:00Z"))
    names = retention.retained_assets(records, keep_candidates=1)
    assert names == set(records[-1]["assets"])
    assert set(records[0]["assets"]) - names


def test_candidate_records_get_their_own_longer_grace():
    assets = [asset("candidate-all-20261201T000000Z-aaaa.json", 10, 5)]
    plan = retention.plan_prune(assets, set(), NOW, grace_days=7,
                                candidate_keep_days=30)
    assert plan["delete"] == []
    assert "30-day grace" in plan["keep"][0]["reason"]


def test_plan_from_remote_reads_references_from_embedded_manifests(tmp_path):
    record = record_for(tmp_path, b'["x"]', "2026-12-13T08:00:00Z")
    assets = [asset(name, 30) for name in record["assets"]]
    plan = retention.plan_from_remote({"assets": assets}, [record], NOW,
                                      keep_candidates=1, grace_days=7)
    assert plan["delete"] == []


def test_live_and_retained_generations_survive_while_an_older_one_is_reclaimed(tmp_path):
    old = record_for(tmp_path / "old", b'["old"]', "2026-12-01T00:00:00Z")
    live = record_for(tmp_path / "live", b'["live"]', "2026-12-13T08:00:00Z")
    unreferenced = "searchtern-" + "f" * 16 + ".json"
    assets = [asset(name, 30) for name in set(old["assets"]) | set(live["assets"])]
    assets.append(asset(unreferenced, 30))
    assets.extend([asset("manifest.json", 0), asset("feed-manifest.json", 0)])
    plan = retention.plan_from_remote({"assets": assets}, [live, old], NOW,
                                      keep_candidates=1, grace_days=7)
    deleted = {item["name"] for item in plan["delete"]}
    shared = set(old["assets"]) & set(live["assets"])
    assert deleted == (set(old["assets"]) - shared) | {unreferenced}
    kept = {item["name"] for item in plan["keep"]}
    assert set(live["assets"]) <= kept
    assert "manifest.json" in kept and "feed-manifest.json" in kept


def test_the_grace_boundary_deletes_at_exactly_seven_days():
    assets = [asset("searchtern-" + "a" * 16 + ".json", 7.0),
              asset("searchtern-" + "b" * 16 + ".json", 6.99)]
    plan = retention.plan_prune(assets, set(), NOW, grace_days=7)
    assert [item["name"] for item in plan["delete"]] == ["searchtern-" + "a" * 16 + ".json"]
    assert "7-day grace" in plan["keep"][0]["reason"]


def test_duplicate_manifest_references_are_deduplicated():
    shard = "shards/searchtern-" + "c" * 16 + ".json.gz"
    manifest = {"shards": [{"path": shard}, {"path": shard}]}
    assert retention.referenced_by_manifests([manifest, manifest]) == {
        shard.rsplit("/", 1)[-1]}


def test_a_malformed_embedded_manifest_is_ignored_without_crashing(tmp_path):
    record = record_for(tmp_path, b'["x"]', "2026-12-13T08:00:00Z")
    record["manifests"]["manifest.json"]["text"] = "{not json"
    assets = [asset(name, 30) for name in record["assets"]]
    plan = retention.plan_from_remote({"assets": assets}, [record], NOW,
                                      keep_candidates=1, grace_days=7)
    # The record's own asset list still protects the files, so a malformed
    # manifest can only make retention more conservative, never less.
    assert plan["delete"] == []


def test_an_incomplete_candidate_is_treated_conservatively():
    assets = [asset("candidate-light-20261213T080000Z-dead.json", 40, 5),
              asset("searchtern-" + "d" * 16 + ".json", 40, 7)]
    incomplete = {"generated_at": "2026-12-13T08:00:00Z",
                  "assets": {"searchtern-" + "d" * 16 + ".json": {}}}
    plan = retention.plan_from_remote({"assets": assets}, [incomplete], NOW,
                                      keep_candidates=1, grace_days=7,
                                      candidate_keep_days=30)
    deleted = {item["name"] for item in plan["delete"]}
    assert deleted == {"candidate-light-20261213T080000Z-dead.json"}
    assert "searchtern-" + "d" * 16 + ".json" in {
        item["name"] for item in plan["keep"]}


def test_a_record_without_a_timestamp_protects_nothing():
    assets = [asset("searchtern-" + "e" * 16 + ".json", 40, 7)]
    record = {"generated_at": "not a timestamp",
              "assets": {"searchtern-" + "e" * 16 + ".json": {}}}
    plan = retention.plan_from_remote({"assets": assets}, [record], NOW,
                                      keep_candidates=1, grace_days=7)
    assert [item["name"] for item in plan["delete"]] == [
        "searchtern-" + "e" * 16 + ".json"]


def test_newest_records_are_ordered_by_generation_time_not_tier(tmp_path):
    older = record_for(tmp_path / "a", b'["a"]', "2026-12-13T06:00:00Z", tier="all")
    newer = record_for(tmp_path / "l", b'["l"]', "2026-12-13T09:00:00Z", tier="light")
    assert retention.newest_records([older, newer], 1) == [newer]


def test_a_manifest_reference_to_a_missing_asset_is_harmless():
    manifest = {"shards": [{"path": "shards/searchtern-" + "1" * 16 + ".json.gz"}]}
    assets = [asset("searchtern-" + "2" * 16 + ".json", 1, 10)]
    plan = retention.plan_prune(assets, retention.referenced_by_manifests([manifest]),
                                NOW, grace_days=7)
    assert plan["delete"] == []


def test_pagination_reads_every_page_and_stops_on_a_short_page():
    pages = {1: [{"id": 1}, {"id": 2}], 2: [{"id": 3}, {"id": 4}], 3: [{"id": 5}]}
    seen = []

    def fetch(page, per_page):
        seen.append((page, per_page))
        return pages.get(page, [])

    assets = retention.paginate_assets(fetch, per_page=2)
    assert [item["id"] for item in assets] == [1, 2, 3, 4, 5]
    assert seen == [(1, 2), (2, 2), (3, 2)]


def test_pagination_stops_on_an_empty_page():
    assets = retention.paginate_assets(lambda page, per: [] if page == 1 else [{"id": 9}],
                                       per_page=2)
    assert assets == []


def test_asset_ids_are_resolved_from_the_fresh_listing():
    assert retention.asset_id([{"name": "a", "id": 1}, {"name": "b", "id": 2}], "b") == 2
    assert retention.asset_id([{"name": "b", "id": 3}], "a") is None
    assert retention.asset_id(None, "a") is None


def test_delete_is_refused_without_the_matching_confirmation_tag():
    assert retention.main(["--delete", "--confirm-tag", "other"]) == 2
