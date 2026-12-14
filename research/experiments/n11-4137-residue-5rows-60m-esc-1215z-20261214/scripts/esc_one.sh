#!/bin/bash
# esc_one.sh <row> <mode>  — 60M side escalation for one class-4137 lane row
#   mode=full      : gate 60M 4-pass battery; if resolved -> third A/B 60M (unless lane third already resolved at 30M)
#   mode=thirdonly : third A/B 60M only (lane gate resolved, lane third INDET at 30M)
# Resume-safe: pass files and third files are content-validated and skipped when complete.
# All outputs under the 1115z knowledge bank dir (durability deviation from the
# 1002z published original, whose W was /home/user/kwork/esc4137/r<row>: the
# 2026-12-14 container wipes destroyed kwork twice, so raws now go to the
# durable knowledge mount; logic otherwise byte-identical).
# Source: n11-4137-r2288-r2289-60m-esc-watcher-1002z-20261213/scripts/esc_one.sh
# (git blob a3e70325a9da92558f28642fe89523a0b9f00510).
set -u
row=$1
mode=$2
W=/home/user/knowledge/kyouen-research/_n11-4137-residue-5rows-esc-1115z-20261214-bank/esc4137/r$row
L=/home/user/knowledge/kyouen-research/_n11-174th-class4137-lane
BIN=/home/user/kwork/esc4137-bin
LOG=$L/output/lane4137.log
mkdir -p "$W"

# --- facts (fresh full read; stale-cache lesson) ---
facts=$(cat "$L/input/rows2276-2331-facts.txt" | awk -F, -v r="$row" '$1==r {print; exit}')
if [ -z "$facts" ]; then
  echo "$(date -u +%T) R${row}ESC FACTS_READ_FAIL row=$row" >> "$W/esc.log"
  exit 1
fi
key=$(echo "$facts" | cut -d, -f2)
legal=$(echo "$facts" | cut -d, -f3)
lo=$(echo "$key" | cut -d: -f1)
hi=$(echo "$key" | cut -d: -f2)
[ -z "$lo" ] && { echo "$(date -u +%T) R${row}ESC FACTS_PARSE_FAIL ($facts)" >> "$W/esc.log"; exit 1; }

cp "$L/bin/host_bin" "$BIN/host_bin" && chmod +x "$BIN/host_bin"
cp "$L/third/third_impl.js" "$BIN/third_impl.js"
cp "$L/input/r$row.input.csv" "$W/r$row.input.csv"
echo "$(date -u +%T) R${row}ESC_START mode=$mode bin=$(sha256sum "$BIN/host_bin" | cut -c1-16) key=$key legal=$legal" >> "$W/esc.log"

