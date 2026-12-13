"""`filter_closed` must drop only listings a re-crawled board no longer lists.

Regression for the `only-closed-probes-dropped` check in validate_closure.py.
That assertion read

    r == "closed-probe" or r.startswith("live-") is False

which Python parses as

    (r == "closed-probe") or (not r.startswith("live-"))

so any dropped row with an unexpected role passed the check. These tests pin
the policy the check is named after: the closed probe is dropped, live rows
and every unverifiable row survive, and no other role is ever dropped.
"""
import closure
import pandas as pd
import pytest


@pytest.fixture(autouse=True)
def _clean_votes():
    closure.reset()
    yield
    closure.reset()


def _frame(rows):
    return pd.DataFrame(rows)


def test_only_closed_probe_is_dropped():
    closure.record_snapshot("Greenhouse", "Acme", ["101", "102"])
    df = _frame([
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "101", "role": "live-101"},
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "102", "role": "live-102"},
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "999", "role": "closed-probe"},
        {"company": "NeverCrawled", "ats_type": "greenhouse", "ats_id": "999",
         "role": "uncrawled-must-survive"},
        {"company": "Other", "ats_type": "successfactors", "ats_id": "999",
         "role": "unverifiable-must-survive"},
        {"company": "Acme", "ats_type": "", "ats_id": "", "role": "no-id-must-survive"},
    ])

    kept, dropped, _unverified = closure.filter_closed(df)

    assert dropped == 1
    assert set(kept["role"]) == {
        "live-101", "live-102", "uncrawled-must-survive",
        "unverifiable-must-survive", "no-id-must-survive",
    }
    dropped_roles = list(df[~df.index.isin(kept.index)]["role"])
    assert dropped_roles == ["closed-probe"]


def test_filter_drops_on_absence_not_on_role():
    """Why the validator predicate must be strict: closure drops by absence.

    A row whose id is missing from a re-crawled board is dropped whatever its
    role says, so `only-closed-probes-dropped` only means anything when it
    requires the literal closed probe.
    """
    closure.record_snapshot("Greenhouse", "Acme", ["101"])
    df = _frame([
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "101", "role": "live-101"},
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "999", "role": "closed-probe"},
        {"company": "Acme", "ats_type": "greenhouse", "ats_id": "998", "role": "test-probe"},
    ])

    kept, dropped, _unverified = closure.filter_closed(df)

    # 998 is absent from the board snapshot, so closure drops it too.
    assert dropped == 2
    assert set(df[~df.index.isin(kept.index)]["role"]) == {"closed-probe", "test-probe"}
    assert set(kept["role"]) == {"live-101"}
