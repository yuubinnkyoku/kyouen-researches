#!/bin/bash
# xcheck_gateesc_1330z.sh <fetched-kit-stage> -- third-party xcheck of the
# published 185th gate-esc battery kit (n11-185th-gateesc-1250z-20261216,
# claim 2b3068f3). 1330z session, 2026-12-16.
#
# Layers:
#   X0  MANIFEST re-hash of the fetched published kit (41 files; the ten 0-byte
#       .err files are recreated empty and covered by the e3b0c442... pin,
#       0453z precedent: 0B files are not fetchable via the GitHub API).
#   X1  published verifier rerun 3x on the fetched stage -> byte-identical to
#       the published output/verify-run{1,2,3}.txt (all 53 checks incl. mount
#       layers A-F).
#   X2  published evidence vs live knowledge mount (bank outputs, lane raws,
#       bank inputs, indefesc-bank third outputs) byte comparison.
#   X3  claim-before-measure ordering (claim 2b3068f3 12:57:59Z < battery
#       launch 12:58:48Z, both from battery.log + evidence/claim-commit.json).
#   XM  mutation tests on scratch copies (3 mutations, verifier must detect).
#   XR  cold re-measurement layer: the 10 remeasured passes in
#       output/remeasure/ (k18cal 2 @15M + r3310 4 + r3326 4 @40M, run by
#       scripts/remeasure_gateesc_1330z.sh in a scratch dir, mount bank never
#       written) are checked node-exact against the bank outputs, with
#       wall-time fields excluded (fields 1-8,10-11 identical).
#
# Verdicts are NOT consumed; rows remain adoption-pending scratch. The 11x11
# empty board remains UNKNOWN.
set -u
STAGE=$1
HERE=$(cd "$(dirname "$0")" && pwd)
OUT=$(cd "$HERE/../output" && pwd)
MOUNT=/home/user/knowledge/kyouen-research
BANK=$MOUNT/_n11-185th-gateesc-1250z-20261216-bank
LANE=$MOUNT/_n11-185th-class14102-lane
IBANK=$MOUNT/_n11-185th-indefesc-third-1155z-20261216-bank
PASS=0; BAD=0
ok()   { PASS=$((PASS+1)); echo "OK $1"; }
bad()  { BAD=$((BAD+1));  echo "BAD $1"; }

# ---- X0: MANIFEST re-hash ----
cd "$STAGE" || { echo "BAD X0-stage-missing"; exit 1; }
for f in output/k18cal.pp1.err output/k18cal.pp2.err \
         output/r3310.40000000.pp1.err output/r3310.40000000.pp2.err \
         output/r3310.40000000.pp3.err output/r3310.40000000.pp4.err \
         output/r3326.40000000.pp1.err output/r3326.40000000.pp2.err \
         output/r3326.40000000.pp3.err output/r3326.40000000.pp4.err; do
  [ -s "$f" ] || : > "$f"
done
x0p=0; x0b=0
while read -r h p; do
  [ -z "$p" ] && continue
  a=$(sha256sum "$p" 2>/dev/null | cut -d' ' -f1)
  if [ "$a" = "$h" ]; then x0p=$((x0p+1)); else x0b=$((x0b+1)); echo "BAD X0-hash $p"; fi
done < MANIFEST-sha256
if [ $x0b -eq 0 ] && [ $x0p -eq 41 ]; then ok "X0-manifest-rehash 41/41"; else bad "X0-manifest-rehash pass=$x0p bad=$x0b"; fi

# ---- X1: verifier rerun 3x, byte-identical to published ----
for i in 1 2 3; do
  python3 "$STAGE/scripts/verify_gateesc_1250z.py" > "$OUT/x1-verifier-rerun$i.txt" 2>&1
  rc=$?
  if [ $rc -eq 0 ] && cmp -s "$OUT/x1-verifier-rerun$i.txt" "$STAGE/output/verify-run$i.txt"; then
    ok "X1-verifier-rerun$i byte-identical rc=0"
  else
    bad "X1-verifier-rerun$i rc=$rc differs"
  fi
done

# ---- X2: published evidence vs live mount ----
x2p=0; x2b=0
cmpf() { if cmp -s "$1" "$2"; then x2p=$((x2p+1)); else x2b=$((x2b+1)); echo "BAD X2-diff $1"; fi; }
for f in battery.log k18cal.gate.ok k18cal.pp1.out k18cal.pp2.out k18cal.third.txt \
         r3310.40000000.pp1.out r3310.40000000.pp2.out r3310.40000000.pp3.out \
         r3310.40000000.pp4.out r3310.gate.esc.done r3326.40000000.pp1.out \
         r3326.40000000.pp2.out r3326.40000000.pp3.out r3326.40000000.pp4.out \
         r3326.gate.esc.done; do cmpf "$STAGE/output/$f" "$BANK/output/$f"; done
for r in 3310 3326; do
  cmpf "$STAGE/evidence/lane-raws/r$r.done" "$LANE/output/r$r.done"
  cmpf "$STAGE/evidence/inputs/r$r.input.csv" "$BANK/input/r$r.input.csv"
