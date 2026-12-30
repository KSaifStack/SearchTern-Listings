"""Showcase stage: fail-closed validation and the artifacts it must not touch."""
import gzip
import hashlib
import json
from datetime import UTC, datetime, timedelta
from pathlib import Path

import api_showcase
import pytest


def _row(identity, company="Acme", location="Austin, TX", link=None):
    return {
        "id": identity,
        "company": company,
        "role": "SWE Intern",
        "location": location,
        "link": link or f"https://boards.greenhouse.io/acme/jobs/{identity}",
        "job_type": "internship",
        "date": datetime.now(UTC).isoformat(),
    }


def _payload(rows, *, generation="gen1-" + "a" * 64, schema=1, complete=True,
             corrupt_digest=False, declared_rows=None):
    body = ("\n".join(json.dumps(row) for row in rows) + "\n").encode()
    digest = hashlib.sha256(body).hexdigest()
    shard = {
        "path": "shards/searchtern-00000-dead.json.gz",
        "rows": len(rows) if declared_rows is None else declared_rows,
        "bytes": len(gzip.compress(body, mtime=0)),
        "sha256": ("0" * 64 if corrupt_digest else digest),
        "sha256_16": ("0" * 16 if corrupt_digest else digest[:16]),
    }
    envelope = {
        "schema_version": schema,
        "generation_id": generation,
        "generated_at": datetime.now(UTC).isoformat(),
        "complete": complete,
        "rows": len(rows),
        "shard_count": 1,
        "manifest": {"schema_version": 1, "generated_at": None, "rows": len(rows),
                     "generation_id": generation, "shards": [shard]},
        "downloads": {shard["path"]: {"url": "https://r2.example/shard.gz",
                                      "generation_id": generation}},
    }
    return json.dumps(envelope).encode(), gzip.compress(body, mtime=0)


def _fetch_factory(envelope, shard_bytes):
    calls = []

    def fetch(url, headers, timeout):
        calls.append((url, headers))
        return shard_bytes if url.startswith("https://r2.example") else envelope

    fetch.calls = calls
    return fetch


def _baseline(tmp_path, rows):
    """A public baseline beside the output dir, so a dry run still writes nothing."""
    path = Path(tmp_path).parent / f"{Path(tmp_path).name}-public-baseline.json"
    path.write_text(json.dumps([{"id": row["id"], "link": row["link"]} for row in rows]))
    return str(path)


def _run(rows, tmp_path, run_kwargs=None, **kwargs):
    envelope, shard = _payload(rows, **kwargs)
    fetch = _fetch_factory(envelope, shard)
    options = {"output_dir": str(tmp_path), "api_url": "https://api.example",
               "token": "t0ken", "fetch": fetch, "minimum_rows": 1,
               "public_baseline": _baseline(tmp_path, rows),
               "infer_country": lambda location: "US"}
    options.update(run_kwargs or {})
    return api_showcase.run(**options), fetch


def test_renders_readme_and_country_pages_only(tmp_path):
    report, fetch = _run([_row("1"), _row("2")], tmp_path)
    assert report["status"] == "rendered"
    assert report["rows"] == 2
    assert (tmp_path / "README.md").is_file()
    assert (tmp_path / "countries" / "US.md").is_file()
    # The publisher keeps these; this stage must never write them.
    assert not (tmp_path / "pages" / "listings.json").exists()
    assert not (tmp_path / "pages" / "feed-manifest.json").exists()
    # The token goes to the API only, never to a signed download URL.
    download_calls = [call for call in fetch.calls if call[0].startswith("https://r2.example")]
    assert download_calls and all("Authorization" not in call[1] for call in download_calls)


def test_generation_marker_is_the_api_generation(tmp_path):
    generation = "gen1-" + "b" * 64
    _run([_row("1")], tmp_path, generation=generation)
    readme = (tmp_path / "README.md").read_text()
    assert generation in readme


@pytest.mark.parametrize("kwargs,fragment", [
    ({"schema": 2}, "schema_version"),
    ({"complete": False}, "not complete"),
    ({"corrupt_digest": True}, "digest"),
    ({"declared_rows": 5}, "rows"),
])
def test_invalid_generations_are_refused(tmp_path, kwargs, fragment):
    with pytest.raises(api_showcase.ShowcaseError) as excinfo:
        _run([_row("1")], tmp_path, **kwargs)
    assert fragment in str(excinfo.value)
    assert not (tmp_path / "README.md").exists()


def test_requested_generation_must_match(tmp_path):
    envelope, shard = _payload([_row("1")])
    fetch = _fetch_factory(envelope, shard)
    with pytest.raises(api_showcase.ShowcaseError, match="different generation"):
        api_showcase.load_generation("https://api.example", "t0ken",
                                     "gen1-" + "c" * 64, fetch=fetch)


def test_non_http_link_is_refused(tmp_path):
    with pytest.raises(api_showcase.ShowcaseError, match="non-http"):
        _run([_row("1", link="javascript:alert(1)")], tmp_path)


def test_duplicate_identities_are_counted_not_rendered_twice(tmp_path):
    report, _ = _run([_row("1"), _row("1", company="Other")], tmp_path)
    assert report["rows"] == 1
    assert report["duplicate_identities"] == 1


def test_failure_leaves_the_previous_showcase_byte_identical(tmp_path):
    (tmp_path / "README.md").write_text("previous showcase")
    with pytest.raises(api_showcase.ShowcaseError):
        _run([_row("1")], tmp_path, corrupt_digest=True)
    assert (tmp_path / "README.md").read_text() == "previous showcase"


