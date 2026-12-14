#!/bin/bash
# fwdpin1545.sh <deadline-epoch> -- pin-horizon forward side batch #2 (1545z claim 370db849)
# 8 rows: 23952 23933 40461 30820 34849 31507 21162 48489 (cheapest-first by partner gate nodes)
# Per row: gate 4 independent fresh-cold passes @15M (node-exact on replay fields 4-8),
# then pinned third_impl.js A/B pair @15M (node-identical on fields 1-8,10-, wallS excluded).
# Partner ledgers pinned verbatim below; agreement checked IN-DRIVER
# (GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH); disagreement logged PINHZ_CONFLICT
# without aborting remaining rows. HARDENED: empty/short/corrupt output = hard error,
# never INDET. RESUME-SAFE: done rows/passes/sides skipped (# replay_done guards).
# Verdicts are NOT consumed; all rows remain adoption-pending scratch.
B=/home/user/knowledge/kyouen-research/_n11-pinhorizon-side-1545z-20261214-bank
WORK=/home/user/kwork/nfwd1545
mkdir -p "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$B/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$B/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$B/output/fwdpin1545.log

# expected partner ledgers: row gate_res gate_nodes third_res third_nodes (all @15M)
declare -A EG=( [23952]="2 1156298" [23933]="2 1265496" [40461]="2 1627985" [30820]="2 1655796" [34849]="2 1663169" [31507]="2 1767547" [21162]="2 1868186" [48489]="2 1883580" )
declare -A ET=( [23952]="2 1286819" [23933]="2 1414590" [40461]="2 1818257" [30820]="2 1869045" [34849]="2 1863639" [31507]="2 1996836" [21162]="2 2100283" [48489]="2 2138153" )

echo "$(date -u +%F' '%T) FWDPIN1545_START pid=$$ deadline=$DL bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

facts() { awk -F, -v r=$1 '$1==r {print $2"\\t"$3}' "$B/input/facts.txt"; }

