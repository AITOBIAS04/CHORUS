#!/usr/bin/env bash
set -euo pipefail

# Unstage volatile files and commit only improvement files.
# Usage: scripts/safe-commit.sh "improve: description"

MSG="${1:?Usage: scripts/safe-commit.sh \"commit message\"}"

VOLATILE_PATHS=(
  memory/
  .outputs/
  dashboard/outputs/
  .pending-notify/
  memory/token-usage.csv
)

# Unstage all volatile paths
git reset HEAD -- "${VOLATILE_PATHS[@]}" 2>/dev/null || true

# Verify nothing volatile remains staged
STAGED=$(git diff --cached --name-only)

if [ -z "$STAGED" ]; then
  echo "ERROR: no files staged after volatile cleanup — nothing to commit"
  exit 1
fi

DIRTY=0
while IFS= read -r f; do
  for vp in "${VOLATILE_PATHS[@]}"; do
    case "$f" in
      "$vp"*|"$vp") DIRTY=1; echo "BLOCKED: $f (matches volatile path $vp)" ;;
    esac
  done
done <<< "$STAGED"

if [ "$DIRTY" -eq 1 ]; then
  echo "ERROR: volatile files still staged after cleanup — aborting commit"
  exit 1
fi

echo "Staged files:"
echo "$STAGED"
echo ""
git commit -m "$MSG"