def test_below_floor_refuses_to_shrink_the_showcase(tmp_path):
    envelope, shard = _payload([_row("1")])
    with pytest.raises(api_showcase.ShowcaseError, match="below the"):
        api_showcase.run(output_dir=str(tmp_path), api_url="https://api.example",
                         token="t0ken", fetch=_fetch_factory(envelope, shard),
                         minimum_rows=100, allow_missing_countries=True,
                         public_baseline=_baseline(tmp_path, [_row("1")]))
    assert not (tmp_path / "README.md").exists()


def test_missing_configuration_is_refused(monkeypatch, tmp_path):
    monkeypatch.delenv(api_showcase.API_URL_VAR, raising=False)
    monkeypatch.delenv(api_showcase.TOKEN_VAR, raising=False)
    with pytest.raises(api_showcase.ShowcaseError, match="required"):
        api_showcase.run(output_dir=str(tmp_path))


def test_dry_run_writes_nothing(tmp_path):
    envelope, shard = _payload([_row("1")])
    report = api_showcase.run(output_dir=str(tmp_path), api_url="https://api.example",
                              token="t0ken", fetch=_fetch_factory(envelope, shard),
                              minimum_rows=1, dry_run=True, allow_missing_countries=True,
                              public_baseline=_baseline(tmp_path, [_row("1")]))
    assert report["status"] == "dry_run"
    assert list(Path(tmp_path).iterdir()) == []


def test_readme_window_drops_rows_outside_the_lookback(tmp_path):
    old = _row("old")
    old["date"] = (datetime.now(UTC) - timedelta(days=90)).isoformat()
    report, _ = _run([old, _row("fresh")], tmp_path, run_kwargs={"window_days": 60})
    assert report["rows"] == 1
    assert report["outside_window"] == 1
    assert report["window_days"] == 60


def test_unparseable_dates_are_kept_rather_than_guessed_away(tmp_path):
    odd = _row("odd")
    odd["date"] = "not-a-date"
    report, _ = _run([odd], tmp_path, run_kwargs={"window_days": 60})
    assert report["rows"] == 1
    assert report["outside_window"] == 0


def test_window_is_applied_before_the_floor(tmp_path):
    old = _row("old")
    old["date"] = (datetime.now(UTC) - timedelta(days=120)).isoformat()
    with pytest.raises(api_showcase.ShowcaseError, match="below the"):
        _run([old], tmp_path, run_kwargs={"window_days": 60, "minimum_rows": 1})


def test_country_inference_is_required_unless_explicitly_skipped(tmp_path):
    envelope, shard = _payload([_row("1")])
    with pytest.raises(api_showcase.ShowcaseError, match="country inference"):
        api_showcase.run(output_dir=str(tmp_path), api_url="https://api.example",
                         token="t0ken", fetch=_fetch_factory(envelope, shard),
                         minimum_rows=1)
    report = api_showcase.run(output_dir=str(tmp_path), api_url="https://api.example",
                              token="t0ken", fetch=_fetch_factory(envelope, shard),
                              minimum_rows=1, allow_missing_countries=True,
                              public_baseline=_baseline(tmp_path, [_row("1")]))
    assert report["country_coverage"]["countries_with_pages"] == 0


def test_country_coverage_is_reported_not_assumed(tmp_path):
    report, _ = _run([_row("1"), _row("2")], tmp_path)
    assert report["country_coverage"]["classified"] == 2
    assert report["country_coverage"]["unclassified"] == 0
    assert report["country_coverage"]["countries_with_pages"] == 1


def test_pagination_stays_within_the_github_page_limit(tmp_path):
    rows = [_row(f"{i:05d}", location="Remote, United States, North America, Worldwide")
            for i in range(1200)]
    _run(rows, tmp_path)
    pages = sorted((tmp_path / "pages").glob("README-*.md"))
    assert pages, "expected more than one page"
    assert (tmp_path / "README.md").is_file()
    assert max(page.stat().st_size for page in pages) <= 450000


def test_pages_from_a_larger_previous_run_are_removed(tmp_path):
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages" / "README-9.md").write_text("stale page")
    (tmp_path / "countries").mkdir()
    (tmp_path / "countries" / "ZZ.md").write_text("stale country")
    _run([_row("1")], tmp_path)
    assert not (tmp_path / "pages" / "README-9.md").exists()
    assert not (tmp_path / "countries" / "ZZ.md").exists()


def test_comparison_reports_both_surfaces_without_parity_claims(tmp_path):
    collector = tmp_path / "collector"
    (collector / "pages").mkdir(parents=True)
    (collector / "countries").mkdir()
    (collector / "README.md").write_text("page 1")
    (collector / "pages" / "README-2.md").write_text("page 2")
    (collector / "countries" / "US.md").write_text("us")
    (collector / "pages" / "feed-manifest.json").write_text(json.dumps({
        "generated_at": "2026-12-13T07:16:50Z",
        "published": {"searchtern": {"rows": 133194}, "listings": {"rows": 120000}},
    }))
    api_dir = tmp_path / "api"
    report, _ = _run([_row("1")], api_dir)
    comparison = api_showcase.compare_coverage(str(collector), str(api_dir), report)
    assert comparison["collector"]["readme_pages"] == 2
    assert comparison["collector"]["feed_rows"] == 133194
    assert comparison["api"]["readme_pages"] == 1
    assert comparison["differences"]["readme_pages"] == -1
    assert "Not a parity target" in comparison["note"]
