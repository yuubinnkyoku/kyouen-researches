#!/bin/bash
# W65 detached compute driver (idempotent; continues across omp rounds).
cd "$(dirname "$0")" || exit 1
export PATH=$HOME/.local/bin:$PATH
RUN="uv run --locked --with python-sat==1.9.dev21 python w65_budget.py"
KS="7 8 9 10 11 12 41 42 43 44"
log() { echo "[w65 $(date -Is)] $*" >> w65_driver.log; }
# Wait for pre-existing cadical195 1M runs to finish (receipts appear at end).
while pgrep -f "w65_budget.py --solver cadical195 --budget 1000000" > /dev/null; do sleep 20; done
# Phase 1: Cadical195 1M for every k lacking a receipt (unit-clause, no proof).
printf '%s\n' $KS | xargs -P 2 -I{} bash -c "[ -f output/p2207-class-113/d\$((2207-1-{}))/receipt_budget1000000.json ] || $RUN --solver cadical195 --budget 1000000 --ks {} > w65_1m_c195_k{}.log 2>&1"
log "phase1 cadical195 1M complete"
# Phase 1b: DRAT for every 1M UNSAT still lacking a check (sequential; proof RAM).
for k in $KS; do
  f="output/p2207-class-113/d$((2206-k))/receipt_budget1000000.json"
  [ -f "$f" ] || continue
  if python3 - "$f" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
sys.exit(0 if r.get("status")=="SOLVER_UNSAT" and "check" not in r else 1)
PY
  then
    $RUN --solver cadical195 --budget 1000000 --proof --force --ks "$k" >> w65_1m_c195_proof_k$k.log 2>&1
    log "phase1b proof verified-or-not for k=$k"
  fi
done
# Phase 2: alternate solver (Kissat 4.0.4) for every k still UNKNOWN at 1M.
for k in $KS; do
  f="output/p2207-class-113/d$((2206-k))/receipt_budget1000000.json"
  [ -f "$f" ] || continue
  if python3 - "$f" <<'PY'
import json,sys
r=json.load(open(sys.argv[1]))
sys.exit(0 if r.get("status")=="UNKNOWN" else 1)
PY
  then
    $RUN --solver kissat404 --budget 1000000 --ks "$k" > w65_1m_kissat_k$k.log 2>&1
    log "phase2 kissat done k=$k"
  fi
done
log "all phases done"
touch w65_all_done
