#!/usr/bin/env bash
# Independent third-party structural cross-check: closeout-queue ranks 3-5
# FULL-CLASS lanes -- class 9001, 11426 or 11779 (59 rows each per the 1445Z
# class-planner). Usage: verify_closeout_ranks35.sh <9001|11426|11779>.
#
# CLOSEOUT-EDITION lineage of verify_closeout_1016_v2.sh (kit
# n11-1016-closeout-edition-1630z-20261209, commit 8b63bc15), adapted to the
# BACKWARD-dup polarity of ranks 3-5: per class all 4 measured keys are
# backward dups whose partner rows (earlier lanes) are ALREADY measured with
# published raws (preanalysis kit n11-next-lanes-preanalysis-1600z-20261209,
# dec6716e + addendum 61d95637, output/ranks3-5-backward-dup-pins.txt,
# sha256 a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99).
# The obligation is on the upcoming lane to reproduce the partner's gate and
# third values NODE-EXACTLY (the convention that closes groups as
# "PASS node-exact (gate)" in closed-groups.csv).
#
# PUBLISHED SCRIPT-FIRST BEFORE ANY OF THE THREE LANES LAUNCHES
# (40de04d3 / 8b63bc15 precedent): the 12-row expectation table is hardcoded
# in the S-block below, so this script's own git blob is the
# preregistration. The kit pin file is additionally sha-checked (P5,
# best-effort) when the repo checkout has it.
#
# Structural differences vs the 1016 v2 edition:
#   - the lane directory is DISCOVERED by glob (the lane ordinal is not yet
#     assigned at authoring time); absence or ambiguity is a FAIL.
#   - the row segment is DERIVED from the pinned worklist (field $6 ==
#     class) instead of a hardcoded range; P8 expects 59 rows.
#   - S-block polarity is inverted: pinned rows carry the PARTNER's raw
#     values as expectations (gate done + third done must match byte-exact,
#     verdict AND node count); pending/inflight pinned rows print STATE.
#   - S4 re-derives the same-key partner map of the whole segment from the
#     pinned worklist and expects the MERGED table: the kit's 4 backward
#     pins PLUS the 3 cross-rank-3-5 pairs of the companion addendum
#     (r7679=r7904, r7721=r7788, r7822=r7931; both sides unmeasured at
#     pin time; discovered by running this verifier's draft against the
#     REAL pinned worklist BEFORE any of the three lanes launched --
#     the kit's "every dup row identified" claim was incomplete for
#     ranks 3-5, 1016 addendum precedent). Per class: 9001 = 4B+2F,
#     11426 = 5B+1F, 11779 = 6B+0F, intra 0. Any other pair is a real
#     finding -> further addendum.
#   - S7: cross-pair node-exact obligations -- when both sides of a
#     cross-pair involving this class are measured, gate done and third
#     done must match node-exactly; the unmeasured side carries the
#     obligation (STATE until then).
#   - S5 (class 11426 only): r7783's decisive gate budget must be 30000000
#     (the pinned 30M escalation flag; the 15M rung must be 4/4 INDET, T5).
# NO verdict expectations beyond the pinned table: everything else is
# structural. Runnable mid-lane (pending rows print STATE, not FAIL; S6
# degrades to a STATE line when no LANE<cls>_DONE line is found).
set -u
export LC_ALL=C
CLS="${1:-}"
case "$CLS" in
  9001|11426|11779) ;;
  *) echo "usage: $0 <9001|11426|11779>" >&2; exit 2 ;;
esac
ROOT=/home/user/knowledge/kyouen-research
NLANE=$(ls -d "$ROOT"/_n11-*th-class"$CLS"-lane 2>/dev/null | wc -l | awk '{print $0+0}')
if [ "$NLANE" -eq 0 ]; then
  echo "FAIL lane-discovery :: no _n11-*th-class$CLS-lane directory under $ROOT"
  exit 1
fi
if [ "$NLANE" -gt 1 ]; then
  echo "FAIL lane-discovery :: $NLANE class$CLS lane directories; ambiguous"
  exit 1
