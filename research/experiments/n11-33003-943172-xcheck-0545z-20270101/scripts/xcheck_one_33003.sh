#!/bin/bash
# xcheck_one_33003.sh STAGE [TAG] -- third-party (cross-lane) remeasure xcheck
# of the published n11-33003 battery ck5 WIN(1) CANDIDATE 943172 (published 42102977; same-lane xcheck remeasure 0350z 711eff1c + machine verifier 2ec04120)
# {23769} rank33 legal 99 (published 5262a948; same-lane fresh-cold remeasure
# 0045z lane, commit ac62dfe3 tree). This 0515z long-term lane session
# re-measures the key fresh-cold in a new independent process tree and
# compares node-exact against the published canonical rows fetched from
# main this session. Stages exist so each engine run fits one bash call
# (background processes do not survive between calls in this environment).
#
# Stages:
#   legal        legal probe (third cap=1) -> output/raw/legal-760030.txt
#   gate15 TAG   one gate pass @15M  (TAG in x1..x4) -> xcheck-gate.txt
#   batt30 TAG   one gate pass @30M  (TAG in y1..y4) -> xcheck-gate.txt
#   third15 TAG  one third pass @15M (TAG in X|Y)     -> xcheck-third.txt
#   k18 TAG      one k18cal bracket (gate pp1/pp2 @15M + third @15M)
#                -> raw-k18cal-gate.txt / raw-k18cal-third.txt, TAG START|END
#
# NOT an adjudication: verdicts NOT consumed; WIN/LOSS adjudication is the
# chain owner's exclusive right. 11x11 empty board UNKNOWN.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
RAW="$ROOT/output/raw"
mkdir -p "$RAW"
NODE="node"
JSREPLAY="$ROOT/scripts/jsreplay.js"
THIRD="$ROOT/scripts/third_impl.js"
CAP15=15000000
CAP30=30000000
KID=943172
LO=1152925903727362048
HI=67108864
LEGAL_EXP=86
K18_LO=1152921504606848033
K18_HI=268435456
stage="${1:?stage required}"
tag="${2:-}"
ts() { date -u +%H:%M:%SZ; }

sha_pin() { got=$(sha256sum "$1" | cut -d' ' -f1); [ "$got" != "$2" ] && { echo "ENGINE_SHA_DRIFT"; exit 1; }; }
sha_pin "$JSREPLAY" 845856175d3c793a7eb4306f5902ecda3f1c046a8a53e8f34ed375e51febc3df
sha_pin "$THIRD" 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998

case "$stage" in
  legal)
    echo "XCHECK_START $KID legal $(ts)"
    "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --row=$KID --cap=1 --memo-power=22 > "$RAW/legal-$KID.txt"
    legal=$(sed -n 's/^third,[^,]*,[^,]*,[^,]*,\([^,]*\),.*/\1/p' "$RAW/legal-$KID.txt")
    echo "LEGAL $KID derived=$legal expected=$LEGAL_EXP $(ts)"
    [ "$legal" != "$LEGAL_EXP" ] && { echo "LEGAL_MISMATCH $KID" | tee -a "$RAW/xcheck-mismatch.log"; exit 1; }
    ;;
  gate15|batt30)
    cap=$CAP15; [ "$stage" = batt30 ] && cap=$CAP30
    [ -z "$tag" ] && { echo "TAG required"; exit 1; }
    printf '%s,res,5,%s,%s,%s,0,0,0,0,0\n' "$KID" "$LO" "$HI" "$LEGAL_EXP" > "$ROOT/input/gate-$KID.csv"
    "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/gate-$KID.csv" --exact-replay-budget=$cap --only=5 --memo=22 \
      | sed "s/^/$KID,$cap,$tag,/" >> "$RAW/xcheck-gate.txt"
    echo "GATE $KID $stage $tag done $(ts)"
    ;;
  third15)
    [ -z "$tag" ] && { echo "TAG required"; exit 1; }
    "$NODE" "$THIRD" --lo=$LO --hi=$HI --stones=5 --legal=$LEGAL_EXP --row=$KID --cap=$CAP15 --memo-power=22 \
      | sed "s/^/$KID,$CAP15,$tag,/" >> "$RAW/xcheck-third.txt"
    echo "THIRD $KID $tag done $(ts)"
    ;;
  k18)
    [ -z "$tag" ] && { echo "TAG required"; exit 1; }
    printf 'k18cal,cal,5,%s,%s,88,0,0,0,0,0\n' "$K18_LO" "$K18_HI" > "$ROOT/input/k18.csv"
    for pp in pp1 pp2; do
      "$NODE" "$JSREPLAY" --exact-replay="$ROOT/input/k18.csv" --exact-replay-budget=$CAP15 --only=5 --memo=22 \
        | sed "s/^/k18cal,$CAP15,$pp,/" >> "$RAW/raw-k18cal-gate.txt"
    done
    "$NODE" "$THIRD" --lo=$K18_LO --hi=$K18_HI --stones=5 --legal=88 --row=k18cal --cap=$CAP15 --memo-power=22 \
      | sed "s/^/k18cal,$CAP15,third,/" >> "$RAW/raw-k18cal-third.txt"
    echo "K18CAL_$tag $(ts)"
    ;;
  *)
    echo "unknown stage $stage"; exit 1 ;;
esac
