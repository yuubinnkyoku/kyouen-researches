#!/bin/sh
# round30 laneD — (2,7,14) T=33 gen-profile (5,9,0,0) warm 4M hunts.
# The full-cover side is covered by laneCB (w11..w44) and cold by r27/r30;
# this lane covers the K1869 gen side with structured warm starts
# (make_warm_gen_r30.py, Sum2 slack 1). Resume-safe (.done markers).
# Usage: sh hunt_r30d.sh <laneDA|laneDB>
LANE=$1
R() {  # R <tag> <m> <T> <iters> <seed> <warmfile>
  tag=$1; m=$2; T=$3; iters=$4; seed=$5; warm=$6
  if [ -f out/$tag.done ]; then echo "SKIP $tag"; return; fi
  FLUSH_FILE=out/w30_$tag.json WARM_FILE=warm/$warm node scripts/anneal_2bm_any2.js cat/cat_2_7_$m.json $T $iters $seed > out/$tag.log 2>&1
  rc=$?
  last=$(tail -1 out/$tag.log)
  echo "$last" > out/$tag.done
  echo "DONE $tag rc=$rc $last"
}
case $LANE in
laneDA)
  R g14_33_w11_s12345 14 33 4000000 12345 warm30_7_14_T33_gen_s11.json
  R g14_33_w22_s12345 14 33 4000000 12345 warm30_7_14_T33_gen_s22.json
  R g14_33_w33_s12345 14 33 4000000 12345 warm30_7_14_T33_gen_s33.json
  R g14_33_w44_s12345 14 33 4000000 12345 warm30_7_14_T33_gen_s44.json
  ;;
laneDB)
  R g14_33_w11_s777 14 33 4000000 777 warm30_7_14_T33_gen_s11.json
  R g14_33_w22_s777 14 33 4000000 777 warm30_7_14_T33_gen_s22.json
  R g14_33_w33_s777 14 33 4000000 777 warm30_7_14_T33_gen_s33.json
  R g14_33_w44_s777 14 33 4000000 777 warm30_7_14_T33_gen_s44.json
  ;;
esac
echo "LANE_${LANE}_DONE"