#!/usr/bin/env bash
# fresh_run.sh - regenerate all outputs from sources and verify byte-identity + ALL_OK.
# Fully deterministic (no randomness, fixed iteration order). ~8s on the dev host.
set -euo pipefail
KITROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$KITROOT"
command -v node >/dev/null || { echo 'node required'; exit 1; }
command -v python3 >/dev/null || { echo 'python3 required'; exit 1; }
rm -f out/census_q7.json out/classify_q7.json out/verify_q7_out.json \
      out/complete_caps_size6.txt out/complete_caps_size7.txt out/complete_caps_size8.txt \
      out/secant_cuts_size6.txt out/nonconic_complete6_sample.txt
node census_q7.js > /dev/null
node classify6_q7.js > /dev/null
python3 verify_q7.py > /dev/null
fail=0
while read -r sha f; do
  case "$f" in ''|'#'*) continue;; esac
  got="$(sha256sum "$f" | cut -d' ' -f1)"
  if [ "$sha" != "$got" ]; then echo "MISMATCH $f expected=$sha got=$got"; fail=1; fi
done < expected_sha256.txt
grep -q '"ALL_OK": true' out/verify_q7_out.json || { echo 'verify_q7 ALL_OK != true'; fail=1; }
if [ "$fail" = 0 ]; then echo 'FRESH-RUN OK'; else echo 'FRESH-RUN FAILED'; exit 1; fi
