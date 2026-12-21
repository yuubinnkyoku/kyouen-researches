#!/bin/bash
# xcheck60m_r6687.sh -- third-party independent re-run of the r6687 two-impl 60M
# escalation battery (0850z session, 2026-12-12). Verifies the two published kits:
#   0820z host_bin gate kit  (research/experiments/n11-r6687-gate60m-hostbin-0820z-20261212, 9f8dca29)
#   0830z twoimpl60m battery (research/experiments/n11-r6687-twoimpl60m-battery-0830z-20261212)
# Engines (sha256-verified fleet pins, copied read-only from the knowledge-mount
# lane dirs, NOT from the published kits):
#   host_bin      36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb
#   third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998
#   k18.input.csv 40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629
#   r6687.input.csv 082b2bab126871f657188c225a5e85177a0a04b03f7d88bdac5d7c31860ddef6
# Expectations are pinned by the PUBLISHED primary records (not by this session):
#   k18 gate 2/2 @15M: 88,0,15000000,2,2794769
#   k18 third prefix:  third,k18cal,5,88,88,2,3206199,1825665 (ttOverwrites=66792)
#   r6687 gate 1 pass @30M (lane INDET form): 103,0,30000000,0,30000000
#   r6687 gate 4/4 fresh-cold @60M: 103,0,60000000,1,30861702
#   r6687 third A/B pair @60M: node-identical (fields 1-8,10-), result=1, nodes=36948460, clean
# Calibration gates ABORT before any r6687 60M pass if k18 or the 30M form fails.
# Strictly sequential, single process at a time, nice -n 19. Verdicts NOT consumed.
set -u
W=/home/user/work/r6687-xcheck-0850z
cd "$W"
LOG=$W/output/xcheck60m_r6687.log
BIN=$W/host_bin
TJS=$W/third_impl.js
echo "$(date -u +%F' '%T) XCHECK60M_R6687_START pid=$$ bin=$(sha256sum "$BIN" | cut -c1-16) third=$(sha256sum "$TJS" | cut -c1-16)" >> "$LOG"

gate() { # $1=input $2=budget $3=outfile
  nice -n 19 "$BIN" --n=11 --memo=22 --only=5 --exact-order=count \
    --exact-replay="$1" --exact-replay-budget="$2" > "$3" 2> "$3.err"
}

# ---- calibration 1: k18 gate 2/2 @15M ----
gate k18.input.csv 15000000 output/k18cal.pp1.out
gate k18.input.csv 15000000 output/k18cal.pp2.out
c1=$(grep -a "^replay," output/k18cal.pp1.out | cut -d, -f4-8)
c2=$(grep -a "^replay," output/k18cal.pp2.out | cut -d, -f4-8)
echo "$(date -u +%T) k18 gate pp1=[$c1] pp2=[$c2]" >> "$LOG"
if [ "$c1" != "88,0,15000000,2,2794769" ] || [ "$c1" != "$c2" ]; then
  echo "$(date -u +%T) k18 GATE_MISMATCH -- ABORT (no r6687 pass run)" >> "$LOG"; exit 1
fi

# ---- calibration 2: k18 third prefix ----
nice -n 19 node "$TJS" --lo=1152921504606848033 --hi=268435456 --stones=5 --legal=88 --row=k18cal --cap=15000000 > output/k18cal.third.txt 2> output/k18cal.third.err
t1=$(cat output/k18cal.third.txt)
echo "$(date -u +%T) k18 third=[$t1]" >> "$LOG"
if [ "${t1:0:38}" != "third,k18cal,5,88,88,2,3206199,1825665" ]; then
  echo "$(date -u +%T) k18 THIRD_PREFIX_MISMATCH -- ABORT (no r6687 pass run)" >> "$LOG"; exit 1
fi

# ---- calibration 3: r6687 gate 1 pass @30M reproduces the lane INDET form ----
gate r6687.input.csv 30000000 output/r6687.30000000.repro.out
r30=$(grep -a "^replay," output/r6687.30000000.repro.out | cut -d, -f4-8)
echo "$(date -u +%T) r6687 @30M repro=[$r30]" >> "$LOG"
if [ "$r30" != "103,0,30000000,0,30000000" ]; then
  echo "$(date -u +%T) r6687 30M_FORM_MISMATCH -- ABORT (no 60M pass run)" >> "$LOG"; exit 1
fi

# ---- gate battery: r6687 4 fresh-cold passes @60M ----
for i in 1 2 3 4; do
  gate r6687.input.csv 60000000 output/r6687.60000000.pp${i}.out
  f=$(grep -a "^replay," output/r6687.60000000.pp${i}.out | cut -d, -f4-8)
  echo "$(date -u +%T) r6687 @60M pp${i}=[$f]" >> "$LOG"
done

# ---- third pair: r6687 A/B @60M (row label matches the published kit for field-for-field comparison) ----
nice -n 19 node "$TJS" --lo=1152922054363713536 --hi=32 --stones=5 --legal=103 --row=r6687x60m --cap=60000000 > output/r6687.third.A.60000000 2> output/r6687.third.A.60000000.err
echo "$(date -u +%T) r6687 third.A done" >> "$LOG"
nice -n 19 node "$TJS" --lo=1152922054363713536 --hi=32 --stones=5 --legal=103 --row=r6687x60m --cap=60000000 > output/r6687.third.B.60000000 2> output/r6687.third.B.60000000.err
echo "$(date -u +%T) r6687 third.B done" >> "$LOG"

echo "$(date -u +%F' '%T) XCHECK60M_R6687_ALL_COMPLETE" >> "$LOG"
