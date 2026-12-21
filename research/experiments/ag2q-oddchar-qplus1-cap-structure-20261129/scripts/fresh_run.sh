#!/usr/bin/env bash
# Regenerates out/ deterministically and re-runs the independent verifier.
#   bash scripts/fresh_run.sh
# Prints FRESH-RUN-OK on success.
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf out
node scripts/qp1.js all
python3 scripts/verify_qp1.py all
echo FRESH-RUN-OK
