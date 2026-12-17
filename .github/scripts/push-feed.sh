#!/usr/bin/env bash
# Commit generated feed files and push main, recovering from concurrent feed runs.
#
# Feed tiers generate on independent schedules and all commit to main. A run
# that loses the push race must merge remote output without carrying untracked
# artifacts (candidate/, digests/ in light runs) or excluded files
# (pages/priority.json) into the retry, otherwise git refuses the merge forever.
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

conflicts="$(mktemp)"
merge_head="$(git rev-parse --git-path MERGE_HEAD)"
index_lock="$(git rev-parse --git-path index.lock)"
trap 'rm -f "$conflicts"' EXIT
retry_secs="${PUSH_FEED_RETRY_SECS:-20}"

for attempt in 1 2 3 4 5; do
  if git push; then
    echo "Push succeeded."
    exit 0
  fi

  echo "Push rejected (attempt $attempt/5); merging origin/main and retrying in ${retry_secs}s..."
  # This step is the only git process in the runner. Clear state left by an
  # earlier failed merge and drop outputs this workflow deliberately did not
  # commit; the next run rebuilds these outputs anyway.
  if [ -f "$merge_head" ]; then
    git merge --abort || true
  fi
  rm -f "$index_lock"
  git reset --hard HEAD
  git clean -fd -- candidate digests || true
  git fetch origin main || true

  # Keep the remote copy of files both runs rewrote (binary caches, generated
  # pages). If merge still conflicts (for example rename/rename on a timestamped
  # shadow file), resolve every unmerged path explicitly and verify none remain.
  if ! git merge --no-edit -X theirs origin/main; then
    rm -f "$index_lock"
    git diff --name-only -z --diff-filter=U > "$conflicts"
    while IFS= read -r -d '' path; do
      if git cat-file -e "origin/main:$path" 2>/dev/null; then
        git checkout origin/main -- "$path"
      else
        git rm -q -f --ignore-unmatch -- "$path"
      fi
    done < "$conflicts"
    if [ -s "$conflicts" ]; then
      if [ -n "$(git ls-files -u)" ]; then
        echo "Unresolved merge conflicts remain:" >&2
        git ls-files -u >&2
        exit 1
      fi
      if [ -f "$merge_head" ]; then
        git commit --no-edit --no-verify
      fi
    elif [ -f "$merge_head" ]; then
      git merge --abort || true
    else
      exit 1
    fi
  fi

  if [ "$attempt" -lt 5 ] && [ "$retry_secs" -gt 0 ] 2>/dev/null; then
    sleep "$retry_secs"
  fi
done

echo "Push failed after 5 attempts." >&2
exit 1