done
for f in r3310.third.A.60000000 r3310.third.B.60000000 r3310.third.esc.done \
         r3326.third.A.40000000 r3326.third.B.40000000 r3326.third.esc.done; do
  cmpf "$STAGE/evidence/indefesc-thirds/$f" "$IBANK/output/$f"
done
if [ $x2b -eq 0 ] && [ $x2p -eq 25 ]; then ok "X2-evidence-vs-mount 25/25"; else bad "X2 pass=$x2p bad=$x2b"; fi

# ---- X3: claim-before-measure ----
log=$(cat "$STAGE/output/battery.log")
start=$(echo "$log" | grep -o '2026-12-16 12:58:48 GATEESC1250Z_START' | head -1)
claimtime=$(python3 -c "import json;print(json.load(open('$HERE/../evidence/claim-commit.json'))['date'])")
if echo "$log" | grep -q 'claim=2b3068f3' && [ -n "$start" ] && [ "$claimtime" = "2026-12-16T12:57:59Z" ]; then
  ok "X3-claim-before-measure claim=2b3068f3 12:57:59Z < launch 12:58:48Z"
else
  bad "X3-claim-order claimtime=$claimtime start=$start"
fi

# ---- XM: mutation tests on scratch copies ----
mut_dir=$(mktemp -d /home/user/xcheck-gateesc-1330z-mut.XXXXXX)
m=0
run_mut() { # name
  python3 "$mut_dir/$1/scripts/verify_gateesc_1250z.py" > "$mut_dir/$1.txt" 2>&1
  rc=$?
  n=$(grep -c '^BAD' "$mut_dir/$1.txt")
  if [ $rc -ne 0 ] && [ "$n" -gt 0 ]; then m=$((m+1)); ok "XM-$1-detected rc=$rc bads=$n"; else bad "XM-$1-NOT-detected rc=$rc"; fi
}
cp -r "$STAGE" "$mut_dir/m1"; sed -i 's/30494320/30494321/' "$mut_dir/m1/output/r3326.40000000.pp1.out"; run_mut m1
cp -r "$STAGE" "$mut_dir/m2"; sed -i 's/claim=2b3068f3/claim=2b3068f4/' "$mut_dir/m2/output/battery.log"; run_mut m2
cp -r "$STAGE" "$mut_dir/m3"; sed -i 's/88,0,15000000,2,2794769/88,0,15000000,2,2794768/' "$mut_dir/m3/output/k18cal.pp1.out"; run_mut m3
cp "$mut_dir"/m*.txt "$OUT/" 2>/dev/null
rm -rf "$mut_dir"
if [ $m -eq 3 ]; then ok "XM-mutation-tests 3/3"; else bad "XM-mutation-tests $m/3"; fi

# ---- XR: cold re-measurement node-exactness (fields 1-8,10-11; wall excluded) ----
R=$OUT/remeasure
xrp=0; xrb=0
fields() { grep -a '^replay,' "$1" | cut -d, -f1-8,10-11; }
for f in k18cal.pp1.out k18cal.pp2.out r3310.40000000.pp1.out \
         r3310.40000000.pp2.out r3310.40000000.pp3.out r3310.40000000.pp4.out \
         r3326.40000000.pp1.out r3326.40000000.pp2.out \
         r3326.40000000.pp3.out r3326.40000000.pp4.out; do
  if [ ! -s "$R/$f" ]; then xrb=$((xrb+1)); echo "BAD XR-missing $f"; continue; fi
  if [ "$(fields "$R/$f")" = "$(fields "$BANK/output/$f")" ]; then xrp=$((xrp+1)); else xrb=$((xrb+1)); echo "BAD XR-fields $f"; fi
  [ -s "$R/${f%.out}.err" ] || : > "$R/${f%.out}.err"
  [ ! -s "$R/${f%.out}.err" ] || { xrb=$((xrb+1)); echo "BAD XR-err-not-empty $f"; }
done
if [ $xrb -eq 0 ] && [ $xrp -eq 10 ]; then ok "XR-remeasure-node-exact 10/10 (fields 1-8,10-11; wall excluded)"; else bad "XR pass=$xrp bad=$xrb"; fi
# k18cal pin
if [ "$(grep -a '^replay,' "$R/k18cal.pp1.out" | cut -d, -f4-8)" = "88,0,15000000,2,2794769" ] && \
   [ "$(grep -a '^replay,' "$R/k18cal.pp2.out" | cut -d, -f4-8)" = "88,0,15000000,2,2794769" ]; then
  ok "XR-k18cal-pin 2/2"
else bad "XR-k18cal-pin"; fi
# resolved rows
if [ "$(grep -a '^replay,' "$R/r3310.40000000.pp1.out" | cut -d, -f4-8)" = "91,0,40000000,1,35015097" ]; then ok "XR-r3310 result=1 nodes=35015097"; else bad "XR-r3310"; fi
if [ "$(grep -a '^replay,' "$R/r3326.40000000.pp1.out" | cut -d, -f4-8)" = "99,0,40000000,2,30494320" ]; then ok "XR-r3326 result=2 nodes=30494320"; else bad "XR-r3326"; fi

echo "SUMMARY XCHECKGATEESC1330Z_$([ $BAD -eq 0 ] && echo OK || echo BAD) PASS=$PASS BAD=$BAD"
exit $([ $BAD -eq 0 ] && echo 0 || echo 1)