fi
LANE=$(ls -d "$ROOT"/_n11-*th-class"$CLS"-lane 2>/dev/null | head -1)
OUT=$LANE/output
WL=$LANE/input/probe-worklist.csv
PINKIT=$ROOT/research/experiments/n11-next-lanes-preanalysis-1600z-20261209/output/ranks3-5-backward-dup-pins.txt
PINKIT_SHA=a61123b2b3a8c57ccb0b3e1e04a1a170ec30c4230acc95e12c20225248ae7b99
OK=0; BAD=0
PEND=0; INFL=0; GDONE=0; TDONE=0
pass() { echo "PASS $1"; OK=$((OK+1)); }
fail() { echo "FAIL $1 :: $2"; BAD=$((BAD+1)); }
chk() { if [ "$2" = "$3" ]; then pass "$1"; else fail "$1" "expected [$2] got [$3]"; fi; }
TMP="${TMPDIR:-/tmp}/verify-closeout-r35-$CLS.$$"
rm -rf "$TMP" 2>/dev/null
mkdir -p "$TMP" || { echo "FAIL tmpdir :: cannot create $TMP"; exit 1; }

echo "== lane: $LANE (class $CLS)"
echo "== P-block pins"
chk "P1.host_bin" "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" "$(sha256sum "$LANE/bin/host_bin" | cut -d' ' -f1)"
chk "P2.third_impl" "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" "$(sha256sum "$LANE/third/third_impl.js" | cut -d' ' -f1)"
chk "P3.worklist" "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa" "$(sha256sum "$WL" | cut -d' ' -f1)"
chk "P4.k18-input" "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629" "$(sha256sum "$LANE/input/k18.input.csv" | cut -d' ' -f1)"
# P5: the preanalysis kit pin file (best-effort, like the 1016 v2 P11: the
# repo checkout on the execution host may lag main; the 12-row table is
# hardcoded in the S-block below, so verification does not depend on it)
if [ -f "$PINKIT" ]; then
  chk "P5.preanalysis-kit-pin" "$PINKIT_SHA" "$(sha256sum "$PINKIT" | cut -d' ' -f1)"
else
  echo "STATE P5.preanalysis-kit absent from the repo checkout (git pull main; the S-block table below carries the expectations itself)"
fi
if [ -f "$OUT/k18cal.gate.ok" ]; then
  chk "P6.k18cal-gate-ok" "ok" "$(cat "$OUT/k18cal.gate.ok" 2>/dev/null)"
else
  echo "STATE P6.k18cal-gate-ok absent (lane not yet calibrated/launched)"
fi
kal=$(cat "$OUT/k18cal.third.txt" 2>/dev/null || true)
if [ -n "$kal" ]; then
  # exact value inherited from the 5746 lane's published calibration pin
  # (d4097ba8 P7): the whole fleet shares byte-identical engine+input pins
  # (P1/P2/P4), so the deterministic calibration must agree.
  chk "P7.k18cal-third-exact" "third,k18cal,5,88,88,2,3206199,1825665" "$(cut -d, -f1-8 "$OUT/k18cal.third.txt")"
  K5746=$ROOT/_n11-216th-class5746-lane/output/k18cal.third.txt
  if [ -s "$K5746" ]; then
    # wall-excluded comparison (1016 v2 FINDING 2 convention: field 9 is the
    # nondeterministic wall); compare fields 1-8,10-, like T7.
    if diff -q <(cut -d, -f1-8,10- "$OUT/k18cal.third.txt") <(cut -d, -f1-8,10- "$K5746") >/dev/null 2>&1; then
      pass "P7.k18cal-third-fleet-identical-5746-wall-excluded"
    else
      fail "P7.k18cal-third-fleet-identical-5746-wall-excluded" "deterministic fields (1-8,10-) differ from the 5746 lane calibration"
    fi
  else
    echo "STATE P7.k18cal-third 5746-lane calibration file absent; cross-lane identity check skipped"
  fi
else
  echo "STATE P7.k18cal-third absent (no calibration file on this lane; exact pin deferred to a mount session)"
