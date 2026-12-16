#!/bin/bash
# xcheck_gateesc_1330z.sh -- third-party xcheck of the 1250z gateesc battery kit
# (research/experiments/n11-185th-gateesc-1250z-20261216), 1330z session,
# 2026-12-16. Independent vantage: fresh fetch from main, fresh verifier runs,
# evidence-vs-mount byte comparison, and a full independent cold re-measurement
# of the gate side (the strongest layer, XR).
#
# Usage: xcheck_gateesc_1330z.sh <fetched-kit-stage> <scratch-dir>
#   <fetched-kit-stage>: directory containing the 42 published kit files
#     (fetch from main; 0-byte .err files cannot be fetched via the GitHub
#     API and must be recreated empty -- MANIFEST e3b0c442 covers them).
#   <scratch-dir>: writable scratch for the re-measurement (bank/lane untouched).
#
# Layers:
#   X0  sha256 re-hash of every MANIFEST-listed file
#   X1  verify_gateesc_1250z.py rerun x3 (byte-identical requirement)
#   X2  evidence vs live mount byte-comparison (gateesc bank, indefesc bank,
#       185th lane .done + input)
#   XR  independent cold re-measurement: k18cal x2 @15M, r3326 x4 @40M,
#       r3310 x4 @40M with the pinned binary (fields 4-8 node-exact)
#   X3  claim ordering is recorded in evidence/claim-commit.json (GitHub API,
#       not re-runnable here): claim 2b3068f3 12:57:59Z < launch 12:58:48Z
#   MUT mutation tests x3 (scratch copies; published kit untouched)
#
# Verdicts are NOT consumed; rows remain adoption-pending scratch; result=1/2
# is a per-row engine result, not a board verdict. The 11x11 empty board is
# UNKNOWN.
set -u
STAGE=${1:?fetched kit stage}
SCRATCH=${2:?scratch dir}
BANK=/home/user/knowledge/kyouen-research/_n11-185th-gateesc-1250z-20261216-bank
IBANK=/home/user/knowledge/kyouen-research/_n11-185th-indefesc-third-1155z-20261216-bank
LANE=/home/user/knowledge/kyouen-research/_n11-185th-class14102-lane
BINPIN=36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
FAIL=0

# ---- X0 ----
P=0; B=0
while read -r hash path; do
  [ "$(sha256sum "$STAGE/$path" | cut -d' ' -f1)" = "$hash" ] && P=$((P+1)) || { echo "X0 BAD $path"; B=$((B+1)); }
done < <(grep -v 'MANIFEST-sha256' "$STAGE/MANIFEST-sha256")
echo "X0 PASS=$P BAD=$B"; [ "$B" = 0 ] || FAIL=1

# ---- X1 ----
for i in 1 2 3; do
  python3 "$STAGE/scripts/verify_gateesc_1250z.py" > "$SCRATCH/x1-rerun$i.log" 2>&1 || FAIL=1
done
S1=$(sha256sum "$SCRATCH/x1-rerun1.log" | cut -d' ' -f1)
S2=$(sha256sum "$SCRATCH/x1-rerun2.log" | cut -d' ' -f1)
S3=$(sha256sum "$SCRATCH/x1-rerun3.log" | cut -d' ' -f1)
SP=$(sha256sum "$STAGE/output/verify-run1.txt" | cut -d' ' -f1)
if [ "$S1" = "$S2" ] && [ "$S2" = "$S3" ] && [ "$S3" = "$SP" ]; then
  echo "X1 PASS 3x byte-identical and == published ($S1)"
else
  echo "X1 BAD $S1 $S2 $S3 vs published $SP"; FAIL=1
fi

