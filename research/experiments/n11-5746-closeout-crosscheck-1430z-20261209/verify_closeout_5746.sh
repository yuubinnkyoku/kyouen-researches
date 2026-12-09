#!/usr/bin/env bash
# Independent third-party structural cross-check: 5746 lane FULL CLASS
# rows r5390..r5447 (58 rows, closeout edition). Generic per-row checks from
# primary raws; NO verdict expectations hardcoded -- dup/anchor expectations
# are read from the PINNED predictions file (S-block), itself sha256-pinned
# here (P5). PUBLISHED BEFORE r5415..r5447 completion (script-first policy,
# 9df5d2ad / ce00c8fe 14165 precedent). Re-run after lane completion for the
# full closeout; runnable mid-lane (pending rows print STATE, not FAIL).
set -u
ROOT=/home/user/knowledge/kyouen-research
LANE=$ROOT/_n11-216th-class5746-lane
OUT=$LANE/output
PRED=$OUT/dup-partner-predictions-5746.txt
PRED_SHA=d85079c8a2950daeeec7aca4bba5cfbe8c132e43d7bc7b8c5aebc6f6d2ceb418
OK=0; BAD=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }

echo "== P-block pins"
chk "P1.host_bin" "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" "$(sha256sum "$LANE/bin/host_bin" | cut -d' ' -f1)"
chk "P2.third_impl" "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" "$(sha256sum "$LANE/third/third_impl.js" | cut -d' ' -f1)"
chk "P3.worklist" "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" "$(sha256sum "$LANE/input/probe-worklist.csv" | cut -d' ' -f1)"
chk "P4.k18-input" "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629" "$(sha256sum "$LANE/input/k18.input.csv" | cut -d' ' -f1)"
chk "P5.predictions-pin" "$PRED_SHA" "$(sha256sum "$PRED" | cut -d' ' -f1)"
chk "P6.k18cal-gate-ok" "ok" "$(cat "$OUT/k18cal.gate.ok" 2>/dev/null)"
chk "P7.k18cal-third-prefix" "third,k18cal,5,88,88,2,3206199,1825665" "$(cut -d, -f1-8 "$OUT/k18cal.third.txt" 2>/dev/null)"
chk "P8.segment-58-rows-class5746" "58" "$(awk -F, '$1>=5390&&$1<=5447&&$6==5746' "$LANE/input/probe-worklist.csv" | wc -l | awk '{print $0+0}')"

echo "== T-block generic per-row (r5390..r5447)"
for row in $(seq 5390 5447); do
  echo "-- row r$row"
  gd=$(cat "$OUT/r$row.done" 2>/dev/null || true)
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (driver has not reached)"; continue; fi
  res=$(echo "$gd" | awk '{print $1}'); bud=$(echo "$gd" | awk '{print $3}')
  gdn=$(echo "$gd" | awk '{print $1" "$2" "$3}')
  gnf=$(echo "$gd" | awk '{print NF}'); gsuf=$(echo "$gd" | awk '{print $4}')
  if [ "$gnf" = "3" ]; then
    chk "T1.$row.done-format" "3" "$gnf"
  else
    chk "T1.$row.done-format-indef" "0 indef" "$res $gsuf"
  fi
  reps=$(grep -h "^replay," "$OUT"/r$row.*.pp*.out 2>/dev/null)
  maxb=$(echo "$reps" | awk -F, '{print $6}' | sort -n | tail -1)
  cmax=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | wc -l | awk '{print $0+0}')
  nmax=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | awk -F, '{print $4","$5","$6","$7","$8}' | sort -u | wc -l | awk '{print $0+0}')
  chk "T2.$row.gate-4pass-at-max-budget" "4" "$cmax"
  chk "T3.$row.gate-node-exact-at-max" "1" "$nmax"
  doneline=$(echo "$reps" | awk -F, -v b="$maxb" '$6==b' | head -1 | awk -F, '{print $7" "$8" "$6}')
  chk "T4.$row.done-vs-replay" "$gdn" "$doneline"
  for lb in $(echo "$reps" | awk -F, -v b="$maxb" '$6<b{print $6}' | sort -u); do
    lcount=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | wc -l | awk '{print $0+0}')
    luniq=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | awk -F, '{print $7","$8}' | sort -u | wc -l | awk '{print $0+0}')
    lval=$(echo "$reps" | awk -F, -v b="$lb" '$6==b' | head -1 | awk -F, '{print $7" "$8}')
    chk "T5.$row.esc-$lb-4pass" "4" "$lcount"
    chk "T5.$row.esc-$lb-node-exact" "1" "$luniq"
    chk "T5.$row.esc-$lb-indef" "0 $lb" "$lval"
  done
  errsum=$(wc -c "$OUT"/r$row.*.pp*.err 2>/dev/null | awk '{s+=$1} END{print s+0}')
  chk "T6.$row.pp-err-empty" "0" "$errsum"
  td=$(cat "$OUT/r$row.third.done" 2>/dev/null || true)
  if [ -z "$td" ]; then echo "STATE r$row INFLIGHT (gate done, third in flight)"; continue; fi
  maxcap=$(ls "$OUT" | grep "^r$row\.third\.[AB]\." | cut -d. -f4 | sort -n | tail -1)
  a=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.A.$maxcap" 2>/dev/null)
  b=$(awk -F, '/^third,/{print $1","$3","$4","$5","$6","$7","$8","$10","$11","$12","$13","$14","$15}' "$OUT/r$row.third.B.$maxcap" 2>/dev/null)
  tres=$(echo "$a" | awk -F, '{print $5}'); tnod=$(echo "$a" | awk -F, '{print $6}')
  if [ -n "$b" ]; then
    chk "T7.$row.third-AB-identical@$maxcap" "$a" "$b"
  else
    chk "T7.$row.no-B-expected-indef@$maxcap" "0" "$tres"
  fi
  tpre=$(echo "$td" | awk '{print $1" "$2" "$3}')
  tsuf=$(echo "$td" | awk '{print $4}')
  chk "T8.$row.third-done-prefix" "$tres $tnod $maxcap" "$tpre"
  if [ "$tres" = "1" ] || [ "$tres" = "2" ]; then
    chk "T8.$row.third-done-suffix" "pair-identical" "$tsuf"
    chk "T9.$row.two-impl-agreement" "$tres" "$res"
    echo "STATE r$row CLOSED (gate $res == third $tres decisive; 4/4 node-exact + pair-identical)"
  else
    chk "T8.$row.third-indef-nodes" "$((maxcap+1))" "$tnod"
    chk "T9.$row.third-indef-format" "indef" "$tsuf"
    if [ "$res" = "0" ]; then
      echo "STATE r$row GATE-OPEN (full-INDET @$maxb; external 100M battery path)"
    else
      echo "STATE r$row TWO-IMPL-OPEN (gate $res decisive @$maxb, third indef @$maxcap; external battery path)"
    fi
  fi
