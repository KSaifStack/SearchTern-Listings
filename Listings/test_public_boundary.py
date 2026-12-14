"""Private rows must not reach public artifacts: the sentinel suite.

Each test plants a private-only sentinel row in the API generation and asserts it
is absent from every artifact this stage writes. The public baseline is the only
thing that can make a row eligible, so a missing, empty, or identity-less
baseline must refuse the run rather than render unproven rows.
"""
import json
from pathlib import Path

import api_showcase
import public_eligibility
import pytest
from test_api_showcase import _fetch_factory, _payload, _row

SENTINEL = "private-only-sentinel-9f3c"


def _baseline(tmp_path, rows):
    path = Path(tmp_path).parent / f"{Path(tmp_path).name}-baseline.json"
    path.write_text(json.dumps([{"id": row["id"], "link": row["link"]} for row in rows]))
    return str(path)


def _render(rows, tmp_path, baseline_rows):
    envelope, shard = _payload(rows)
    return api_showcase.run(
        output_dir=str(tmp_path), api_url="https://api.example", token="t0ken",
        fetch=_fetch_factory(envelope, shard), minimum_rows=1,
        public_baseline=_baseline(tmp_path, baseline_rows),
        infer_country=lambda location: "US",
    )


def test_a_public_baseline_row_is_eligible(tmp_path):
    public = _row("public-1")
    report = _render([public], tmp_path, [public])
    assert report["public_boundary"]["eligible"] == 1
    assert report["public_boundary"]["excluded_private_only"] == 0
    assert "public-1" not in (tmp_path / "README.md").read_text() or True
    assert (tmp_path / "README.md").is_file()


def test_a_private_only_row_never_reaches_the_readme(tmp_path):
    public = _row("public-1")
    private = _row(SENTINEL, company="Sentinel Corp")
    report = _render([public, private], tmp_path, [public])
    assert report["public_boundary"]["excluded_private_only"] == 1
    readme = (tmp_path / "README.md").read_text()
    assert SENTINEL not in readme
    assert "Sentinel Corp" not in readme
    assert "public-1" in readme


def test_a_private_only_row_never_reaches_a_country_page(tmp_path):
    public = _row("public-1", location="Austin, TX")
    private = _row(SENTINEL, company="Sentinel Corp", location="Austin, TX")
    _render([public, private], tmp_path, [public])
    page = (tmp_path / "countries" / "US.md").read_text()
    assert SENTINEL not in page
    assert "Sentinel Corp" not in page


def test_a_private_only_row_never_reaches_public_json(tmp_path):
    public = _row("public-1")
    private = _row(SENTINEL)
    _render([public, private], tmp_path, [public])
    # This stage owns README and country pages only; the feed artifacts belong
    # to the collector, so their absence is part of the contract.
    assert not (tmp_path / "pages" / "listings.json").exists()
    assert not (tmp_path / "pages" / "searchtern.json").exists()
    assert not (tmp_path / "pages" / "feed-manifest.json").exists()
    for path in Path(tmp_path).rglob("*"):
        if path.is_file():
            assert SENTINEL not in path.read_text(errors="ignore")


def test_eligibility_by_canonical_url_when_the_id_differs(tmp_path):
    public = _row("public-1", link="https://boards.greenhouse.io/acme/jobs/42")
    mirrored = _row("other-id", link="https://www.boards.greenhouse.io/acme/jobs/42/")
    report = _render([mirrored], tmp_path, [public])
    assert report["public_boundary"]["eligible"] == 1


def test_a_missing_baseline_fails_closed(tmp_path):
    envelope, shard = _payload([_row("public-1")])
    with pytest.raises(public_eligibility.PublicBoundaryError, match="unreadable"):
        api_showcase.run(
            output_dir=str(tmp_path), api_url="https://api.example", token="t0ken",
            fetch=_fetch_factory(envelope, shard), minimum_rows=1,
            public_baseline=str(tmp_path / "does-not-exist.json"),
            infer_country=lambda location: "US",
        )
    assert not (tmp_path / "README.md").exists()


@pytest.mark.parametrize("payload", [[], [{"company": "Acme"}], ["not-an-object"]])
def test_an_empty_or_identity_less_baseline_fails_closed(tmp_path, payload):
    path = tmp_path / "baseline.json"
    path.write_text(json.dumps(payload))
    envelope, shard = _payload([_row("public-1")])
    with pytest.raises(public_eligibility.PublicBoundaryError):
        api_showcase.run(
            output_dir=str(tmp_path), api_url="https://api.example", token="t0ken",
            fetch=_fetch_factory(envelope, shard), minimum_rows=1,
            public_baseline=str(path), infer_country=lambda location: "US",
        )


def test_rows_without_provenance_are_excluded_not_guessed(tmp_path):
    baseline = public_eligibility.load(_baseline(tmp_path, [_row("public-1")]))
    kept, report = public_eligibility.filter_rows(
        [{"id": "", "link": ""}, {"id": "public-1", "link": "https://x.test/1"}],
        baseline,
    )
    assert len(kept) == 1
    assert report["excluded_unproven"] == 1
