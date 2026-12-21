#!/bin/bash
# Publish the public part of this repository to github.com/gykovacs/ai-automation-tracker.
# The full working repository (with archive/, research/ and the working notes) stays private.
# Takes the committed state (HEAD) of the paths below, replaces the public clone's files with it,
# adds the Pages workflow, commits and pushes. Usage: atlas/tools/publish_public.sh "commit message"
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
PUB=${PUBLIC_REPO_DIR:-$(dirname "$ROOT")/ai-automation-tracker}
URL=git@github.com:gykovacs/ai-automation-tracker.git
PATHS=(atlas site read docs literature README.md RESEARCH_PLAN.md LICENSE LICENSE-CODE .gitignore .zenodo.json CITATION.cff)
MSG=${1:-"Update from the working repository"}
[ -d "$PUB/.git" ] || git clone -q "$URL" "$PUB"
find "$PUB" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
git -C "$ROOT" archive HEAD "${PATHS[@]}" | tar -x -C "$PUB"
mkdir -p "$PUB/.github/workflows"
cp "$ROOT/atlas/tools/public/pages.yml" "$PUB/.github/workflows/pages.yml"
cd "$PUB"
git add -A
if git diff --cached --quiet; then echo "nothing to publish"; exit 0; fi
git commit -q -m "$MSG"
git push -q origin HEAD:main
git log --oneline -1
