#!/usr/bin/env bash
# fresh_run.sh - regenerate every published output in out/ from scripts/ only.
# Usage: bash scripts/fresh_run.sh   (run from the experiment root; writes out/)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p out
node scripts/capdich.js enum 2 > out/out_enum_q4.json
node scripts/capdich.js enum 3 > out/out_enum_q8.json
node scripts/capdich.js sample 4 3000 2 > out/out_sample_q16_s2.json
node scripts/capdich.js sample 4 3000 7 > out/out_sample_q16_s7.json
node scripts/capdich.js sample 5 100 3 > out/out_sample_q32_s3.json
node scripts/capdich.js samax 4 400000 5 > out/out_samax_q16_s5.json
# from-u2 run: init = the frozen u=2 complete 16-cap (parabola-type witness found by
# sample seed 2; recorded verbatim in out_samax_q16_from_u2_s5.json "best").
node scripts/capdich.js samaxw 4 2000000 5 109,55,156,187,211,201,209,131,98,137,44,183,34,145,205,59 > out/out_samax_q16_from_u2_s5.json
python3 scripts/verify_dich.py > out/verify_dich.log 2>&1
echo "FRESH-RUN-OK"
