#!/usr/bin/env bash
# Scan arXiv/Crossref and, only if the website would change, open (or update) a
# pull request assigned to the repository owner, who gets an email from GitHub.
# Run by .github/workflows/scan.yml; needs GH_TOKEN, REPO and OWNER.
set -euo pipefail

BRANCH=auto/publications
FILES=(_data/publications.yml _data/news_auto.yml scripts/cache/publications_raw.json)
tmp=$(mktemp -d)

# What the site shows today, including hand edits in publications_manual.yml.
python scripts/update_publications.py --offline
mkdir "$tmp/old"
cp _data/publications.yml _data/news_auto.yml "$tmp/old/"

python scripts/update_publications.py
python scripts/describe_changes.py "$tmp/old" _data "$tmp/title" "$tmp/body"

open_pr=$(gh pr list --repo "$REPO" --head "$BRANCH" --state open --json number --jq '.[0].number // empty')

if [ ! -s "$tmp/title" ]; then
  echo "Nothing new for the website."
  if [ -n "$open_pr" ]; then  # e.g. the paper was excluded by hand meanwhile
    gh pr close "$open_pr" --repo "$REPO" --comment "No longer needed: the website is up to date."
  fi
  exit 0
fi
title=$(cat "$tmp/title")

# Same proposal as last time, still open or declined? Then do not ask again.
if git fetch --quiet origin "$BRANCH" 2>/dev/null; then
  previous=$(git rev-parse FETCH_HEAD)
  asked=$(gh pr list --repo "$REPO" --head "$BRANCH" --state all --limit 100 --json headRefOid \
            --jq "map(select(.headRefOid == \"$previous\")) | length")
  if [ "$asked" -gt 0 ] && git diff --quiet "$previous" -- _data/publications.yml _data/news_auto.yml; then
    echo "Already proposed, nothing to do."
    exit 0
  fi
fi

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git checkout --quiet -B "$BRANCH"
git add "${FILES[@]}"
git commit --quiet -m "$title"
git push --quiet --force origin "$BRANCH"

if [ -n "$open_pr" ]; then
  gh api --silent -X PATCH "repos/$REPO/pulls/$open_pr" -f title="$title" -F body=@"$tmp/body"
  gh pr comment "$open_pr" --repo "$REPO" --body "The nightly scan found something else: the description above is up to date."
else
  gh pr create --repo "$REPO" --base main --head "$BRANCH" --assignee "$OWNER" \
    --title "$title" --body-file "$tmp/body"
fi
