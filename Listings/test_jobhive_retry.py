"""Jobhive remote parquet reads retry across upstream rewrites."""
import generate_listings
import pandas as pd
import pytest


def _frame(job_type):
    return pd.DataFrame([{
        "company": "Acme",
        "role": "Software Engineer Intern",
        "location": "Remote",
        "date": "2026-12-17",
        "link": "https://example.test/job",
        "job_type": job_type,
    }])


class _ManifestResponse:
    status_code = 200

    def __init__(self, manifest):
        self._manifest = manifest

    def json(self):
        return self._manifest


class _StatusResponse:
    def __init__(self, status_code):
        self.status_code = status_code


class _FrameResult:
    def __init__(self, frame):
        self._frame = frame

    def df(self):
        return self._frame


def _manifest():
    ats = generate_listings.ALLOWED_ATS[0]
    return {
        "parquet_sha256": "abcdef0123456789",
        "by_ats": {ats: {"parquet": f"https://storage.example/{ats}.parquet"}},
    }


def test_retries_when_upstream_parquet_etag_changes(monkeypatch):
    fetch_urls = []
    sleeps = []
    query_calls = []
    frames = [_frame("internship"), _frame("new_grad")]

    def fake_http_get(url):
        fetch_urls.append(url)
        return _ManifestResponse(_manifest())

    def fake_execute(query, params):
        query_calls.append(params)
        if len(query_calls) == 1:
            raise RuntimeError(
                'HTTP Error: ETag on reading file '
                '"https://storage.example/greenhouse.parquet" changed after it '
                'was opened: the server rejected "abc"'
            )
        return _FrameResult(frames[min(len(query_calls) - 2, 1)])

    monkeypatch.setattr(generate_listings, "http_get", fake_http_get)
    monkeypatch.setattr(generate_listings.duckdb, "execute", fake_execute)

    manifest, urls, digest, readme, listings = generate_listings.load_jobhive_frames(
        "readme-query", "listings-query", attempts=3, sleep=sleeps.append
    )

    assert manifest["by_ats"]
    assert len(urls) == 1
    assert digest == "abcdef0123456789"
    assert len(readme) == 1 and len(listings) == 1
    assert len(fetch_urls) == 2
    assert len(query_calls) == 3
    assert sleeps == [generate_listings.JOBHIVE_RETRY_SECS]


def test_permanent_http_error_is_not_retried(monkeypatch):
    query_calls = []
    sleeps = []

    def fake_execute(query, params):
        query_calls.append(params)
        raise RuntimeError(
            'HTTP Error: HTTP GET error on '
            '"https://storage.example/greenhouse.parquet" (HTTP 404)'
        )

    monkeypatch.setattr(
        generate_listings, "http_get", lambda url: _ManifestResponse(_manifest())
    )
    monkeypatch.setattr(generate_listings.duckdb, "execute", fake_execute)

    with pytest.raises(RuntimeError, match="HTTP 404"):
        generate_listings.load_jobhive_frames(
            "readme-query", "listings-query", attempts=3, sleep=sleeps.append
        )

    assert len(query_calls) == 1
    assert sleeps == []


def test_retries_transient_manifest_http_error(monkeypatch):
    responses = [_StatusResponse(500), _ManifestResponse(_manifest())]
    fetch_calls = []
    query_calls = []
    sleeps = []

    def fake_http_get(url):
        fetch_calls.append(url)
        return responses.pop(0)

    def fake_execute(query, params):
        query_calls.append(params)
        return _FrameResult(_frame("internship"))

    monkeypatch.setattr(generate_listings, "http_get", fake_http_get)
    monkeypatch.setattr(generate_listings.duckdb, "execute", fake_execute)

    _, _, _, readme, listings = generate_listings.load_jobhive_frames(
        "readme-query", "listings-query", attempts=2, sleep=sleeps.append
    )

    assert len(readme) == 1 and len(listings) == 1
    assert len(fetch_calls) == 2
    assert len(query_calls) == 2
    assert sleeps == [generate_listings.JOBHIVE_RETRY_SECS]