for row in 23952 23933 40461 30820 34849 31507 21162 48489; do
  [ -s "$B/output/r${row}.done" ] && [ -s "$B/output/r${row}.third.done" ] && { echo "$(date -u +%T) r$row SKIP (done)" >> "$LOG"; continue; }
  if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP before r$row" >> "$LOG"; exit 0; fi
  IFS=$'\\t' read -r key legal <<< "$(facts "$row")"
  if [ -z "$key" ] || [ -z "$legal" ]; then echo "$(date -u +%T) r$row FACTS_READ_FAIL -- skip row" >> "$LOG"; continue; fi
  lo=${key%%:*}; hi=${key#*:}
  echo "$(date -u +%T) START r$row key=$key legal=$legal" >> "$LOG"

  # ---- gate battery (4 passes @15M) ----
  if [ ! -s "$B/output/r${row}.done" ]; then
    for i in 1 2 3 4; do
      [ -s "$B/output/r${row}.15000000.pp${i}.out" ] && grep -aq "# replay_done" "$B/output/r${row}.15000000.pp${i}.out" || \\
      "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \\
        --exact-replay="$B/input/r${row}.input.csv" --exact-replay-budget=15000000 \\
        > "$B/output/r${row}.15000000.pp${i}.out" 2> "$B/output/r${row}.15000000.pp${i}.err"
      # HARDENED: pass output must exist, be non-empty, and contain a replay line
      if [ ! -s "$B/output/r${row}.15000000.pp${i}.out" ] || ! grep -aq "^replay," "$B/output/r${row}.15000000.pp${i}.out"; then
        echo "$(date -u +%T) r$row GATE_HARD_FAIL pp$i (empty/short/corrupt) -- ABORT ROW" >> "$LOG"
        continue 2
      fi
    done
    f1=$(grep -a "^replay," "$B/output/r${row}.15000000.pp1.out" | cut -d, -f4-8)
    f2=$(grep -a "^replay," "$B/output/r${row}.15000000.pp2.out" | cut -d, -f4-8)
    f3=$(grep -a "^replay," "$B/output/r${row}.15000000.pp3.out" | cut -d, -f4-8)
    f4=$(grep -a "^replay," "$B/output/r${row}.15000000.pp4.out" | cut -d, -f4-8)
    if [ -z "$f1" ] || [ -z "$f4" ]; then echo "$(date -u +%T) r$row GATE_PARSE_FAIL -- ABORT ROW" >> "$LOG"; continue; fi
    if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
      res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
      if [ "$res" = "0" ]; then
        echo "$(date -u +%T) r$row 15M 4/4 INDET (partner resolved @15M) -> PINHZ_CONFLICT-CANDIDATE, 30M escalation" >> "$LOG"
        ok=1
        for i in 1 2 3 4; do
          [ -s "$B/output/r${row}.30000000.pp${i}.out" ] && grep -aq "# replay_done" "$B/output/r${row}.30000000.pp${i}.out" || \\
          "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \\
            --exact-replay="$B/input/r${row}.input.csv" --exact-replay-budget=30000000 \\
            > "$B/output/r${row}.30000000.pp${i}.out" 2> "$B/output/r${row}.30000000.pp${i}.err"
          [ -s "$B/output/r${row}.30000000.pp${i}.out" ] && grep -aq "^replay," "$B/output/r${row}.30000000.pp${i}.out" || ok=0
        done
        [ "$ok" = "1" ] || { echo "$(date -u +%T) r$row 30M GATE_HARD_FAIL -- ABORT ROW" >> "$LOG"; continue; }
        f5=$(grep -a "^replay," "$B/output/r${row}.30000000.pp1.out" | cut -d, -f4-8)
        f6=$(grep -a "^replay," "$B/output/r${row}.30000000.pp2.out" | cut -d, -f4-8)
        f7=$(grep -a "^replay," "$B/output/r${row}.30000000.pp3.out" | cut -d, -f4-8)
        f8=$(grep -a "^replay," "$B/output/r${row}.30000000.pp4.out" | cut -d, -f4-8)
        if [ "$f5" = "$f6" ] && [ "$f5" = "$f7" ] && [ "$f5" = "$f8" ] && [ -n "$f5" ]; then
          res2=$(echo "$f5" | cut -d, -f4); nodes2=$(echo "$f5" | cut -d, -f5)
          echo "$res2 $nodes2 30000000" > "$B/output/r${row}.done"
          if [ "$res2" = "0" ]; then
            echo "$(date -u +%T) r$row 30M 4/4 INDET (gate-indef-30m) -- PINHZ_CONFLICT vs partner ${EG[$row]}" >> "$LOG"
          else
            echo "$(date -u +%T) r$row 30M 4/4 result=$res2 nodes=$nodes2 -- PINHZ_CONFLICT vs partner ${EG[$row]}@15M" >> "$LOG"
          fi
        else
          echo "$(date -u +%T) r$row 30M NOT_NODE_EXACT: [$f5][$f6][$f7][$f8]" >> "$LOG"
        fi
      else
        echo "$res $nodes 15000000" > "$B/output/r${row}.done"
        exp=${EG[$row]}
        if [ "$res $nodes" = "$exp" ]; then
          echo "$(date -u +%T) r$row 15M 4/4 node-exact result=$res nodes=$nodes GATE_PARTNER_MATCH ($exp)" >> "$LOG"
        else
          echo "$(date -u +%T) r$row PINHZ_CONFLICT gate [$res $nodes] vs partner [$exp] -- WIN/LOSS flag at assembly" >> "$LOG"
        fi
      fi
    else
      echo "$(date -u +%T) r$row 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4]" >> "$LOG"
    fi
  fi

  # ---- third-impl pair @15M ----
  if [ ! -s "$B/output/r${row}.third.done" ]; then
    cap=15000000
    ta="$B/output/r${row}.third.A.${cap}"
    [ -s "$ta" ] || (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$ta")
    if [ ! -s "$ta" ] || [ "$(cut -d, -f1 "$ta" 2>/dev/null)" != "third" ]; then
      echo "$(date -u +%T) r$row third.A HARD_FAIL (empty/corrupt) -- ABORT ROW" >> "$LOG"; continue
    fi
    res=$(cut -d, -f6 "$ta")
    if [ "$res" = "1" ] || [ "$res" = "2" ]; then
      tb="$B/output/r${row}.third.B.${cap}"
      [ -s "$tb" ] || (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$tb")
      if [ ! -s "$tb" ] || [ "$(cut -d, -f1 "$tb" 2>/dev/null)" != "third" ]; then
        echo "$(date -u +%T) r$row third.B HARD_FAIL (empty/corrupt) -- ABORT ROW" >> "$LOG"; continue
      fi
      A=$(cut -d, -f1-8,10- "$ta")
      Bv=$(cut -d, -f1-8,10- "$tb")
      if [ "$A" = "$Bv" ]; then
        nodes=$(cut -d, -f7 "$ta")
        echo "$res $nodes $cap pair-identical" > "$B/output/r${row}.third.done"
        exp=${ET[$row]}
        if [ "$res $nodes" = "$exp" ]; then
          echo "$(date -u +%T) r$row third pair node-identical cap=$cap result=$res nodes=$nodes THIRD_PARTNER_MATCH ($exp)" >> "$LOG"
        else
          echo "$(date -u +%T) r$row PINHZ_CONFLICT third [$res $nodes] vs partner [$exp] -- WIN/LOSS flag at assembly" >> "$LOG"
        fi
      else
        echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=$cap" >> "$LOG"
      fi
    elif [ "$res" = "0" ]; then
      echo "$(date -u +%T) r$row third INDET @15M (partner resolved @15M) -- PINHZ_CONFLICT-CANDIDATE" >> "$LOG"
      echo "0 $(cut -d, -f7 "$ta") $cap indef" > "$B/output/r${row}.third.done"
    else
      echo "$(date -u +%T) r$row third UNPARSEABLE field6=[$res] -- ABORT ROW" >> "$LOG"
    fi
  fi
done
echo "$(date -u +%T) FWDPIN1545_DONE (batch complete)" >> "$LOG"
