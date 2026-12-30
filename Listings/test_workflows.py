"""Workflow contracts: schedules, concurrency, and manifest-last publication."""
import os
import shutil
import subprocess
from pathlib import Path

import yaml

WORKFLOWS = Path(__file__).resolve().parent.parent / ".github" / "workflows"
FEED_PUBLISHERS = (
    "update-light.yml",
    "update-medium.yml",
    "update-heavy.yml",
    "update-all.yml",
    "update-ecr.yml",
)
PUBLISHERS = (*FEED_PUBLISHERS, "update-priority.yml")

# Deliberately away from :00, when GitHub delays or drops scheduled runs.
EXPECTED_CRONS = {
    "update-light.yml": "7 * * * *",
    "update-medium.yml": "23 */2 * * *",
    "update-heavy.yml": "41 */2 * * *",
    "update-all.yml": "11 */4 * * *",
    "update-ecr.yml": "27 */4 * * *",
    "update-priority.yml": "4,19,34,49 * * * *",
}
EXPECTED_GENERATION_GROUPS = {
    "update-light.yml": "feed-gen-light",
    "update-medium.yml": "feed-gen-medium",
    "update-heavy.yml": "feed-gen-heavy",
    "update-all.yml": "feed-gen-all",
    "update-ecr.yml": "feed-gen-ecr",
    "update-priority.yml": "feed-gen-priority",
}


def load(name):
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def test_every_publisher_runs_pytest_before_the_scraper():
    for name in PUBLISHERS:
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        assert "python -m pytest -q" in text, name
        assert "timeout-minutes:" in text, name
        assert text.index("python -m pytest -q") < text.index("generate_listings.py"), name


def test_rejected_push_replays_changes_without_pulling_full_history():
    """A lost push race must not kill the step or corrupt the retry tree.

    Heavy #259-#261 and runs #49711532808/#49713878140 failed at the commit
    step: a shorter run published mid-scrape, the retry merged with
    rename/rename conflicts or refused untracked candidate/digest files, and
    the old `git add -A` fallback staged files the workflow must not commit.
    The shared push helper cleans only excluded outputs, fetches depth 1 (the
    repository is ~13.7 GB and a plain fetch stalled for 12 minutes), and
    replays the local paths while keeping remote copies on conflicts.
    """
    script = (WORKFLOWS.parent / "scripts" / "push-feed.sh").read_text(
        encoding="utf-8")
    assert "timeout 180 git fetch --depth=1 origin main" in script
    assert "git merge --no-edit -X theirs origin/main" not in script
    assert "git diff --name-status --no-renames -z" in script
    assert 'git checkout "$local_commit" -- "$path"' in script
    assert "git clean -fd -- candidate digests" in script
    assert "git add -A" not in script
    for name in PUBLISHERS:
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        assert "git pull --rebase" not in text, name
        assert ".github/scripts/push-feed.sh" in text, name
        if name != "update-priority.yml":
            assert ":(exclude)pages/priority.json" in text, name


# ── schedules ────────────────────────────────────────────────────────────────

def test_schedules_match_the_redesigned_offsets():
    for name, cron in EXPECTED_CRONS.items():
        workflow = load(name)
        schedules = workflow[True]["schedule"]
        assert [item["cron"] for item in schedules] == [cron], name


def test_no_schedule_fires_at_minute_zero():
    for name in PUBLISHERS:
        for item in load(name)[True]["schedule"]:
            minute = item["cron"].split()[0]
            assert minute != "0", name
            assert minute != "*/15", f"{name} still fires on the busiest boundary"


def test_schedules_exist_on_the_default_branch_and_support_manual_dispatch():
    for name in PUBLISHERS:
        workflow = load(name)
        triggers = workflow[True]
        assert "schedule" in triggers, name
        assert "workflow_dispatch" in triggers, name


# ── concurrency ──────────────────────────────────────────────────────────────

def test_generation_groups_are_per_tier_and_never_shared():
    groups = {}
    for name, expected in EXPECTED_GENERATION_GROUPS.items():
        job = load(name)["jobs"]["priority" if name == "update-priority.yml" else "generate"]
        assert job["concurrency"]["group"] == expected, name
        assert job["concurrency"]["cancel-in-progress"] is False, name
        groups[expected] = groups.get(expected, 0) + 1
    assert all(count == 1 for count in groups.values()), groups


