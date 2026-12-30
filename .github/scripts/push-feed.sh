#!/usr/bin/env bash
# Commit generated feed files and push main, recovering from concurrent feed runs.
#
# Feed tiers generate on independent schedules and all commit to main. A run
# that loses the push race replays its changed paths on top of the new remote
# tip without pulling repository history: Actions checkouts are depth 1 and the
# repository carries large binary caches, so a plain fetch can take many
# minutes. Paths both runs rewrote keep the remote copy, and untracked
# candidate/digest artifacts are never committed.
set -euo pipefail

if [ "$#" -lt 2 ]; then
  echo "usage: $0 <commit-message> <path>..." >&2
  exit 2
fi

message="$1"
shift

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

git add -- "$@"
if git diff --staged --quiet; then
  echo "No changes to commit."
  exit 0
fi

git commit -m "$message"

merge_head="$(git rev-parse --git-path MERGE_HEAD)"
index_lock="$(git rev-parse --git-path index.lock)"
retry_secs="${PUSH_FEED_RETRY_SECS:-20}"

for attempt in 1 2 3 4 5; do
  if timeout 300 git push; then
    echo "Push succeeded."
    exit 0
  fi

  if [ "$attempt" -eq 5 ]; then
    break
  fi

  echo "Push rejected (attempt $attempt/5); replaying changes on origin/main in ${retry_secs}s..."
  local_commit="$(git rev-parse HEAD)"
  base="$(git rev-parse HEAD^)"
  # This step is the only git process in the runner. Clear state left by an
  # earlier failed merge and drop outputs this workflow deliberately did not
  # commit; the next run rebuilds these outputs anyway.
  if [ -f "$merge_head" ]; then
    git merge --abort || true
  fi
  rm -f "$index_lock"
  git clean -fd -- candidate digests || true

  if ! timeout 180 git fetch --depth=1 origin main; then
    echo "Fetching origin/main failed; retrying..." >&2
    if [ "$retry_secs" -gt 0 ] 2>/dev/null; then
      sleep "$retry_secs"
    fi
    continue
  fi

  git reset --hard origin/main

  # Keep the remote copy of files both runs rewrote (binary caches, generated
  # pages). Only paths this run changed and the remote did not touch are
  # replayed from the local commit.
  declare -A remote_changed=()
  while IFS= read -r -d '' status && IFS= read -r -d '' path; do
    remote_changed["$path"]=1
  done < <(git diff --name-status --no-renames -z "$base" origin/main -- "$@")

  while IFS= read -r -d '' status && IFS= read -r -d '' path; do
    if [ -n "${remote_changed[$path]:-}" ]; then
      echo "Keeping remote copy of $path"
      continue
    fi
    case "$status" in
      D) git rm -q -f --ignore-unmatch -- "$path" ;;
      *) git checkout "$local_commit" -- "$path" ;;
    esac
  done < <(git diff --name-status --no-renames -z "$base" "$local_commit" -- "$@")

  if git diff --cached --quiet; then
    echo "Remote already has the changes; nothing to push."
    exit 0
  fi

  git commit -m "$message"
  if [ "$retry_secs" -gt 0 ] 2>/dev/null; then
    sleep "$retry_secs"
  fi
done

echo "Push failed after 5 attempts." >&2
exit 1
