#!/bin/bash
# ladder-323428-1418z.sh (1418z lane): cold ladder then supp60 for the 323428
# flagship, per 323428-next-lane-plan-0205z.md + supp60-323428-resume.sh.
# Recreated after the 35th wave (identical content; published with the
# recovery evidence so the next re-bridge can fetch it).
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
ts() { date -u +%H:%M:%SZ; }
echo "LADDER323428_START $(ts)"
bash scripts/measure_one_9399.sh 323428 1152921504608946208:262144 104
echo "LADDER323428_COLD_DONE $(ts)"
bash supp60-323428-resume.sh
echo "LADDER323428_SUPP60_DONE $(ts)"