def test_priority_cannot_queue_behind_a_full_feed_build():
    priority = load("update-priority.yml")["jobs"]["priority"]["concurrency"]["group"]
    for name in FEED_PUBLISHERS:
        assert priority != load(name)["jobs"]["generate"]["concurrency"]["group"], name


def test_publication_is_serialized_and_never_cancelled():
    for name in FEED_PUBLISHERS:
        publish = load(name)["jobs"]["publish"]
        assert publish["needs"] == "generate", name
        assert publish["concurrency"]["group"] == "feed-publish", name
        assert publish["concurrency"]["cancel-in-progress"] is False, name
        assert publish["timeout-minutes"] <= 10, name


# ── generation and publication steps ─────────────────────────────────────────

def test_only_the_ecr_workflow_pays_for_the_ecr_crawl():
    """The regression that starved medium and all.

    `generate_listings.py` used to crawl ECR whenever the medium tier was in the
    run, so every 2-hourly medium run paid ~30 of its 40 minutes and the
    4-hourly all run exceeded 90.
    """
    for name in FEED_PUBLISHERS:
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        assert "--ecr" in text if name == "update-ecr.yml" else "--ecr" not in text, name
    source = (WORKFLOWS.parent.parent / "Listings" / "generate_listings.py").read_text(
        encoding="utf-8")
    assert "if ARGS.ecr and ARGS.tier in" in source
    assert "if ARGS.ecr or TIER_MEDIUM in RUN_TIERS" not in source


def test_feed_publishers_upload_assets_through_the_digest_aware_script():
    for name in FEED_PUBLISHERS:
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        assert 'SEARCHTERN_FEED_DELIVERY: "release"' in text, name
        assert 'SEARCHTERN_SHARDS: "1"' in text, name
        assert "release_assets.py" in text and " upload" in text, name
        # The old workflow uploaded with --clobber and downloaded 1.7 GB back.
        assert "gh release upload" not in text, name
        assert "gh release download" not in text, name
        assert "release_assets.py" in text and "candidate" in text, name


def test_manifests_are_only_promoted_never_uploaded_with_the_bulk_assets():
    for name in FEED_PUBLISHERS:
        text = (WORKFLOWS / name).read_text(encoding="utf-8")
        generate, publish = text.split("  publish:", 1)
        assert "promote --candidate" in publish, name
        # The generation job uploads the pair/shards; the manifest pair is
        # written last by the serialized publisher.
        assert "promote --candidate" not in generate, name
        assert "pages/manifest.json" not in generate, name


def test_publish_job_only_needs_the_small_candidate_artifact():
    for name in FEED_PUBLISHERS:
        publish = load(name)["jobs"]["publish"]
        cache = [step for step in publish["steps"] if step.get("uses", "").startswith(
            "actions/download-artifact")]
        assert cache, name
        assert cache[0]["with"]["path"] == "candidate", name
        assert cache[0]["with"]["name"] == "feed-candidate-${{ github.run_id }}", name


def test_candidates_are_recorded_as_durable_release_assets():
    """A completed generation must survive losing its workflow artifact."""
    for name in FEED_PUBLISHERS:
        workflow = load(name)
        steps = workflow["jobs"]["generate"]["steps"]
        record = [step for step in steps if step.get("name") == "Record publication candidate"]
        assert record, name
        assert "--record" in record[0]["run"], name
        assert record[0]["env"]["GH_TOKEN"] == "${{ github.token }}", name


def test_every_publisher_recovers_recorded_candidates_before_promoting():
    for name in FEED_PUBLISHERS:
        steps = load(name)["jobs"]["publish"]["steps"]
        names = [step.get("name") for step in steps]
        assert "Recover recorded candidates" in names, name
        assert names.index("Recover recorded candidates") < names.index(
            "Promote manifests (manifest.json last)"), name
        recover = steps[names.index("Recover recorded candidates")]
        assert "recover" in recover["run"], name


def test_ci_runs_actionlint_and_pins_its_version():
    text = (WORKFLOWS / "lint.yml").read_text(encoding="utf-8")
    assert "download-actionlint.bash) 1.7.12" in text
    assert "./actionlint -no-color" in text
    assert "ruff check" in text and "Listings/release_assets.py" in text
    assert "python -m pytest -q" in text


