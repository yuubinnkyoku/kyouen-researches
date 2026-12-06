#!/bin/bash
# finish_battery.sh — post-sweep verification battery for m=20 (Sigma=14).
# Run ONLY after the Sigma=14 sweep reports ALL_CHUNKS_DONE (118/118 .done)
# and the m=12 count job has finished/killed (CPU must be free).
# Everything is logged into pub/output/ for publication.
K=/home/user/knowledge/kyouen-research/_fastlane-q5-m20-s14-kit
cd "$K" || exit 1
FAIL=0
step() { echo; echo "=== $1 ==="; }

step "0. sweep completeness gate"
NDONE=$(ls output/m20s14/*.done 2>/dev/null | wc -l)
echo "done chunks: $NDONE"
if [ "$NDONE" -lt 118 ]; then echo "GATE FAIL: sweep not complete"; exit 1; fi

step "1a. tiling14"
python3 scripts/verify_m20.py tiling14 output/m20s14 2>&1 | tee pub/output/tiling_s14.txt || FAIL=1

step "1b. summary14"
python3 scripts/verify_m20.py summary14 output/m20s14 2>&1 | tee pub/output/summary_s14.txt || FAIL=1

step "1c. json14 -> summary_s14.json"
python3 scripts/verify_m20.py json14 output/m20s14 pub/output/summary_s14.json || FAIL=1

step "1d. tiling0_13 + summary0_13 (Sigma<=13 consolidation records, m20-kit chunks)"
python3 scripts/verify_m20.py tiling0_13 /home/user/knowledge/kyouen-research/_fastlane-q5-m20-kit/output/m20s0_13 2>&1 | tee pub/output/tiling0_13.txt || FAIL=1
python3 scripts/verify_m20.py summary0_13 /home/user/knowledge/kyouen-research/_fastlane-q5-m20-kit/output/m20s0_13 2>&1 | tee pub/output/summary0_13.txt || FAIL=1

step "1e. controlW (Node re-discovery of m=15..19 mu witnesses)"
node scripts/search_mu5.js controlW output/m20s14/controlw_witnesses.jsonl \
  > pub/output/controlw_node.json 2>&1
echo "controlw rc=$?"
grep -q '"fail":0' pub/output/controlw_node.json || FAIL=1

step "1f. controlw geometric (third-lineage verifier on the same 5 witnesses)"
python3 scripts/verify_witness_q5.py output/m20s14/controlw_witnesses.jsonl \
  > pub/output/controlw_geometric.txt 2>&1
echo "controlw geometric rc=$?"
grep -q FAIL pub/output/controlw_geometric.txt && FAIL=1

step "2a. stage2 sample dump (perm 0 = (2,4,4,4), perm 1 = (3,3,4,4), 30k pairs each)"
mkdir -p output/stage2
OUT=output/stage2/s14_p0.jsonl PAIR_FROM=0 PAIR_TO=30000 \
  DUMP_SEARCHED=output/stage2/searched \
  node scripts/search_mu5.js run 20 14 0 1 > output/stage2/p0.stdout 2>&1
echo "p0 rc=$?"
OUT=output/stage2/s14_p1.jsonl PAIR_FROM=0 PAIR_TO=30000 \
  DUMP_SEARCHED=output/stage2/searched \
  node scripts/search_mu5.js run 20 14 1 2 > output/stage2/p1.stdout 2>&1
echo "p1 rc=$?"

step "2b. stage2 independent Python re-elimination"
python3 scripts/make_result.py output/stage2/s14_p0.jsonl output/stage2/result_p0.json
python3 scripts/make_result.py output/stage2/s14_p1.jsonl output/stage2/result_p1.json
SEARCHED_PREFIX=output/stage2/searched RESULT_FILE=output/stage2/result_p0.json \
  python3 scripts/verify_stage_q5.py stage2 20 14 0 2>&1 | tee pub/output/stage2_s14_p0.txt || FAIL=1
SEARCHED_PREFIX=output/stage2/searched RESULT_FILE=output/stage2/result_p1.json \
  python3 scripts/verify_stage_q5.py stage2 20 14 1 2>&1 | tee pub/output/stage2_s14_p1.txt || FAIL=1

step "3. determinism: re-run two representative chunks, byte-compare"
mkdir -p output/determinism
OUT=output/determinism/p0_0_100000.jsonl PAIR_FROM=0 PAIR_TO=100000 \
  DUMP_WITNESS=output/determinism/witness.jsonl \
  timeout 250 node scripts/search_mu5.js run 20 14 0 1 > output/determinism/p0.stdout 2>&1
RC0=$?
OUT=output/determinism/p1_0_100000.jsonl PAIR_FROM=0 PAIR_TO=100000 \
  DUMP_WITNESS=output/determinism/witness.jsonl \
  timeout 250 node scripts/search_mu5.js run 20 14 1 2 > output/determinism/p1.stdout 2>&1
RC1=$?
{
  echo "determinism re-run $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "p0_0_100000 rc=$RC0"
  cmp output/determinism/p0_0_100000.jsonl output/m20s14/p0_0_100000.jsonl \
    && echo "p0_0_100000: BYTE-IDENTICAL PASS" || echo "p0_0_100000: FAIL"
  echo "p1_0_100000 rc=$RC1"
  cmp output/determinism/p1_0_100000.jsonl output/m20s14/p1_0_100000.jsonl \
    && echo "p1_0_100000: BYTE-IDENTICAL PASS" || echo "p1_0_100000: FAIL"
} | tee pub/output/determinism_s14.txt
grep -q FAIL pub/output/determinism_s14.txt && FAIL=1

step "4. witness geometry re-verification (third-lineage verifier)"
python3 scripts/verify_witness_q5.py pub/output/witness_upper15_m20.jsonl 2>&1 | tee pub/output/witness_verify_m20.txt || FAIL=1

step "5. chunk manifest"
{
  echo "chunks_s14_manifest — $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "done chunks: $(ls output/m20s14/*.done | wc -l)"
  ls output/m20s14/*.done | sed 's|output/m20s14/||; s|\.jsonl\.done||' | sort
} > pub/output/chunks_s14_manifest.txt
head -3 pub/output/chunks_s14_manifest.txt

step "6. MANIFEST-sha256"
( cd pub && find . -type f ! -name MANIFEST-sha256 | sort | xargs sha256sum ) > pub/output/MANIFEST-sha256
wc -l pub/output/MANIFEST-sha256

echo
echo "=== BATTERY $([ $FAIL -eq 0 ] && echo ALL-PASS || echo HAS-FAILURES) ==="
exit $FAIL
