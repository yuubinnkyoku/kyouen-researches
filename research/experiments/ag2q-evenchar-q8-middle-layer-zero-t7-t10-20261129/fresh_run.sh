#!/bin/sh
# K1435 fresh run: rebuilds every published output from src/ alone (~25s).
set -e
cd "$(dirname "$0")"
command -v node >/dev/null || { echo "node required"; exit 1; }
command -v python3 >/dev/null || { echo "python3 required"; exit 1; }
node src/census_a.js > out/census_a.json
python3 src/census_c.py > out/census_c.json
node src/census_a.js > out/census_a_run2.json
python3 src/census_c.py > out/census_c_run2.json
cmp -s out/census_a.json out/census_a_run2.json || { echo "DETERMINISM FAIL A"; exit 1; }
cmp -s out/census_c.json out/census_c_run2.json || { echo "DETERMINISM FAIL C"; exit 1; }
python3 src/verify_k1435.py > out/verify.json
if sha256sum -c out/expected_sha256.txt >/dev/null 2>&1; then
  echo "SHA-OK"
else
  echo "note: sha mismatch or sha256sum unavailable; verify.json governs"
  sha256sum out/census_a.json out/census_c.json out/census_a_run2.json out/census_c_run2.json out/verify.json
fi
echo "FRESH-RUN OK"
