# pin-horizon batch 41 INDEF-ESC driver (0315z session continuation,
# 2026-12-16). Claim:
# research/log/2026-12-16-n11-pinhorizon41-indefesc-claim-0350z.md
# (commit 715c1da2, 03:51:47Z, claim-before-measure). Scope: the
# r2026 INDEF-third standing-exclusion group (partner r2026, class
# 22637, 210th lane; far r30015, class 22309, UNSTAGED).
# Phase 1: partner third-cap escalation ladder (40M then 60M) with
# the pinned third_impl.js -- first third-cap escalation in the
# pin-horizon program (protocol extension, disclosed in the claim).
# Phase 2: far-row r30015 full dup pin: gate 15M battery (expected
# 4/4 INDET node-exact vs partner 15M battery) + gate 30M battery
# (expected 4/4 result=1 @29,074,428 vs partner decisive battery) +
# third A/B pair at the Phase-1 resolution cap (expected
# node-identical to the partner escalated third, fields 3-8,10-).
# SRC lane for fleet pins (host_bin 36542394eb3f7ab0...,
# third_impl.js 08ea958ff59c3234... re-verified this session).
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD
# ERROR (exit 1), never an INDET or escalation trigger.
# RESUME-SAFE: completed gate passes and third sides skipped.
# Verdicts are NOT consumed here; all rows remain adoption-pending
# scratch. Standard 11x11 empty board remains UNKNOWN.
set -u
SRC=/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon41-indefesc-0350z-20261216-bank
WORK=/home/user/kwork/npinhz41
mkdir -p "$BANK" "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$SRC/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || cp "$SRC/third/third_impl.js" "$TJS"
BINS=$(sha256sum "$BIN" | cut -d' ' -f1)
TJSS=$(sha256sum "$TJS" | cut -d' ' -f1)
[ "$BINS" = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" ] || { echo "$(date -u +%T) BIN_PIN_FAIL $BINS" >> "$BANK/measure.log"; exit 1; }
[ "$TJSS" = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" ] || { echo "$(date -u +%T) TJS_PIN_FAIL $TJSS" >> "$BANK/measure.log"; exit 1; }

if ! grep -q "PINHZ41_START" "$BANK/measure.log" 2>/dev/null; then
  echo "$(date -u +%F' '%T) PINHZ41_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16} (0315z cont., batch 41 indef-esc, claim 715c1da2)" >> "$BANK/measure.log"
fi

LO=1152921504875548672
HI=16
LEGAL=90
PGATE15="90,0,15000000,0,15000000"
PGATE30="90,0,30000000,1,29074428"

# ---------- Phase 1: partner (r2026) third-cap escalation ----------
RES_CAP=0
for CAP in 40000000 60000000; do
  A=$BANK/r2026.third.A.$CAP
  if [ ! -s "$A" ] || [ "$(cut -d, -f1 "$A" 2>/dev/null)" != "third" ]; then
    echo "$(date -u +%T) ESC_START r2026 third.A cap=$CAP" >> "$BANK/measure.log"
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=2026 --cap=$CAP 2>/dev/null > "$A" )
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$A" ]; then
      echo "$(date -u +%T) r2026 third.A.$CAP HARD_ERROR rc=$rc" >> "$BANK/measure.log"; exit 1
    fi
  fi
  tp=$(cut -d, -f1 "$A"); tv=$(cut -d, -f6 "$A"); tn=$(cut -d, -f7 "$A")
  if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
    echo "$(date -u +%T) r2026 third.A.$CAP CORRUPT (prefix=$tp field6=$tv) -- hard error" >> "$BANK/measure.log"; exit 1
  fi
  if [ "$tv" = "0" ]; then
    echo "$(date -u +%T) r2026 third.A cap=$CAP INDEF nodes=$tn (runlimit; ladder continues)" >> "$BANK/measure.log"
    continue
  fi
  B=$BANK/r2026.third.B.$CAP
  if [ ! -s "$B" ] || [ "$(cut -d, -f1 "$B" 2>/dev/null)" != "third" ]; then
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=2026 --cap=$CAP 2>/dev/null > "$B" )
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$B" ]; then
      echo "$(date -u +%T) r2026 third.B.$CAP HARD_ERROR rc=$rc" >> "$BANK/measure.log"; exit 1
    fi
  fi
  PA=$(cut -d, -f1-8,10- "$A"); PB=$(cut -d, -f1-8,10- "$B")
  if [ "$PA" != "$PB" ]; then
    echo "$(date -u +%T) r2026 third PAIR_MISMATCH cap=$CAP -- FINDING" >> "$BANK/measure.log"
    echo "$PA|$PB" > "$BANK/r2026.third.PAIR_MISMATCH.$CAP"; exit 1
  fi
  RES_CAP=$CAP
  echo "$(date -u +%T) r2026 third pair node-identical cap=$CAP result=$tv nodes=$tn -- PARTNER_THIRD_RESOLVED" >> "$BANK/measure.log"
  echo "$tv $tn $CAP pair-identical" > "$BANK/r2026.third.esc.done"
  if [ "$tv" = "1" ]; then
    echo "$(date -u +%T) r2026 CROSS_IMPL_AGREE third result=1 == gate result=1 (verdict-level, node counts differ by design)" >> "$BANK/measure.log"
  else
    echo "$(date -u +%T) r2026 PINHZ41_CROSS_IMPL_VERDICT_MISMATCH third result=$tv vs gate result=1 -- FINDING" >> "$BANK/measure.log"
  fi
  break