done

echo "== S-block pinned dup expectations (read from the pinned predictions file)"
# S1: already-measured anchor rows -- pinned primaries must match lane raws byte-exact
while read -r row g1 g2 g3 t1 t2 t3 tsuf; do
  chk "S1.$row.gate-done" "$g1 $g2 $g3" "$(cat "$OUT/r$row.done" 2>/dev/null)"
  chk "S1.$row.third-done" "$t1 $t2 $t3 $tsuf" "$(cat "$OUT/r$row.third.done" 2>/dev/null)"
done < <(awk '$2=="gate"{row=substr($1,2); sub(/:$/,"",row); print row, $3, $4, $5, $8, $9, $10, $11}' "$PRED")
# S2: ledger-verdict dup rows (r5442/r5443/r5445) -- first raw measurements of their keys
while read -r row partner key legal expect; do
  gd=$(cat "$OUT/r$row.done" 2>/dev/null)
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (dup row; expect $expect vs ledger $partner when measured)"; continue; fi
  res=$(echo "$gd" | awk '{print $1}')
  chk "S2.$row.key-vs-facts" "$key" "$(awk -F, -v r="$row" '$1==r{print $2}' "$LANE/input/rows5390-5447-facts.txt")"
  chk "S2.$row.legal-vs-facts" "$legal" "$(awk -F, -v r="$row" '$1==r{print $3}' "$LANE/input/rows5390-5447-facts.txt")"
  vexp=$(echo "$expect" | sed 's/WIN(1)/1/; s/LOSS(2)/2/')
  chk "S2.$row.verdict-vs-ledger-expect" "$vexp" "$res"
  echo "STATE r$row dup-first-measurement verdict=$res (ledger $partner expect $expect)"
done < <(awk '$2=="=="&&$3=="ledger"{print substr($1,2), $4, $6, $8, $10}' "$PRED")
# S3: r5414 third expectation (gate already decisive at pin time)
while read -r row texpect; do
  td=$(cat "$OUT/r$row.third.done" 2>/dev/null)
  if [ -z "$td" ]; then echo "STATE r$row third PENDING (expect $texpect pair-identical)"; continue; fi
  tres=$(echo "$td" | awk '{print $1}')
  if [ "$tres" = "0" ]; then
    echo "STATE r$row TWO-IMPL-OPEN (third indef; external battery path; pin expected $texpect)"
  else
    vexp=$(echo "$texpect" | sed 's/WIN(1)/1/; s/LOSS(2)/2/')
    chk "S3.$row.third-verdict-vs-pin" "$vexp" "$tres"
    chk "S3.$row.third-suffix" "pair-identical" "$(echo "$td" | awk '{print $4}')"
  fi
done < <(awk '$2=="third"&&$3=="expect"{print substr($1,2), $4}' "$PRED")

echo "SUMMARY CLOSEOUT5746_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
