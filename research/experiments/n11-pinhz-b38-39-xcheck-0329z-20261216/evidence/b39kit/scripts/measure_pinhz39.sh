# pin-horizon forward side batch 39 CROSS-CAP driver (0315z session
# continuation, 2026-12-16). Claim:
# research/log/2026-12-16-n11-pinhorizon39-crosscap-claim-0333z.md
# (commit 9b29d39f, claim-before-measure). Fourth cross-cap closure
# batch: both far rows of the next-cheapest remaining cross-cap group
# (r1749 group, partner gate 14,876,707) from the 03:15:18Z open set.
# Driver adapted from the batch-38 cross-cap driver
# (sha256 3e25e98ae733ae329cd29db8a0429e5c7ea1b123bd6fd4751be8c6ea64a47e25,
# kit research/experiments/n11-pinhorizon38-crosscap-0322z-20261216)
# with the batch-39 row table, BANK/WORK constants and PINHZ39 log-tag;
# the cross-cap protocol (gate @15M + third @30M) is unchanged.
# SRC lane chosen for the fleet pins (host_bin 36542394eb3f7ab0...,
# third_impl.js 08ea958ff59c3234... re-verified against the 230th
# lane copies this session; fleet-wide identical pins).
# Protocol (cross-cap extension of the dup-pin standard): gate 4
# independent fresh-cold passes @15M node-exact on replay fields 4-8
# (partner gate cap 15M); third pinned third_impl.js A/B pair @30M
# node-identical on fields 1-8,10- (wallS excluded; partner third cap
# 30M). Expected ledgers pinned verbatim from the partner lane raws
# (re-read on the knowledge mount this session; 4-pass agreement and
# third pair identity re-verified per partner).
# Group disclosures (claim): all three groups are EXACTLY-2-MEMBER
# (partner + one far member each); all far rows UNSTAGED. Keys
# compared as strings only (1731z erratum 83cf1608).
# HARDENED (1215z lesson): empty/short/corrupt output is a HARD
# ERROR (exit 1), never an INDET or escalation trigger.
# RESUME-SAFE: fully-done rows skipped; completed gate passes and
# completed third sides skipped (environment mortality lesson).
# Verdicts are NOT consumed here; all rows remain adoption-pending
# scratch. Standard 11x11 empty board remains UNKNOWN.
# RESUME-SAFE: fully-done rows skipped; completed gate passes and
# completed third sides skipped (environment mortality lesson --
# this driver itself is the reclaim of a mortality).
# Verdicts are NOT consumed here; all rows remain adoption-pending
# scratch. Standard 11x11 empty board remains UNKNOWN.
set -u
SRC=/home/user/knowledge/kyouen-research/_n11-230th-class5596-lane
BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon39-crosscap-0333z-20261216-bank
WORK=/home/user/kwork/npinhz39
DEADLINE=${1:-0}
mkdir -p "$BANK" "$WORK"
BIN=$WORK/host_bin
TJS=$WORK/third_impl.js
[ -x "$BIN" ] || { cp "$SRC/bin/host_bin" "$BIN"; chmod +x "$BIN"; }
[ -s "$TJS" ] || cp "$SRC/third/third_impl.js" "$TJS"
BINS=$(sha256sum "$BIN" | cut -d' ' -f1)
TJSS=$(sha256sum "$TJS" | cut -d' ' -f1)
[ "$BINS" = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" ] || { echo "BIN_PIN_FAIL $BINS" >> "$BANK/measure.log"; exit 1; }
[ "$TJSS" = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" ] || { echo "TJS_PIN_FAIL $TJSS" >> "$BANK/measure.log"; exit 1; }

if ! grep -q "PINHZ39_START" "$BANK/measure.log" 2>/dev/null; then
  echo "$(date -u +%F' '%T) PINHZ39_START pid=$$ bin=${BINS:0:16} third=${TJSS:0:16} deadline=$DEADLINE (0315z cont., batch 39 cross-cap, claim 9b29d39f)" >> "$BANK/measure.log"
fi

measure_row() {
  row=$1; lo=$2; hi=$3; legal=$4; egate=$5; ethird=$6
  if [ -s "$BANK/r${row}.done" ] && [ -s "$BANK/r${row}.third.done" ]; then
    echo "$(date -u +%T) r$row SKIP (done)" >> "$BANK/measure.log"; return 0
  fi
  if [ "$DEADLINE" -gt 0 ] && [ "$(date +%s)" -gt "$DEADLINE" ]; then
    echo "$(date -u +%T) r$row DEADLINE_STOP" >> "$BANK/measure.log"; exit 0
  fi
  printf 'target,0,5,%s,%s,%s,0,0,0,0,0\n' "$lo" "$hi" "$legal" > "$WORK/r${row}.input.csv"
  W=$(wc -l < "$WORK/r${row}.input.csv")
  [ "$W" = "1" ] || { echo "$(date -u +%T) r$row INPUT_WRITE_FAIL lines=$W" >> "$BANK/measure.log"; exit 1; }
  echo "$(date -u +%T) START r$row key=${lo}:${hi} legal=$legal" >> "$BANK/measure.log"
  for i in 1 2 3 4; do
    if [ -s "$BANK/r${row}.15000000.pp$i.out" ] && grep -q "# replay_done" "$BANK/r${row}.15000000.pp$i.out"; then
      continue
    fi
    nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay="$WORK/r${row}.input.csv" --exact-replay-budget=15000000 \
      > "$BANK/r${row}.15000000.pp$i.out" 2> "$BANK/r${row}.15000000.pp$i.err"
    rc=$?
    if [ $rc -ne 0 ] || [ ! -s "$BANK/r${row}.15000000.pp$i.out" ] || ! grep -q "# replay_done" "$BANK/r${row}.15000000.pp$i.out"; then
      echo "$(date -u +%T) r$row pp$i HARD_ERROR rc=$rc (empty/short output is a hard error, not INDET)" >> "$BANK/measure.log"
      exit 1
    fi
  done
  f1=$(grep "^replay," "$BANK/r${row}.15000000.pp1.out" | cut -d, -f4-8)
  f2=$(grep "^replay," "$BANK/r${row}.15000000.pp2.out" | cut -d, -f4-8)
  f3=$(grep "^replay," "$BANK/r${row}.15000000.pp3.out" | cut -d, -f4-8)
  f4=$(grep "^replay," "$BANK/r${row}.15000000.pp4.out" | cut -d, -f4-8)
  if [ -z "$f1" ] || [ -z "$f4" ]; then
    echo "$(date -u +%T) r$row GATE_PARSE_FAIL (empty replay line is a hard error)" >> "$BANK/measure.log"; exit 1
  fi
  if [ "$f1" = "$f2" ] && [ "$f1" = "$f3" ] && [ "$f1" = "$f4" ]; then
    echo "$f1" > "$BANK/r${row}.gate.fields4-8"
    res=$(echo "$f1" | cut -d, -f4); nodes=$(echo "$f1" | cut -d, -f5)
    echo "$(date -u +%T) r$row 15M 4/4 node-exact result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$res $nodes 15000000" > "$BANK/r${row}.done"
    if [ "$f1" = "$egate" ]; then
      echo "$(date -u +%T) r$row GATE_PARTNER_MATCH [$f1]" >> "$BANK/measure.log"
    else
      echo "$(date -u +%T) r$row PINHZ39_CONFLICT gate: got [$f1] expected partner [$egate] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
      echo "$f1|$egate" > "$BANK/r${row}.gate.PARTNER_CONFLICT"
    fi
  else
    echo "$(date -u +%T) r$row 15M NOT_NODE_EXACT: [$f1][$f2][$f3][$f4] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
    echo "$f1|$f2|$f3|$f4" > "$BANK/r${row}.gate.NOT_NODE_EXACT"
    exit 1
  fi
  for side in A B; do
    T0=$BANK/r${row}.third.$side.30000000
    if [ -s "$T0" ] && [ "$(cut -d, -f1 "$T0" 2>/dev/null)" = "third" ]; then
      continue
    fi
    ( cd "$WORK" && nice -n 19 node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$row --cap=30000000 2>/dev/null > "$BANK/r${row}.third.$side.30000000" )
    rc=$?
    T=$BANK/r${row}.third.$side.30000000
    if [ $rc -ne 0 ] || [ ! -s "$T" ]; then
      echo "$(date -u +%T) r$row third.$side HARD_ERROR rc=$rc (empty output is a hard error, not INDET)" >> "$BANK/measure.log"; exit 1
    fi
    tp=$(cut -d, -f1 "$T"); tv=$(cut -d, -f6 "$T")
    if [ "$tp" != "third" ] || { [ "$tv" != "0" ] && [ "$tv" != "1" ] && [ "$tv" != "2" ]; }; then
      echo "$(date -u +%T) r$row third.$side CORRUPT (prefix=$tp field6=$tv) -- hard error" >> "$BANK/measure.log"; exit 1
    fi
  done
  A=$(cut -d, -f1-8,10- "$BANK/r${row}.third.A.30000000")
  B=$(cut -d, -f1-8,10- "$BANK/r${row}.third.B.30000000")
  if [ "$A" = "$B" ]; then
    res=$(cut -d, -f6 "$BANK/r${row}.third.A.30000000"); nodes=$(cut -d, -f7 "$BANK/r${row}.third.A.30000000")
    echo "$(date -u +%T) r$row third pair node-identical cap=30000000 result=$res nodes=$nodes" >> "$BANK/measure.log"
    echo "$res $nodes 30000000 pair-identical" > "$BANK/r${row}.third.done"
    PA=$(cut -d, -f3-8,10- "$BANK/r${row}.third.A.30000000")
    if [ "$PA" = "$ethird" ]; then
      echo "$(date -u +%T) r$row THIRD_PARTNER_MATCH (fields3-8,10- node-exact vs partner)" >> "$BANK/measure.log"
    else
      echo "$(date -u +%T) r$row PINHZ39_CONFLICT third: got [$PA] expected partner [$ethird] -- FINDING (dup-pin conflict candidate)" >> "$BANK/measure.log"
      echo "$PA|$ethird" > "$BANK/r${row}.third.PARTNER_CONFLICT"
    fi
  else
    echo "$(date -u +%T) r$row third PAIR_MISMATCH cap=30000000 -- FINDING" >> "$BANK/measure.log"
    exit 1
  fi
}

measure_row 39243 1155314041908887552 132 91 \
  "91,0,15000000,1,14876707" \
  "5,91,91,1,17710573,9195582,1155314041908887552,132,clean,quads=95670,ttOverwrites=13516269,memoPower=22"
measure_row 56312 1155314041908887552 132 91 \
  "91,0,15000000,1,14876707" \
  "5,91,91,1,17710573,9195582,1155314041908887552,132,clean,quads=95670,ttOverwrites=13516269,memoPower=22"
echo "$(date -u +%T) PINHZ39_DONE (2 rows)" >> "$BANK/measure.log"