done
if [ "$RES_CAP" = "0" ]; then
  echo "$(date -u +%T) PARTNER_THIRD_INDEF_AT_60M -- far-row third skipped; gate-only fallback question remains open" >> "$BANK/measure.log"
fi

# ---------- Phase 2: far row r30015 ----------
printf 'target,0,5,%s,%s,%s,0,0,0,0,0\n' "$LO" "$HI" "$LEGAL" > "$WORK/r30015.input.csv"
W=$(wc -l < "$WORK/r30015.input.csv")
[ "$W" = "1" ] || { echo "$(date -u +%T) r30015 INPUT_WRITE_FAIL lines=$W" >> "$BANK/measure.log"; exit 1; }

for BAT in 15000000 30000000; do
  for i in 1 2 3 4; do
    OUT=$BANK/r30015.$BAT.pp$i.out
    if [ -s "$OUT" ] && grep -q "# replay_done" "$OUT"; then continue; fi
    echo "$(date -u +%T) GATE_START r30015 cap=$BAT pass=$i" >> "$BANK/measure.log"
    nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$WORK/r30015.input.csv" --exact-replay-budget=$BAT \
      > "$OUT" 2> "${OUT%.out}.err"
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$OUT" ] || ! grep -q "# replay_done" "$OUT"; then
      echo "$(date -u +%T) r30015 pp$i.$BAT HARD_ERROR rc=$rc" >> "$BANK/measure.log"; exit 1
    fi
  done
  f1=$(grep "^replay," "$BANK/r30015.$BAT.pp1.out" | cut -d, -f4-8)
  f2=$(grep "^replay," "$BANK/r30015.$BAT.pp2.out" | cut -d, -f4-8)
  f3=$(grep "^replay," "$BANK/r30015.$BAT.pp3.out" | cut -d, -f4-8)
  f4=$(grep "^replay," "$BANK/r30015.$BAT.pp4.out" | cut -d, -f4-8)
  if [ -z "$f1" ] || [ -z "$f4" ]; then
    echo "$(date -u +%T) r30015 GATE_PARSE_FAIL cap=$BAT" >> "$BANK/measure.log"; exit 1
  fi
  if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
    echo "$(date -u +%T) r30015 cap=$BAT 4/4 node-exact result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$f1" > "$BANK/r30015.gate.$BAT.fields4-8"
    EXP=$PGATE15; [ "$BAT" = "30000000" ] && EXP=$PGATE30
    if [ "$f1" = "$EXP" ]; then
      echo "$(date -u +%T) r30015 GATE_PARTNER_MATCH cap=$BAT [$f1]" >> "$BANK/measure.log"
    else
      echo "$(date -u +%T) r30015 PINHZ41_CONFLICT gate cap=$BAT: got [$f1] expected partner [$EXP] -- FINDING" >> "$BANK/measure.log"
      echo "$f1|$EXP" > "$BANK/r30015.gate.$BAT.PARTNER_CONFLICT"
    fi
  else
    echo "$(date -u +%T) r30015 cap=$BAT NOT_NODE_EXACT: [$f1][$f2][$f3][$f4] -- FINDING" >> "$BANK/measure.log"
    echo "$f1|$f2|$f3|$f4" > "$BANK/r30015.gate.$BAT.NOT_NODE_EXACT"; exit 1
  fi
