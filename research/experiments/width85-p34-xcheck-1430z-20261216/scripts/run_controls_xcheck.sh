#!/bin/bash
# run_controls_xcheck.sh — width85 kit third-party xcheck (1430z): controls re-run.
# Each control is executed 3 times; run1 output is compared byte-wise with the
# published kit output (elapsedMs is a machine timing field and is excluded
# where the published kit itself excluded it; sweep states keep elapsedMs but
# the comparison strips it, as in run_compare_w85.json).
set -u
cd "$(dirname "$0")"
OUT=../output_xcheck
mkdir -p "$OUT"
SWEEP=/home/user/sweep

# CTRL-A: w=26 L=12 (published command: node width_sweep_L.mjs 26 20000000 100 12)
for i in 1 2 3; do
  rm -f $SWEEP/state_w26_L12.json
  node width_sweep_L.mjs 26 20000000 100 12 > "$OUT/ctrlA_run${i}.log" 2>/dev/null
  cp $SWEEP/state_w26_L12.json "$OUT/state_w26_L12_run${i}.json"
done

# CTRL-B: w=69 L=17 (published: node width_sweep_L.mjs 69 1000000000 200 17)
for i in 1 2 3; do
  rm -f $SWEEP/state_w69_L17.json
  node width_sweep_L.mjs 69 1000000000 200 17 > "$OUT/ctrlB_run${i}.log" 2>/dev/null
  cp $SWEEP/state_w69_L17.json "$OUT/state_w69_L17_run${i}.json"
done

# ACCT-L18: node g0_accounting_L18.mjs 18 85 87
for i in 1 2 3; do
  node g0_accounting_L18.mjs 18 85 87 > "$OUT/acct_L18_run${i}.json" 2>/dev/null
done

# coverage audit: node cert_coverage_audit.mjs
for i in 1 2 3; do
  node cert_coverage_audit.mjs > "$OUT/audit_run${i}.json" 2>/dev/null
done

# CTRL-A survivor check: node ctrlA_survivor_check.mjs
for i in 1 2 3; do
  node ctrlA_survivor_check.mjs > "$OUT/ctrlA_survivor_run${i}.json" 2>/dev/null
done
echo "controls done"