fi
chk "P8.segment-59-rows-class$CLS" "59" "$(awk -F, -v c="$CLS" 'NR>1&&$6==c' "$WL" | wc -l | awk '{print $0+0}')"
chk "P9.worklist-total-rows" "63758" "$(awk 'NR>1' "$WL" | wc -l | awk '{print $0+0}')"
chk "P10.worklist-unique-keys" "59962" "$(awk -F, 'NR>1{print $3":"$4}' "$WL" | sort -u | wc -l | awk '{print $0+0}')"
# P11: per-lane predictions pin (preanalysis checklist step 3: the mount
# session must publish it BEFORE launch, quoting the kit). Best-effort
# cross-check: if present, every pinned row of this class must appear with
# its pinned gate/third values; absence is a STATE, not a FAIL.
PRED=$(ls "$OUT"/dup-partner-predictions-* 2>/dev/null | head -1)
if [ -n "$PRED" ] && [ -s "$PRED" ] && [ -f "$PINKIT" ]; then
  while IFS='|' read -r row key part plane gexp texp; do
    if grep -qE "r${row}([^0-9]|$)" "$PRED" && grep -qF "$gexp" "$PRED" && grep -qF "$texp" "$PRED"; then
      pass "P11.prediction-file-r$row"
    else
      fail "P11.prediction-file-r$row" "row r$row or its pinned gate/third values not found in $PRED"
    fi
  done < <(awk -F, -v c="$CLS" '$1==c{print $2"|"$3"|"$4"|"$5"|"$6"|"$7}' "$PINKIT")
else
  echo "STATE P11.per-lane-predictions-pin absent (preanalysis checklist step 3: publish it BEFORE launch, quoting dec6716e)"
fi

echo "== T-block generic per-row (class $CLS segment, derived from the pinned worklist)"
awk -F, -v c="$CLS" 'NR>1&&$6==c{print $1}' "$WL" | sort -n > "$TMP/rows.txt"
while read -r row; do
  echo "-- row r$row"
  gd=$(cat "$OUT/r$row.done" 2>/dev/null || true)
  if [ -z "$gd" ]; then echo "STATE r$row PENDING (driver has not reached)"; PEND=$((PEND+1)); continue; fi
  GDONE=$((GDONE+1))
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
  if [ -z "$td" ]; then echo "STATE r$row INFLIGHT (gate done, third in flight)"; INFL=$((INFL+1)); continue; fi
  TDONE=$((TDONE+1))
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
done < "$TMP/rows.txt"

echo "== S-block pinned backward-dup expectations (hardcoded table = script-first preregistration)"
# Transcribed from the sha-pinned kit file (a61123b2...; P5). Columns:
#   class row ledger_group_key partner_row partner_class gate_expect third_expect
# partner_class is derived from the kit's partner_lane name and is
# cross-checked against the pinned worklist in S1. gate_expect/third_expect
# are the PARTNER's published raw values; the lane's fresh measurement of
# <row> must match verdict AND node count exactly (node-exact convention).
cat > "$TMP/pins.txt" <<'EOF'
9001 7666 1153484729438175232:544 1748 6040 1 5235335 15000000 1 6066105 15000000 pair-identical
9001 7667 1152921779484753920:672 1709 5535 1 9724252 15000000 1 11514405 15000000 pair-identical
9001 7673 1152921779484753952:544 1896 14338 2 3262828 15000000 2 3772538 15000000 pair-identical
9001 7693 6052838036624900096:131072 6407 8583 2 4816207 15000000 2 5598757 15000000 pair-identical
11426 7783 1155876991862374400:0 1682 5535 2 15410484 30000000 2 17725822 30000000 pair-identical
11426 7785 1155314041908953088:128 1779 6040 2 5507293 15000000 2 6252973 15000000 pair-identical
11426 7786 1155314316786860032:0 6389 8583 2 4003276 15000000 2 4657487 15000000 pair-identical
11426 7819 1224979236083728384:131074 1901 14338 1 4103300 15000000 1 4729846 15000000 pair-identical
11779 7901 1153484454560333824:544 1738 6040 2 6015947 15000000 2 7117839 15000000 pair-identical
11779 7903 1152921504606912512:672 1697 5535 2 3089328 15000000 2 3550888 15000000 pair-identical
11779 7906 1441152018197512192:131073 6416 8583 2 4004771 15000000 2 4650316 15000000 pair-identical
11779 7911 1152921504606912544:544 1899 14338 2 2922363 15000000 2 3323757 15000000 pair-identical
EOF
# S1: re-derive each pinned row's key and class from the pinned worklist
# (never trust the table: checklist step 1 of the preanalysis kit), and the
# partner's class against the partner_lane name.
while read -r pcls row key part partcls g1 g2 g3 t1 t2 t3 tsuf; do
  [ "$pcls" = "$CLS" ] || continue
  chk "S1.r$row.key-vs-worklist" "$key" "$(awk -F, -v r="$row" 'NR>1&&$1==r{print $3":"$4}' "$WL")"
  chk "S1.r$row.class-vs-worklist" "$CLS" "$(awk -F, -v r="$row" 'NR>1&&$1==r{print $6}' "$WL")"
  chk "S1.r$row.partner-class-vs-worklist" "$partcls" "$(awk -F, -v r="$part" 'NR>1&&$1==r{print $6}' "$WL")"
  gd=$(cat "$OUT/r$row.done" 2>/dev/null || true)
  if [ -z "$gd" ]; then
    echo "STATE r$row PENDING (backward-dup obligation vs partner r$part not yet measured)"
  else
    chk "S2.r$row.gate-done-node-exact" "$g1 $g2 $g3" "$gd"
    td=$(cat "$OUT/r$row.third.done" 2>/dev/null || true)
    if [ -z "$td" ]; then
      echo "STATE r$row third INFLIGHT (pin: $t1 $t2 $t3 $tsuf)"
    else
      chk "S3.r$row.third-done-node-exact" "$t1 $t2 $t3 $tsuf" "$td"
      echo "STATE r$row backward-dup obligation vs partner r$part (class $partcls) verified node-exact"
    fi
  fi
