#!/bin/bash
# W65 driver (2026-12-15): 1M-budget retry + alternate solvers for the
# p=2207 candidate-B UNKNOWN k.  Sequential phases; at most 2 concurrent
# solver runs (8 GB box shared with other W jobs).  Idempotent: a k whose
# receipt already exists is skipped, so a killed driver can be rerun.
cd "$(dirname "$0")" || exit 1
export PATH=$HOME/.local/bin:$PATH
REL="uv run --locked --with python-sat==1.9.dev21 python w65_budget.py"
REC="output/p2207-class-113"
KS="7 8 9 11 12 41 42 43 44"
log() { echo "[w65 $(date -Is)] $*" >> w65_driver2.log; }

receipt() { echo "$REC/d$((2206-$1))/receipt_$2.json"; }
have() { [ -f "$(receipt "$1" "$2")" ]; }

status_is() { # status_is k tag expected-status
  python3 - "$(receipt "$1" "$2")" "$3" <<'PY'
import json, sys
try:
    r = json.load(open(sys.argv[1]))
except Exception:
    sys.exit(1)
sys.exit(0 if r.get("status") == sys.argv[2] else 1)
PY
}

run2() { # run2: wait until fewer than 2 background runs remain
  while [ "$(jobs -rp | wc -l)" -ge 2 ]; do sleep 10; done
}

# --- Phase 0: wait for the two 1M runs left over from the previous round ---
while pgrep -f "w65_budget.py --solver cadical195 --budget 1000000 --ks [89]$" > /dev/null; do
  sleep 20
done
log "phase0 leftover k=8,9 finished"

# --- Phase 1: Cadical195, 1M conflicts, no proof (status only) ---
for k in $KS; do
  have "$k" budget1000000 && continue
  run2
  $REL --solver cadical195 --budget 1000000 --ks "$k" > w65_1m_c195_k$k.log 2>&1 &
done
wait
log "phase1 cadical195 1M status complete"

# --- Phase 1b: DRAT proof + drat-trim for every 1M UNSAT (sequential: RAM) ---
for k in $KS; do
  have "$k" budget1000000 || continue
  status_is "$k" budget1000000 SOLVER_UNSAT || continue
  python3 - "$(receipt "$k" budget1000000)" <<'PY' || continue
import json, sys
r = json.load(open(sys.argv[1]))
sys.exit(0 if "check" not in r else 1)
PY
  $REL --solver cadical195 --budget 1000000 --proof --force --ks "$k" \
      > w65_1m_c195_proof_k$k.log 2>&1
  log "phase1b proof k=$k done"
done
log "phase1b all 1M UNSAT proofs done"

# --- Phase 2: alternate solvers, same 1M budget, on every k UNKNOWN at 1M ---
for k in $KS; do
  have "$k" budget1000000 || continue
  status_is "$k" budget1000000 UNKNOWN || continue
  for solver in kissat404 cadical300 glucose42; do
    have "$k" ${solver}_budget1000000 && continue
    run2
    $REL --solver "$solver" --budget 1000000 --ks "$k" \
        > w65_1m_${solver}_k$k.log 2>&1 &
  done
  wait
done
log "phase2 alternate solvers done"

# --- Phase 2c: control - alternate solvers at a k CaDiCaL195 solves at 1M ---
for solver in kissat404 cadical300 glucose42; do
  have 10 ${solver}_budget1000000 && continue
  run2
  $REL --solver "$solver" --budget 1000000 --ks 10 \
      > w65_1m_${solver}_k10.log 2>&1 &
done
wait
log "phase2c control k=10 done"

uv run --locked --with python-sat==1.9.dev21 python w65_summarize.py \
    > w65_summarize.log 2>&1
log "all phases done"
touch w65_all_done
