#!/usr/bin/env bash
# Regenerates every file in out/ deterministically from the published scripts and
# re-runs the independent Python verifier. Run from the experiment root:
#   bash scripts/fresh_run.sh
# Prints FRESH-RUN-OK when all outputs were regenerated and all checks pass.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf out
node scripts/gfodd.js all
python3 scripts/verify_odd.py all
echo FRESH-RUN-OK