done < "$TMP/pins.txt"
# S4: same-key partner map re-derivation from the pinned worklist, whole
# segment. Pinned expectation: the derived map must equal the MERGED table
# (kit 4 backward pins + the cross-rank-3-5 pairs of the addendum,
# discovered by running the draft of this verifier against the REAL pinned
# worklist before any lane launched): 9001 has 4 backward + 2 forward,
# 11426 has 5 backward + 1 forward, 11779 has 6 backward + 0 forward;
# 0 intra for all three. Any other pair is a real finding -> addendum,
# 1016 precedent.
awk -F, -v c="$CLS" 'NR>1{
  k=$3":"$4; key[$1]=k; cls[$1]=$6; mem[k]=mem[k]" "$1;
  if($6==c) seg[$1]=1
} END{
  for(r in seg){
    m=split(mem[key[r]],a," ");
    for(i=1;i<=m;i++){ p=a[i]; if(p!=r){ d=(p in seg)?"I":((p<r)?"B":"F"); print r, p, cls[p], d } }
  }
}' "$WL" | sort -n > "$TMP/derived-map.txt"
case "$CLS" in
  9001)  EXPB=4; EXPF=2; cat > "$TMP/expected-map.txt" <<'MEOF'
7666 1748
7667 1709
7673 1896
7693 6407
7679 7904
7721 7788
MEOF
  ;;
  11426) EXPB=5; EXPF=1; cat > "$TMP/expected-map.txt" <<'MEOF'
7783 1682
7785 1779
7786 6389
7819 1901
7788 7721
7822 7931
MEOF
  ;;
  11779) EXPB=6; EXPF=0; cat > "$TMP/expected-map.txt" <<'MEOF'
7901 1738
7903 1697
7906 6416
7911 1899
7904 7679
7931 7822
MEOF
  ;;
esac
chk "S4.backward-pairs" "$EXPB" "$(awk '$4=="B"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S4.forward-pairs" "$EXPF" "$(awk '$4=="F"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
chk "S4.intra-pairs" "0" "$(awk '$4=="I"' "$TMP/derived-map.txt" | wc -l | awk '{print $0+0}')"
awk '{print $1, $2}' "$TMP/derived-map.txt" | sort -n > "$TMP/derived-M.txt"
sort -n "$TMP/expected-map.txt" -o "$TMP/expected-map.txt"
if diff -q "$TMP/derived-M.txt" "$TMP/expected-map.txt" >/dev/null 2>&1; then
  pass "S4.map-exact-vs-pin"
else
  fail "S4.map-exact-vs-pin" "derived same-key map differs from the merged pinned table (kit 4 + addendum cross-pairs)"
  diff "$TMP/expected-map.txt" "$TMP/derived-M.txt" | head -20
