#!/bin/bash
# xcheck_one_33003b.sh STAGE KID LO HI LEGAL [TAG] -- third-party remeasure
# xcheck of published n11-33003 battery LOSS keys (this 0515z lane part 3).
# Generalized multi-key version of xcheck_one_33003.sh: the key parameters
# are per-call arguments. Stages:
#   legal KID LO HI LEGAL        legal probe (third cap=1)
#   gate15 KID LO HI LEGAL TAG  one gate pass @15M (tags x1..x4)
#   third15 KID LO HI LEGAL TAG one third pass @15M (tags X|Y)
#   k18 TAG                      k18cal bracket (gate pp1/pp2 + third @15M)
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
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

case "$stage" in
  legal|gate15|third15)
    kid="${2:?kid}"; lo="${3:?lo}"; hi="${4:?hi}"; legal="${5:?legal}"; tag="${6:-}"
    ;;
  k18)
    tag="${2:?TAG required}"
    ;;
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
  gate15)
    [ -z "$tag" ] && { echo "TAG required"; exit 1; }
    printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$kid" "$lo" "$hi" "$legal" > "$ROOT/input/gate-$kid.csv"
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$kid.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
      | sed "s/^/$kid,$CAP15,$tag,/" >> "$RAW/xcheck-gate.txt"
    echo "GATE $kid $tag done $(ts)"
    ;;
  third15)
    [ -z "$tag" ] && { echo "TAG required"; exit 1; }
    "$NODE" "$THIRD" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=$kid --cap=$CAP15 --memo-power=22 \
      | sed "s/^/$kid,$CAP15,$tag,/" >> "$RAW/xcheck-third.txt"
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
