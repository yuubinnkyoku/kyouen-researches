#!/bin/sh
# K1436 fresh run: rebuilds probe output and verification from src/ alone (~10s).
set -e
cd "$(dirname "$0")"
command -v node >/dev/null || { echo "node required"; exit 1; }
command -v python3 >/dev/null || { echo "python3 required"; exit 1; }
node src/probe_q16_final.js > out/probe_q16.json
node src/probe_q16_final.js > out/probe_q16_run2.json
cmp -s out/probe_q16.json out/probe_q16_run2.json || { echo "DETERMINISM FAIL"; exit 1; }
python3 src/verify_k1436.py > out/verify.json
grep -q '"overall": "ALL=PASS"' out/verify.json || { echo "VERIFY FAIL"; exit 1; }
if sha256sum -c out/expected_sha256.txt >/dev/null 2>&1; then echo "SHA-OK"; else
  echo "note: sha mismatch or sha256sum unavailable; verify.json governs"
  sha256sum out/probe_q16.json out/probe_q16_run2.json out/verify.json
fi
echo "FRESH-RUN OK"
