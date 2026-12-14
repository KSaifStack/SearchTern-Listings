"""Positive public-eligibility contract for artifacts rendered from the private API.

The private feed is deliberately broader than the public baseline. Anything that
writes a public artifact therefore has to prove, per row, that the row is already
part of the public baseline. A lookback window, an API token, or "the collector
probably filtered it" are not provenance: they describe how a row arrived, not
whether it may be published.

Eligibility is a positive allowlist. A row is public only when its identity
(``id``) or its canonical apply URL appears in the public baseline. Missing,
unknown or malformed provenance is ineligible, and an empty or unreadable
baseline is an error rather than "nothing to filter" — failing closed is the
whole point of this module.
"""
from __future__ import annotations

import json
import pathlib

from readme_utils import canonical_url

# The public baseline is the published feed the API imports, so it is the only
# dataset that can prove a row is already public.
DEFAULT_BASELINE = "pages/searchtern.json"
BASELINE_VAR = "SEARCHTERN_PUBLIC_BASELINE"


class PublicBoundaryError(RuntimeError):
    """A public artifact cannot be proven public-safe. Nothing may be written."""


def load(path=None):
    """Read a public baseline into an identity allowlist.

    Accepts the published feed shape (a JSON array of job records). A missing,
    unreadable, empty, or identity-less baseline raises: without it every row is
    unproven, and rendering "nothing" would silently empty the public surface.
    """
    target = pathlib.Path(path or DEFAULT_BASELINE)
    try:
        data = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise PublicBoundaryError(
            f"public baseline {target} is unreadable ({type(exc).__name__}: {exc}); "
            "refusing to render a public artifact without it"
        ) from exc
    if not isinstance(data, list) or not data:
        raise PublicBoundaryError(
            f"public baseline {target} is not a non-empty list of job records"
        )
    ids = set()
    urls = set()
    for record in data:
        if not isinstance(record, dict):
            continue
        identity = str(record.get("id") or "").strip()
        if identity:
            ids.add(identity)
        url = canonical_url(record.get("link"))
        if url:
            urls.add(url)
    if not ids and not urls:
        raise PublicBoundaryError(
            f"public baseline {target} carries no usable identity or apply URL"
        )
    return {"source": str(target), "ids": ids, "urls": urls, "rows": len(data)}


def is_public(row, baseline):
    """True only when this row is provably part of the public baseline."""
    identity = str(row.get("id") or "").strip()
    if identity and identity in baseline["ids"]:
        return True
    url = canonical_url(row.get("link"))
    return bool(url) and url in baseline["urls"]


def filter_rows(rows, baseline):
    """Split API rows into public-safe rows and a counted refusal report.

    A row with neither an identity nor a usable apply URL is not "probably
    fine": it cannot be matched against the baseline, so it is excluded and
    counted separately from a row that is provably private-only.
    """
    kept = []
    excluded_private = 0
    excluded_unproven = 0
    for row in rows:
        identity = str(row.get("id") or "").strip()
        url = canonical_url(row.get("link"))
        if not identity and not url:
            excluded_unproven += 1
            continue
        if is_public(row, baseline):
            kept.append(row)
        else:
            excluded_private += 1
    return kept, {
        "baseline": baseline["source"],
        "baseline_rows": baseline["rows"],
        "eligible": len(kept),
        "excluded_private_only": excluded_private,
        "excluded_unproven": excluded_unproven,
    }
