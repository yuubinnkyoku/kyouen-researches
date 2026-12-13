#!/bin/bash
# lane20418.sh <deadline-epoch> -- long-term lane  (227th prep session, nominal): class-20418 segment
# (probe worklist rows 8194..8252, 59 rows, full class) gate 4-pass battery + third-impl pair.
# Protocol identical to the 150th-lane class-31600 battery + 143rd-lane gate battery:
#   gate: 4 independent fresh-cold passes @15M (node-exact on replay fields 4-8);
#         4/4 INDET -> decisive 30M battery (4 more passes).
#   third: pinned third_impl.js pair (A/B) at the resolving cap, node-identical
#         on fields 1-8,10- (wallS excluded); 15M INDET -> 30M.
# Resume-safe (per-pass .out with "# replay_done" skipped; .done rows skipped).
# Reset-safe: all outputs on the knowledge mount; binary restored from lane bin.
# Verdicts are NOT consumed here; all rows remain adoption-pending scratch.
LANE=/home/user/knowledge/kyouen-research/_n11-227th-class20418-lane
WORK=/home/user/kwork/n20418
mkdir -p "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$LANE/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || { cp "$LANE/third/third_impl.js" "$TJS"; }
DL="$1"
LOG=$LANE/output/lane20418.log
Q=$LANE/queue.txt

echo "$(date -u +%F' '%T) LANE20418_START pid=$$ deadline=$DL bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

# k18 calibration (gate 2 passes + third 1 pass) unless already recorded
if [ ! -s "$LANE/output/k18cal.gate.ok" ]; then
  for i in 1 2; do
    [ -s "$LANE/output/k18cal.pp$i.out" ] && grep -aq "# replay_done" "$LANE/output/k18cal.pp$i.out" || \
    "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$LANE/input/k18.input.csv" --exact-replay-budget=15000000 \
      > "$LANE/output/k18cal.pp$i.out" 2> "$LANE/output/k18cal.pp$i.err"
  done
  c1=$(grep -a "^replay," "$LANE/output/k18cal.pp1.out" | cut -d, -f4-8)
  c2=$(grep -a "^replay," "$LANE/output/k18cal.pp2.out" | cut -d, -f4-8)
  t1=$(cd "$WORK" && node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 2>/dev/null)
  echo "$t1" > "$LANE/output/k18cal.third.txt"
  texp="third,k18cal,5,88,88,2,3206199,1825665"
  if [ "$c1" = "88,0,15000000,2,2794769" ] && [ "$c1" = "$c2" ] && [ "${t1:0:38}" = "$texp" ]; then
    echo "$(date -u +%T) k18cal OK gate[$c1] third-pair-prefix-ok" >> "$LOG"; echo ok > "$LANE/output/k18cal.gate.ok"
  else
    echo "$(date -u +%T) k18cal MISMATCH [$c1][$c2][$t1] -- ABORT" >> "$LOG"; exit 1
  fi
fi

facts() { awk -F, -v r=$1 '$1==r {print $2"\t"$3}' "$LANE/input/rows8194-8252-facts.txt"; }

