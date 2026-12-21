#!/bin/bash
# Reproduction driver for the q0=81..100 first-table extension + 11x11
# denominator-set certification (高速レーン 0230z, 2026-12-17).
# Total wall time ~25 min on 1 cgroup-limited core. All outputs are
# deterministic (byte-identical on rerun; see determinism-sha256.txt).
set -e
B=config_enum_big.js   # memory-bounded variant, used for all campaign runs

# stage 1: s=150 probes for all 20 denominators
for q in $(seq 81 100); do
  node scripts/$B --q0 $q --s 150 --blocks 24 --maxConfigs 5 \
    --json outputs/probe-q${q}-s150.json
done
# stage 2: escalation probes (NO_CONFIG with null minSpan5 at s=150)
for q in 81 87 91 93 95 96 99; do
  node scripts/$B --q0 $q --s 200 --blocks 24 --maxConfigs 5 \
    --json outputs/probe-q${q}-s200.json
done
node scripts/$B --q0 99 --s 250 --blocks 32 --maxConfigs 5 --json outputs/probe-q99-s250.json
node scripts/$B --q0 99 --s 300 --blocks 32 --maxConfigs 5 --json outputs/probe-q99-s300.json
# stage 3: closure runs at s = probe upper bound (one-run exactness lemma)
node scripts/$B --q0 81 --s 203 --blocks 24 --maxConfigs 5 --json outputs/closure-q81-s203.json
node scripts/$B --q0 83 --s 166 --blocks 24 --maxConfigs 5 --json outputs/closure-q83-s166.json
node scripts/$B --q0 84 --s 168 --blocks 24 --maxConfigs 5 --json outputs/closure-q84-s168.json
node scripts/$B --q0 85 --s 170 --blocks 24 --maxConfigs 5 --json outputs/closure-q85-s170.json
node scripts/$B --q0 87 --s 211 --blocks 24 --maxConfigs 5 --json outputs/closure-q87-s211.json
node scripts/$B --q0 89 --s 171 --blocks 24 --maxConfigs 5 --json outputs/closure-q89-s171.json
node scripts/$B --q0 93 --s 229 --blocks 24 --maxConfigs 5 --json outputs/closure-q93-s229.json
node scripts/$B --q0 97 --s 161 --blocks 24 --maxConfigs 5 --json outputs/closure-q97-s161.json
node scripts/$B --q0 99 --s 304 --blocks 32 --maxConfigs 5 --json outputs/closure-q99-s304.json
node scripts/$B --q0 100 --s 168 --blocks 24 --maxConfigs 5 --json outputs/closure-q100-s168.json
# stage 4: table build + consistency battery + independent verifications
python3 scripts/build_table_ext.py          # -> outputs/first-table-q0-81-100.json
python3 scripts/check_ext.py               # 199 checks, allPass
python3 scripts/witness_verify.py           # 20/20 independent geometric check
python3 scripts/structure_analysis.py       # -> outputs/structure-observations.json
# stage 5: 11x11 board denominator set (universal, complete config enumeration)
for s in 10 11 12 13 14; do
  node scripts/config_enum_all.js --s $s --json outputs/denom-set-s${s}.json
done
python3 scripts/board11_census.py          # independent triple census + circle dump
