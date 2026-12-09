#!/usr/bin/env bash
# Build a report snapshot from main, with dashboard-data as its sole parent.
# Never commit to or push main. A normal fast-forward push protects concurrent updates.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
parent="$(git rev-parse --verify refs/remotes/origin/dashboard-data)"
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
git add -- README.md assets/dashboard.svg docs/problem-index.md docs/topics.md docs/activity.md tools/problem_metadata.json docs/dashboard-data.json
for dir in [0-9]*/; do
    [[ -d "$dir" && "${dir%/}" =~ ^[0-9]+$ && -f "${dir}README.md" ]] || continue
    git add -- "${dir}README.md"
done
tree="$(git write-tree)"
if [[ "$tree" == "$(git rev-parse "$parent^{tree}")" ]]; then
    echo 'Dashboard snapshot unchanged.'
    exit 0
fi
commit="$(git commit-tree "$tree" -p "$parent" -m 'chore: refresh Hikmarith dashboard data')"
git push origin "$commit:refs/heads/dashboard-data"
