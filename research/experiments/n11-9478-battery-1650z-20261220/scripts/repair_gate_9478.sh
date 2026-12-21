#!/bin/bash
# repair_gate_9478.sh (0215z takeover): deterministic re-measurement of the
# gate passes missing from the published merged raw-gate-passes.txt for the
# 5 done keys 267607/271462/322467/323953 (all 4 passes) and 322796 (pp3/pp4;
# pp1/pp2 published nodes 7267929). Appends to output/raw/raw-gate-passes.txt
# (append-only); existing rows are skip-grep'd, so re-running is a no-op.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
NODE=node
JSREPLAY="$ROOT/scripts/jsreplay.js"
CAP15=15000000
sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT $1"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
gate_pass() { # $1=keyid $2=lo $3=hi $4=legal $5=passtag
  if grep -q "^$1,$CAP15,$5,replay," "$RAW/raw-gate-passes.txt" 2>/dev/null; then
    echo "GATE $1 $5 skip (already present)"; return 0
  fi
  printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$1" "$2" "$3" "$4" > "$ROOT/input/gate-$1.csv"
  "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$1.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
    | sed "s/^/$1,$CAP15,$5,/" >> "$RAW/raw-gate-passes.txt"
}
ts() { date -u +%H:%M:%SZ; }
echo "REPAIR_START $(ts)"
# keyid lo hi legal  (from input/keys-9478.txt)
while read -r kid key legal; do
  case "$kid" in
    267607|271462|322467|323953|322796) ;;
    *) continue ;;
  esac
  lo="${key%%:*}"; hi="${key##*:}"
  for pp in pp1 pp2 pp3 pp4; do
    gate_pass "$kid" "$lo" "$hi" "$legal" "$pp"
    echo "GATE $kid $pp done $(ts)"
  done
done < "$ROOT/input/keys-9478.txt"
echo "REPAIR_END $(ts)"