while read -r row; do
  [ -z "$row" ] && continue
  [ -s "$LANE/output/r${row}.done" ] && [ -s "$LANE/output/r${row}.third.done" ] && { echo "$(date -u +%T) r$row SKIP (done)" >> "$LOG"; continue; }
  if [ "$(date +%s)" -ge "$DL" ]; then echo "$(date -u +%T) DEADLINE_STOP before r$row" >> "$LOG"; exit 0; fi
  IFS=$'\t' read -r key legal <<< "$(facts "$row")"
  if [ -z "$key" ] || [ -z "$legal" ]; then echo "$(date -u +%T) r$row FACTS_READ_FAIL (empty key/legal) -- skip row" >> "$LOG"; continue; fi
  lo=${key%%:*}; hi=${key#*:}
  echo "$(date -u +%T) START r$row key=$key legal=$legal" >> "$LOG"

  # ---- gate battery ----
  if [ ! -s "$LANE/output/r${row}.done" ]; then
    for i in 1 2 3 4; do
      [ -s "$LANE/output/r${row}.15000000.pp${i}.out" ] && grep -aq "# replay_done" "$LANE/output/r${row}.15000000.pp${i}.out" || \
      "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
        --exact-replay="$LANE/input/r${row}.input.csv" --exact-replay-budget=15000000 \
        > "$LANE/output/r${row}.15000000.pp${i}.out" 2> "$LANE/output/r${row}.15000000.pp${i}.err"
    done
    f1=$(grep -a "^replay," "$LANE/output/r${row}.15000000.pp1.out" | cut -d, -f4-8)
    f2=$(grep -a "^replay," "$LANE/output/r${row}.15000000.pp2.out" | cut -d, -f4-8)
    f3=$(grep -a "^replay," "$LANE/output/r${row}.15000000.pp3.out" | cut -d, -f4-8)
    f4=$(grep -a "^replay," "$LANE/output/r${row}.15000000.pp4.out" | cut -d, -f4-8)
    if [ -z "$f1" ] || [ -z "$f4" ]; then echo "$(date -u +%T) r$row GATE_PARSE_FAIL" >> "$LOG"; continue; fi
    if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
      res=$(echo "$f1" | cut -d, -f4)
      if [ "$res" = "0" ]; then
        echo "$(date -u +%T) r$row 15M 4/4 INDET -> 30M escalation" >> "$LOG"
        for i in 1 2 3 4; do
          [ -s "$LANE/output/r${row}.30000000.pp${i}.out" ] && grep -aq "# replay_done" "$LANE/output/r${row}.30000000.pp${i}.out" || \
          "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
            --exact-replay="$LANE/input/r${row}.input.csv" --exact-replay-budget=30000000 \
            > "$LANE/output/r${row}.30000000.pp${i}.out" 2> "$LANE/output/r${row}.30000000.pp${i}.err"
        done
        f5=$(grep -a "^replay," "$LANE/output/r${row}.30000000.pp1.out" | cut -d, -f4-8)
        f6=$(grep -a "^replay," "$LANE/output/r${row}.30000000.pp2.out" | cut -d, -f4-8)
        f7=$(grep -a "^replay," "$LANE/output/r${row}.30000000.pp3.out" | cut -d, -f4-8)
        f8=$(grep -a "^replay," "$LANE/output/r${row}.30000000.pp4.out" | cut -d, -f4-8)
        if [ "$f5" = "$f6" ] && [ "$f5" = "$f7" ] && [ "$f5" = "$f8" ] && [ -n "$f5" ]; then
          res2=$(echo "$f5" | cut -d, -f4); nodes2=$(echo "$f5" | cut -d, -f5)
          if [ "$res2" = "0" ]; then
            echo "$(date -u +%T) r$row 30M 4/4 node-exact INDET (gate-indef-30m)" >> "$LOG"
            echo "0 $nodes2 30000000 indef" > "$LANE/output/r${row}.done"
          else
            echo "$(date -u +%T) r$row 30M 4/4 node-exact result=$res2 nodes=$nodes2" >> "$LOG"
            echo "$res2 $nodes2 30000000" > "$LANE/output/r${row}.done"
          fi
        else
          echo "$(date -u +%T) r$row 30M NOT_NODE_EXACT: [$f5][$f6][$f7][$f8]" >> "$LOG"
        fi
      else
        nodes=$(echo "$f1" | cut -d, -f5)
        echo "$(date -u +%T) r$row 15M 4/4 node-exact result=$res nodes=$nodes" >> "$LOG"
        echo "$res $nodes 15000000" > "$LANE/output/r${row}.done"
      fi
    else
      echo "$(date -u +%T) r$row 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4]" >> "$LOG"
    fi
  fi

  # ---- third-impl pair (at the gate-resolving cap; gate-indef rows still get a third measurement at 15M then 30M) ----
  if [ ! -s "$LANE/output/r${row}.third.done" ]; then
    # noderatio-v3 rule (0900z Dec-13 session; cross-cap node-count determinism
    # machine-verified: k18cal and r2221 byte-identical protocol fields at 15M vs
    # 30M): gate-resolved rows run the third pair directly at 2x the gate-resolving
    # cap. The third stops at the same r*g nodes either way, so the success path
    # costs the same, and rows with r*g > C no longer burn a doomed same-cap
    # attempt and become third-indef backlog. Gate-indef rows keep the 15M/30M
    # measurement path unchanged.
    gv=$(cut -d' ' -f1 "$LANE/output/r${row}.done" 2>/dev/null)
    gcap=$(cut -d' ' -f3 "$LANE/output/r${row}.done" 2>/dev/null)
    if [ "$gv" = "1" ] || [ "$gv" = "2" ]; then
      case "$gcap" in
        15000000) caplist="30000000" ;;
        30000000) caplist="60000000" ;;
        *) caplist="15000000 30000000" ;;
      esac
    else
      caplist="15000000 30000000"
    fi
    lastcap="${caplist##* }"
    for cap in $caplist; do
      ta="$LANE/output/r${row}.third.A.${cap}"
      if [ -s "$ta" ]; then
        tp=$(cut -d, -f1 "$ta" 2>/dev/null); tv=$(cut -d, -f6 "$ta" 2>/dev/null)
        if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
          echo "$(date -u +%T) r$row third.A stale/corrupt (prefix=$tp field6=$tv) at cap=$cap -> re-run" >> "$LOG"
          rm -f "$ta"
        fi
      fi
      [ -s "$ta" ] || \
        (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$LANE/output/r${row}.third.A.${cap}")
      res=$(cut -d, -f6 "$LANE/output/r${row}.third.A.${cap}" 2>/dev/null)
      if [ "$res" = "1" ] || [ "$res" = "2" ]; then
        tb="$LANE/output/r${row}.third.B.${cap}"
        if [ -s "$tb" ]; then
          bp=$(cut -d, -f1 "$tb" 2>/dev/null); bv=$(cut -d, -f6 "$tb" 2>/dev/null)
          if [ "$bp" != "third" ] || { [ "$bv" != "0" ] && [ "$bv" != "1" ] && [ "$bv" != "2" ]; }; then
            echo "$(date -u +%T) r$row third.B stale/corrupt (prefix=$bp field6=$bv) at cap=$cap -> re-run" >> "$LOG"
            rm -f "$tb"
          fi
        fi
        [ -s "$tb" ] || \
          (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=$cap 2>/dev/null > "$LANE/output/r${row}.third.B.${cap}")
        A=$(cut -d, -f1-8,10- "$LANE/output/r${row}.third.A.${cap}")
        B=$(cut -d, -f1-8,10- "$LANE/output/r${row}.third.B.${cap}")
        if [ "$A" = "$B" ]; then
          nodes=$(cut -d, -f7 "$LANE/output/r${row}.third.A.${cap}")
          echo "$(date -u +%T) r$row third pair node-identical cap=$cap result=$res nodes=$nodes" >> "$LOG"
          echo "$res $nodes $cap pair-identical" > "$LANE/output/r${row}.third.done"
        else
          echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=$cap" >> "$LOG"
        fi
        break
      fi
      [ "$cap" = "$lastcap" ] && [ "$res" = "0" ] && { echo "0 $(cut -d, -f7 "$LANE/output/r${row}.third.A.${cap}") $cap indef" > "$LANE/output/r${row}.third.done"; echo "$(date -u +%T) r$row third INDET at cap=$cap" >> "$LOG"; }
    done
  fi
done < "$Q"
echo "$(date -u +%T) LANE20418_DONE (queue complete)" >> "$LOG"
