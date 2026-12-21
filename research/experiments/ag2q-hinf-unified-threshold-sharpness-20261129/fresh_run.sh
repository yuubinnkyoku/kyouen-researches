# fresh_run.sh — K1439 fresh reproduction (fully deterministic, no network)
set -e
cd "$(dirname "$0")"
echo "[1/3] probe (Node)..."
node probe_k1439.js > fresh_probe_stdout.txt
echo "[2/3] verifier (independent Python)..."
python3 verify_k1439.py > fresh_verify.log 2>&1
tail -1 fresh_verify.log
grep -q 'ALL_OK true' fresh_verify.log
echo "[3/3] determinism twin..."
cp out/probe_k1439.json /tmp/k1439_run1.json
node probe_k1439.js > /dev/null
cmp /tmp/k1439_run1.json out/probe_k1439.json && echo "TWIN-IDENTICAL"
python3 verify_k1439.py > /tmp/k1439_v2.log 2>&1
cmp fresh_verify.log /tmp/k1439_v2.log && echo "VERIFY-TWIN-IDENTICAL"
echo "FRESH-RUN OK"