done
echo "1 29074428 30000000" > "$BANK/r30015.done"

if [ "$RES_CAP" != "0" ]; then
  A=$BANK/r30015.third.A.$RES_CAP
  if [ ! -s "$A" ] || [ "$(cut -d, -f1 "$A" 2>/dev/null)" != "third" ]; then
    echo "$(date -u +%T) THIRD_START r30015 cap=$RES_CAP side=A" >> "$BANK/measure.log"
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=30015 --cap=$RES_CAP 2>/dev/null > "$A" )
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$A" ]; then
      echo "$(date -u +%T) r30015 third.A HARD_ERROR rc=$rc" >> "$BANK/measure.log"; exit 1
    fi
  fi
  B=$BANK/r30015.third.B.$RES_CAP
  if [ ! -s "$B" ] || [ "$(cut -d, -f1 "$B" 2>/dev/null)" != "third" ]; then
    echo "$(date -u +%T) THIRD_START r30015 cap=$RES_CAP side=B" >> "$BANK/measure.log"
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL --row=30015 --cap=$RES_CAP 2>/dev/null > "$B" )
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$B" ]; then
      echo "$(date -u +%T) r30015 third.B HARD_ERROR rc=$rc" >> "$BANK/measure.log"; exit 1
    fi
  fi
  FA=$(cut -d, -f1-8,10- "$A"); FB=$(cut -d, -f1-8,10- "$B")
  if [ "$FA" != "$FB" ]; then
    echo "$(date -u +%T) r30015 third PAIR_MISMATCH cap=$RES_CAP -- FINDING" >> "$BANK/measure.log"
    echo "$FA|$FB" > "$BANK/r30015.third.PAIR_MISMATCH"; exit 1
  fi
  fres=$(cut -d, -f6 "$A"); fnodes=$(cut -d, -f7 "$A")
  echo "$(date -u +%T) r30015 third pair node-identical cap=$RES_CAP result=$fres nodes=$fnodes" >> "$BANK/measure.log"
  echo "$fres $fnodes $RES_CAP pair-identical" > "$BANK/r30015.third.done"
  PEXP=$(cut -d, -f3-8,10- "$BANK/r2026.third.A.$RES_CAP")
  FGET=$(cut -d, -f3-8,10- "$A")
  if [ "$FGET" = "$PEXP" ]; then
    echo "$(date -u +%T) r30015 THIRD_PARTNER_MATCH (fields3-8,10- node-exact vs partner escalated third)" >> "$BANK/measure.log"
  else
    echo "$(date -u +%T) r30015 PINHZ41_CONFLICT third: got [$FGET] expected partner [$PEXP] -- FINDING" >> "$BANK/measure.log"
    echo "$FGET|$PEXP" > "$BANK/r30015.third.PARTNER_CONFLICT"
  fi
fi

echo "$(date -u +%T) PINHZ41_DONE (r2026 esc_cap=$RES_CAP; r30015 gate 15M+30M pinned$( [ "$RES_CAP" != "0" ] && echo +third@$RES_CAP ))" >> "$BANK/measure.log"