# ---- X2 ----
P=0; B=0
for f in "$BANK"/output/*; do n=$(basename "$f")
  cmp -s "$f" "$STAGE/output/$n" && P=$((P+1)) || { echo "X2 DIFF bank-output/$n"; B=$((B+1)); }; done
for r in r3310 r3326; do
  cmp -s "$LANE/output/$r.done" "$STAGE/evidence/lane-raws/$r.done" && P=$((P+1)) || { echo "X2 DIFF lane-raws/$r.done"; B=$((B+1)); }
  cmp -s "$BANK/input/$r.input.csv" "$STAGE/evidence/inputs/$r.input.csv" && P=$((P+1)) || { echo "X2 DIFF inputs/$r.input.csv"; B=$((B+1)); }
  cmp -s "$LANE/input/$r.input.csv" "$STAGE/evidence/inputs/$r.input.csv" && P=$((P+1)) || { echo "X2 DIFF inputs/$r.input.csv vs lane"; B=$((B+1)); }
done
for f in r3310.third.A.60000000 r3310.third.B.60000000 r3310.third.esc.done \
         r3326.third.A.40000000 r3326.third.B.40000000 r3326.third.esc.done; do
  cmp -s "$IBANK/output/$f" "$STAGE/evidence/indefesc-thirds/$f" && P=$((P+1)) || { echo "X2 DIFF indefesc-thirds/$f"; B=$((B+1)); }
done
echo "X2 PASS=$P BAD=$B"; [ "$B" = 0 ] || FAIL=1

# ---- XR (independent cold re-measurement) ----
mkdir -p "$SCRATCH/xr"
cp "$BANK/bin/host_bin" "$SCRATCH/xr/host_bin"; chmod +x "$SCRATCH/xr/host_bin"
[ "$(sha256sum "$SCRATCH/xr/host_bin" | cut -d' ' -f1)" = "$BINPIN" ] || { echo "XR BIN_PIN_FAIL"; exit 1; }
run_pass() { # label input cap
  "$SCRATCH/xr/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$2" --exact-replay-budget=$3 > "$SCRATCH/xr/$1.out" 2> "$SCRATCH/xr/$1.err"
}
for i in 1 2; do run_pass "k18cal.pp$i" "$BANK/input/k18.input.csv" 15000000; done
for i in 1 2 3 4; do run_pass "r3326.pp$i" "$BANK/input/r3326.input.csv" 40000000; done
for i in 1 2 3 4; do run_pass "r3310.pp$i" "$BANK/input/r3310.input.csv" 40000000; done
P=0; B=0
chk() { [ "$1" = "$2" ] && P=$((P+1)) || { echo "XR MISMATCH $3: got=$1 want=$2"; B=$((B+1)); }; }
for i in 1 2; do chk "$(grep '^replay,' "$SCRATCH/xr/k18cal.pp$i.out" | cut -d, -f4-8)" "88,0,15000000,2,2794769" "k18cal.pp$i"; done
for i in 1 2 3 4; do chk "$(grep '^replay,' "$SCRATCH/xr/r3326.pp$i.out" | cut -d, -f4-8)" "99,0,40000000,2,30494320" "r3326.pp$i"; done
for i in 1 2 3 4; do chk "$(grep '^replay,' "$SCRATCH/xr/r3310.pp$i.out" | cut -d, -f4-8)" "91,0,40000000,1,35015097" "r3310.pp$i"; done
echo "XR PASS=$P BAD=$B (10 gate passes re-measured fresh-cold, node-exact)"; [ "$B" = 0 ] || FAIL=1

# ---- MUT (mutation tests on scratch copies) ----
M=0
for mut in "s/2,30494320,/2,30494321,/:r3326.40000000.pp1.out" \
           "s/2,2794769,/2,2794768,/:k18cal.pp1.out" \
           "s/40000000 esc-resolved/40000001 esc-resolved/:r3310.gate.esc.done"; do
  sedexpr="${mut%%:*}"; target="${mut##*:}"
  rm -rf "$SCRATCH/mut"; cp -r "$STAGE" "$SCRATCH/mut"
  sed -i "$sedexpr" "$SCRATCH/mut/output/$target"
  if python3 "$SCRATCH/mut/scripts/verify_gateesc_1250z.py" > "$SCRATCH/mut.log" 2>&1; then
    echo "MUT NOT DETECTED: $target"; FAIL=1
  else
    M=$((M+1))
  fi
done
echo "MUT detected=$M/3"; [ "$M" = 3 ] || FAIL=1

if [ "$FAIL" = 0 ]; then echo "SUMMARY XCHECK1330Z_OK"; else echo "SUMMARY XCHECK1330Z_BAD"; fi
exit $FAIL
