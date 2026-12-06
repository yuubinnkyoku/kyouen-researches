#!/bin/bash
# Exploratory third-impl A/B pairs at 100M cap for the two gate-indef-30m rows
# (r818, r847). NOT part of the pinned battery; confirms the exploratory gate
# verdicts at the two-implementation level. Resume-safe per side.
LANE=/home/user/knowledge/kyouen-research/_n11-153rd-class16901-lane
WORK=/home/user/kwork/n16901
TJS=$WORK/third_impl.js
LOG=$LANE/output/lane16901.log
run_pair() {
  row=$1; lo=$2; hi=$3; legal=$4
  for side in A B; do
    out=$LANE/output/r${row}.thirdx.100000000.${side}
    [ -s "$out" ] && grep -aq "^third," "$out" && continue
    (cd "$WORK" && node "$TJS" --lo=$lo --hi=$hi --stones=5 --legal=$legal --row=r${row}x100m --cap=100000000 2>/dev/null > "$out")
  done
  A=$(cut -d, -f1-8,10- "$LANE/output/r${row}.thirdx.100000000.A")
  B=$(cut -d, -f1-8,10- "$LANE/output/r${row}.thirdx.100000000.B")
  if [ "$A" = "$B" ]; then
    echo "$(date -u +%T) EXPLORATORY r$row thirdx pair node-identical cap=100000000 [$(cut -d, -f6,7 $LANE/output/r${row}.thirdx.100000000.A)]" >> "$LOG"
  else
    echo "$(date -u +%T) EXPLORATORY r$row thirdx PAIR_MISMATCH cap=100000000" >> "$LOG"
  fi
}
run_pair 818 1155454779397242882 131072 97
run_pair 847 1152922054362923008 288 91