fi
# S7: cross-rank-3-5 pair obligations (addendum: both sides unmeasured at
# pin time, discovered pre-launch from the REAL pinned worklist). Keys are
# re-derived from the worklist (never trust the table); when both sides of
# a pair involving THIS class are measured, verdict AND node count must
# match node-exactly (gate done and third done); the unmeasured side
# carries the obligation.
cat > "$TMP/xpairs.txt" <<'EOF'
7679 7904 1152921779484819456:544 9001 11779
7721 7788 5836665254511116288:131072 9001 11426
7822 7931 1224979236083728384:131073 11426 11779
EOF
while read -r ra rb key ca cb; do
  [ "$ca" = "$CLS" ] || [ "$cb" = "$CLS" ] || continue
  chk "S7.r$ra.key-vs-worklist" "$key" "$(awk -F, -v r="$ra" 'NR>1&&$1==r{print $3":"$4}' "$WL")"
  chk "S7.r$rb.key-vs-worklist" "$key" "$(awk -F, -v r="$rb" 'NR>1&&$1==r{print $3":"$4}' "$WL")"
  chk "S7.r$ra.class-vs-worklist" "$ca" "$(awk -F, -v r="$ra" 'NR>1&&$1==r{print $6}' "$WL")"
  chk "S7.r$rb.class-vs-worklist" "$cb" "$(awk -F, -v r="$rb" 'NR>1&&$1==r{print $6}' "$WL")"
  if [ "$ca" = "$CLS" ]; then this=$ra; other=$rb; ocls=$cb; else this=$rb; other=$ra; ocls=$ca; fi
  gdt=$(cat "$OUT/r$this.done" 2>/dev/null || true)
  if [ -z "$gdt" ]; then
    echo "STATE S7.r$this PENDING (cross-pair obligation vs r$other, class $ocls)"
    continue
  fi
  OLANE=$(ls -d "$ROOT"/_n11-*th-class"$ocls"-lane 2>/dev/null | head -1)
  gdo=$(cat "$OLANE/output/r$other.done" 2>/dev/null || true)
  if [ -z "$gdo" ]; then
    echo "STATE S7.r$this measured; partner r$other (class $ocls) not yet measured -- node-exact obligation registered"
  else
    chk "S7.r$this-vs-r$other.gate-node-exact" "$gdt" "$gdo"
    tdt=$(cat "$OUT/r$this.third.done" 2>/dev/null || true)
    tdo=$(cat "$OLANE/output/r$other.third.done" 2>/dev/null || true)
    if [ -n "$tdt" ] && [ -n "$tdo" ]; then
      chk "S7.r$this-vs-r$other.third-node-exact" "$tdt" "$tdo"
    else
      echo "STATE S7.r$this third cross-check deferred (one side's third not done)"
    fi
  fi
done < "$TMP/xpairs.txt"
# S5 (class 11426 only): the pinned 30M escalation flag for r7783
if [ "$CLS" = "11426" ]; then
  gd=$(cat "$OUT/r7783.done" 2>/dev/null || true)
  if [ -n "$gd" ]; then
    chk "S5.r7783-escalation-decisive-at-30M" "30000000" "$(echo "$gd" | awk '{print $3}')"
    echo "NOTE S5.r7783 15M rung must appear as 4/4 INDET (T5 checks every rung below the decisive budget)"
  else
    echo "STATE S5.r7783 PENDING (30M escalation flag from dec6716e)"
  fi
fi
# S6: closeout completeness -- operative once the lane log shows
# LANE<cls>_DONE (best-effort log discovery; degrades to STATE mid-lane)
LOG=""
for cand in "$OUT/lane$CLS.log" "$LANE/lane$CLS.log"; do
  if [ -s "$cand" ]; then LOG="$cand"; break; fi
done
if [ -n "$LOG" ] && grep -q "LANE${CLS}_DONE" "$LOG"; then
  chk "S6.closeout-pending-zero" "0" "$PEND"
  chk "S6.closeout-inflight-zero" "0" "$INFL"
  chk "S6.closeout-gate-done-59" "59" "$GDONE"
  chk "S6.closeout-third-done-59" "59" "$TDONE"
  echo "STATE S6 LANE${CLS}_DONE found in $LOG; completeness enforced"
else
  echo "STATE S6.closeout-completeness LANE${CLS}_DONE line not found (mid-lane run or lane log absent); PENDING=$PEND INFLIGHT=$INFL gate-done=$GDONE third-done=$TDONE recorded"
fi
rm -rf "$TMP"

echo "SUMMARY CLOSEOUT${CLS}V1_OK=$OK BAD=$BAD"
[ "$BAD" -eq 0 ] || exit 1
exit 0