def test_priorities_still_commit_only_the_fast_lane():
    text = (WORKFLOWS / "update-priority.yml").read_text(encoding="utf-8")
    assert "push-feed.sh" in text and "pages/priority.json" in text
    assert "release_assets.py" not in text


def _git(cwd, *args, check=True):
    env = os.environ.copy()
    env.update({
        "GIT_AUTHOR_NAME": "Test",
        "GIT_AUTHOR_EMAIL": "test@example.test",
        "GIT_COMMITTER_NAME": "Test",
        "GIT_COMMITTER_EMAIL": "test@example.test",
    })
    return subprocess.run(
        ["git", *args], cwd=cwd, env=env, text=True, capture_output=True,
        check=check,
    )


def test_push_helper_recovers_from_rename_conflict(tmp_path):
    """The real script resolves rename/rename and never commits candidate files."""
    script = WORKFLOWS.parent / "scripts" / "push-feed.sh"
    remote = tmp_path / "remote.git"
    local = tmp_path / "local"
    other = tmp_path / "other"
    subprocess.run(
        ["git", "init", "--bare", "-b", "main", str(remote)],
        check=True, capture_output=True,
    )
    subprocess.run(
        ["git", "init", "-b", "main", str(local)],
        check=True, capture_output=True,
    )
    (local / ".github" / "scripts").mkdir(parents=True)
    (local / "pages" / "shadow").mkdir(parents=True)
    shutil.copy2(script, local / ".github" / "scripts" / "push-feed.sh")
    (local / "pages" / "shadow" / "base.json").write_text(
        '{"generation": 1}\n', encoding="utf-8")
    (local / "README.md").write_text("base\n", encoding="utf-8")
    _git(local, "add", ".")
    _git(local, "commit", "-m", "initial")
    _git(local, "remote", "add", "origin", str(remote))
    _git(local, "push", "-u", "origin", "main")
    subprocess.run(
        ["git", "clone", str(remote), str(other)],
        check=True, capture_output=True,
    )
    _git(other, "mv", "pages/shadow/base.json", "pages/shadow/remote.json")
    (other / "README.md").write_text("remote\n", encoding="utf-8")
    _git(other, "add", ".")
    _git(other, "commit", "-m", "remote update")
    _git(other, "push", "origin", "main")

    _git(local, "mv", "pages/shadow/base.json", "pages/shadow/local.json")
    (local / "README.md").write_text("local\n", encoding="utf-8")
    (local / "candidate").mkdir()
    (local / "candidate" / "candidate.json").write_text("{}\n", encoding="utf-8")
    (local / "digests").mkdir()
    (local / "digests" / "new.json").write_text("{}\n", encoding="utf-8")

    env = os.environ.copy()
    env.update({
        "GIT_AUTHOR_NAME": "Test",
        "GIT_AUTHOR_EMAIL": "test@example.test",
        "GIT_COMMITTER_NAME": "Test",
        "GIT_COMMITTER_EMAIL": "test@example.test",
        "PUSH_FEED_RETRY_SECS": "0",
    })
    result = subprocess.run(
        [
            "bash", ".github/scripts/push-feed.sh",
            "Update job listings [skip ci]", "README.md", "pages",
        ],
        cwd=local, env=env, text=True, capture_output=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    _git(local, "fetch", "origin")
    tree = _git(local, "ls-tree", "-r", "--name-only", "origin/main").stdout.splitlines()
    assert "pages/shadow/remote.json" in tree
    assert "candidate/candidate.json" not in tree
    assert "digests/new.json" not in tree


def test_every_publisher_prunes_unreferenced_assets_after_promoting():
    for name in FEED_PUBLISHERS:
        steps = load(name)["jobs"]["publish"]["steps"]
        names = [step.get("name") for step in steps]
        assert "Prune unreferenced release assets" in names, name
        assert names.index("Prune unreferenced release assets") > names.index(
            "Promote manifests (manifest.json last)"), name
        prune = steps[names.index("Prune unreferenced release assets")]
        assert "retention.py" in prune["run"] and "--delete" in prune["run"], name
        assert prune["env"]["GH_TOKEN"] == "${{ github.token }}", name
