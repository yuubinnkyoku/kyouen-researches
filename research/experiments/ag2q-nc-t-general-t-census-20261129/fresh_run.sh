#!/usr/bin/env bash
# K1434 fresh run: regenerate outputs from published bytes only. Deterministic.
set -euo pipefail
cd "$(dirname "$0")"
PIN=b9e1543e26500656d2e310ded8bd664baa027833
SRC=research/experiments/ag2q-pg28-hyperoval-census-nc6hyp-closed-form-20261129/out/hyperovals.txt
mkdir -p out work
if [ ! -f work/hyperovals.txt ]; then
  curl -sL -o work/hyperovals.txt "https://raw.githubusercontent.com/yuubinnkyoku/kyouen-researches/$PIN/$SRC"
fi
echo "5079a5336a1462298c352c83b1a56a76340fee07909c806938f2beb28cb41d4c  work/hyperovals.txt" | sha256sum -c -
python3 src/nc_t_census.py work/hyperovals.txt out/nc_t_census.json > out/stdout.txt
cat out/stdout.txt
sha256sum out/nc_t_census.json out/stdout.txt
sha256sum -c expected_sha256.txt
python3 src/t10_check.py work/hyperovals.txt > out/t10_check.txt
grep -q 'T10 ALL=PASS' out/t10_check.txt || { echo "t10 failed"; exit 1; }