gate_result=""; gate_nodes=""
if [ "$mode" = "full" ]; then
  # ---- gate 60M 4-pass battery ----
  for i in 1 2 3 4; do
    outf="$W/r$row.60000000.pp$i.out"
    if [ -s "$outf" ] && grep -aq "# replay_done" "$outf" && grep -aq "^replay," "$outf"; then
      echo "$(date -u +%T) pass$i cached: $(grep -a '^replay,' "$outf" | cut -d, -f4-8)" >> "$W/esc.log"
      continue
    fi
    "$BIN/host_bin" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$W/r$row.input.csv" --exact-replay-budget=60000000 \
      > "$outf" 2> "$W/r$row.60000000.pp$i.err"
    echo "$(date -u +%T) pass$i done: $(grep -a '^replay,' "$outf" | cut -d, -f4-8)" >> "$W/esc.log"
  done
  f1=$(grep -a '^replay,' "$W/r$row.60000000.pp1.out" | cut -d, -f4-8)
  f2=$(grep -a '^replay,' "$W/r$row.60000000.pp2.out" | cut -d, -f4-8)
  f3=$(grep -a '^replay,' "$W/r$row.60000000.pp3.out" | cut -d, -f4-8)
  f4=$(grep -a '^replay,' "$W/r$row.60000000.pp4.out" | cut -d, -f4-8)
  echo "$(date -u +%T) sigs [$f1][$f2][$f3][$f4]" >> "$W/esc.log"
  if [ -n "$f1" ] && [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    gate_result=$(echo "$f1" | cut -d, -f4)
    gate_nodes=$(echo "$f1" | cut -d, -f5)
    echo "$gate_result $gate_nodes 60000000 esc" > "$W/r$row.esc.gate"
    echo "$(date -u +%T) R${row}ESC gate result=$gate_result nodes=$gate_nodes" >> "$W/esc.log"
    if [ "$gate_result" != "1" ] && [ "$gate_result" != "2" ]; then
      echo "$(date -u +%T) R${row}ESC gate INDET at 60M (esc-indef-60m) — coordinator call" >> "$W/esc.log"
      echo "$gate_result $gate_nodes 60000000 esc-indef-60m" > "$W/r$row.esc.indef60"
      exit 0
    fi
  else
    echo "$(date -u +%T) R${row}ESC gate NOT_NODE_EXACT or empty at 60M" >> "$W/esc.log"
    echo "bad $f1 60000000 esc-not-node-exact" > "$W/r$row.esc.indef60"
    exit 1
  fi
else
  # thirdonly: gate verdict comes from the lane log
  gl=$(cat "$LOG" | grep -aoE "r$row (15|30)M 4/4 node-exact result=[0-9] nodes=[0-9]+" | tail -1)
  gate_result=$(echo "$gl" | grep -oE 'result=[0-9]' | cut -d= -f2)
  gate_nodes=$(echo "$gl" | grep -oE 'nodes=[0-9]+' | cut -d= -f2)
  echo "$(date -u +%T) lane gate verdict: result=$gate_result nodes=$gate_nodes ($gl)" >> "$W/esc.log"
  if [ -z "$gate_result" ]; then
    echo "$(date -u +%T) R${row}ESC lane gate verdict not found — abort" >> "$W/esc.log"
    exit 1
  fi
fi

# ---- third stage ----
# If the lane already resolved third at 30M for this row, no third 60M needed.
if cat "$LOG" | grep -aq "r$row third pair node-identical"; then
  echo "$(date -u +%T) lane third already resolved at 30M — skip third 60M" >> "$W/esc.log"
  echo "$gate_result $gate_nodes 60000000 esc-gateonly (lane third resolved at 30M)" > "$W/r$row.esc.done"
  exit 0
fi

run_third () {  # $1=side $2=cap
  local side=$1 cap=$2
  local outf="$W/r$row.third.$side.$cap"
  if [ -s "$outf" ] && grep -aq "^third," "$outf"; then
    echo "$(date -u +%T) third $side@$cap cached: $(head -1 "$outf")" >> "$W/esc.log"
    return 0
  fi
  node "$BIN/third_impl.js" --lo="$lo" --hi="$hi" --stones=5 --legal="$legal" --row="$row" --cap="$cap" > "$outf" 2>>"$W/esc.log"
  echo "$(date -u +%T) third $side@$cap: $(head -1 "$outf")" >> "$W/esc.log"
}

for cap in 60000000 90000000; do
  run_third A "$cap"
  run_third B "$cap"
  ta=$(head -1 "$W/r$row.third.A.$cap" 2>/dev/null)
  tb=$(head -1 "$W/r$row.third.B.$cap" 2>/dev/null)
  if [ -z "$ta" ] || [ -z "$tb" ]; then echo "$(date -u +%T) third@$cap empty output" >> "$W/esc.log"; continue; fi
  # pair identity: fields 1-8 and 10- (field 9 = wallS excluded)
  ia=$(echo "$ta" | cut -d, -f1-8); ib=$(echo "$tb" | cut -d, -f1-8)
  ja=$(echo "$ta" | cut -d, -f10-); jb=$(echo "$tb" | cut -d, -f10-)
  tres=$(echo "$ta" | cut -d, -f6)
  if [ "$ia" = "$ib" ] && [ "$ja" = "$jb" ]; then
    echo "$(date -u +%T) R${row}ESC third@$cap pair node-identical result=$tres" >> "$W/esc.log"
    if [ "$tres" = "0" ]; then
      echo "$(date -u +%T) third@$cap INDET (field6=0) -> escalate cap" >> "$W/esc.log"
      continue
    fi
    if [ "$tres" != "$gate_result" ]; then
      echo "$(date -u +%T) R${row}ESC *** GATE/THIRD RESULT CONFLICT gate=$gate_result third=$tres *** FLAG" >> "$W/esc.log"
      echo "$gate_result/$tres conflict 60000000 esc-conflict" > "$W/r$row.esc.CONFLICT"
      exit 1
    fi
    echo "$tres $(echo "$ta" | cut -d, -f7) $cap esc (gate $gate_result/$gate_nodes)" > "$W/r$row.esc.done"
    echo "$(date -u +%T) R${row}ESC_DONE result=$tres agrees with gate $gate_result" >> "$W/esc.log"
    exit 0
  else
    echo "$(date -u +%T) R${row}ESC *** THIRD PAIR MISMATCH @$cap *** FLAG" >> "$W/esc.log"
    echo "mismatch $cap esc-pair-mismatch" > "$W/r$row.esc.CONFLICT"
    exit 1
  fi
done
echo "$(date -u +%T) R${row}ESC third INDET even at 90M — esc.thirdindef90 recorded" >> "$W/esc.log"
echo "0 0 90000000 esc-thirdindef90 (gate $gate_result/$gate_nodes)" > "$W/r$row.esc.done"
