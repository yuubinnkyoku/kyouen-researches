#!/bin/bash
# xcheck_one_944703.sh STAGE [TAG] -- third-party remeasure xcheck of the
# published n11-33003 battery deep key 944703 (this 0515z lane part 4),
# DECIDING-TIERS-ONLY per the 0430z 408915 precedent: gate y1-y4 @30M
# (the b1-b4 deciding tier) + third X60/Y60 @60M (the A60/B60 deciding
# tier). The INDET upstream rows (gate pp @15M cap-hit, third @30M
# cap-hit) are NOT re-measured, disclosed. Stages:
#   legal    legal probe (third cap=1)
#   gate30 TAG  one gate pass @30M (tags y1..y4)
#   third60 TAG one third pass @60M (tags X60|Y60)
#   k18 TAG     k18cal bracket (gate pp1/pp2 + third @15M)
# Pinned engines, sha_pin gated. NOT an adjudication: verdicts NOT
# consumed; WIN/LOSS adjudication is the chain owner's exclusive right.
# 11x11 empty board UNKNOWN.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
K18_LO=1152921504606848033
K18_HI=268435456
stage="${1:?stage required}"
KID=944703
LO=1152925902653620224
HI=68786585600
LEGAL_EXP=108
CAP30=30000000
CAP60=60000000
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

case "$stage" in
  legal) kid="$KID"; lo="$LO"; hi="$HI"; legal="$LEGAL_EXP" ;;
  gate30|third60) tag="${2:?TAG required}"; kid="$KID"; lo="$LO"; hi="$HI"; legal="$LEGAL_EXP" ;;
  k18) tag="${2:?TAG required}" ;;
  *) echo "unknown stage $stage"; exit 1 ;;
esac

case "$stage" in
  legal)
    echo "XCHECK_START $kid legal $(ts)"
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --row=$kid --cap=1 --memo-power=22 > "$RAW/legal-$kid.txt"
    derived=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$RAW/legal-$kid.txt")
    echo "LEGAL $kid derived=$derived expected=$legal $(ts)"
    [ "$derived" != "$legal" ] && { echo "LEGAL_MISMATCH $kid" | tee -a "$RAW/xcheck-mismatch.log"; exit 1; }
    ;;
  gate30)
    printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP30 --only=5 --memo=22 \
      | sed "s/^/$kid,$CAP30,$tag,/" >> "$RAW/xcheck-gate.txt"
    echo "GATE $kid $tag done $(ts)"
    ;;
  third60)
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP60 --memo-power=22 \
      | sed "s/^/$kid,$CAP60,$tag,/" >> "$RAW/xcheck-third.txt"
    echo "THIRD $kid $tag done $(ts)"
    ;;
  k18)
    printf 'k18cal,cal,5,%s,%s,88,0,0,0,0,0\n' "$K18_LO" "$K18_HI" > "$ROOT/input/k18.csv"
    for pp in pp1 pp2; do
      "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
        | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/raw-k18cal-gate.txt"
    done
    "$NODE" "$THIRD" --lo=$K18_LO --hi=$K18_HI --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
      | sed "s/^/k18cal,$CAP15,third,/" >> "$RAW/raw-k18cal-third.txt"
    echo "K18CAL_$tag $(ts)"
    ;;
esac
