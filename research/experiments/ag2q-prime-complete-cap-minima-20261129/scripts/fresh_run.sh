#!/bin/bash
# Rebuild and rerun everything; diff regenerated outputs against committed ones.
set -e
cd "$(dirname "$0")/.."
if [ -x zig-linux-x86_64-0.13.0/zig ]; then
  zig-linux-x86_64-0.13.0/zig cc -O2 -o ecc scripts/exhaustive_complete.c
elif command -v cc >/dev/null 2>&1; then
  cc -O2 -o ecc scripts/exhaustive_complete.c
elif command -v gcc >/dev/null 2>&1; then
  gcc -O2 -o ecc scripts/exhaustive_complete.c
else
  echo "no C compiler found (download zig 0.13.0 tarball to repo root or install cc)" >&2; exit 1
fi
python3 scripts/lemma_bounds.py > /tmp/lb.json && diff -q /tmp/lb.json out/lemma_bounds.json && echo LEMMA-OK
python3 scripts/witness_search.py 11 7 60 2000 1 > /tmp/w11a.json && diff -q /tmp/w11a.json out/w_q11_k7.json && echo W11A-OK
python3 scripts/witness_search.py 11 7 40 2000 9 > /tmp/w11b.json && diff -q /tmp/w11b.json out/w_q11_k7_b.json && echo W11B-OK
python3 scripts/witness_search.py 13 8 60 3000 21 > /tmp/w13a.json && diff -q /tmp/w13a.json out/w_q13_k8.json && echo W13A-OK
python3 scripts/witness_search.py 13 8 40 3000 22 > /tmp/w13b.json && diff -q /tmp/w13b.json out/w_q13_k8_b.json && echo W13B-OK
python3 scripts/greedy_cap.py 17 15 201 > /tmp/g17.json && diff -q /tmp/g17.json out/greedy_q17.json && echo G17-OK
python3 scripts/greedy_cap.py 19 15 202 > /tmp/g19.json && diff -q /tmp/g19.json out/greedy_q19.json && echo G19-OK
./ecc 11 6 3 > /tmp/e1.txt 2>/dev/null; grep -q "EXHAUSTED leaves=39216 complete=0" /tmp/e1.txt && echo ECC-Q11-OK
./ecc 13 7 5 > /tmp/e2.txt 2>/dev/null; grep -q "EXHAUSTED leaves=1429940 complete=0" /tmp/e2.txt && echo ECC-Q13-OK
python3 - <<'PY'
import json,subprocess
def conv(q,l): return [(i%q)*q+i//q for i in l]
def V(q,k,l):
    r=subprocess.run(['python3','scripts/verify_witness.py',str(q),str(k),json.dumps(l)],capture_output=True,text=True)
    return json.loads(r.stdout)
checks=[(7,6,[0,1,7,8,17,18]),(7,6,[0,1,7,8,17,23])]
for f,q,k in [('out/w_q11_k7.json',11,7),('out/w_q11_k7_b.json',11,7),('out/w_q13_k8.json',13,8),('out/w_q13_k8_b.json',13,8)]:
    checks.append((q,k,conv(q,json.load(open(f)))))
for f,q in [('out/greedy_q17.json',17),('out/greedy_q19.json',19)]:
    l=json.load(open(f)); checks.append((q,len(l),l))
for q,k,l in checks:
    v=V(q,k,l); assert v['cap'] and v['complete'], (q,k)
print("VERIFY-ALL-OK", len(checks), "witnesses")
PY
echo FRESH-RUN-OK
