#!/bin/sh
# round30 laneC — 4M extension runs (registered in worklist README round30 経過).
# Resume-safe (.done markers), 1 lane per invocation.
# Usage: sh hunt_r30c.sh <laneCA|laneCB>
LANE=$1
R() {  # R <tag> <m> <T> <iters> <seed> [warmfile]
  tag=$1; m=$2; T=$3; iters=$4; seed=$5; warm=$6
  if [ -f out/$tag.done ]; then echo "SKIP $tag"; return; fi
  if [ -n "$warm" ]; then
    FLUSH_FILE=out/w30_$tag.json WARM_FILE=warm/$warm node scripts/anneal_2bm_any2.js cat/cat_2_7_$m.json $T $iters $seed > out/$tag.log 2>&1
  else
    FLUSH_FILE=out/w30_$tag.json node scripts/anneal_2bm_any2.js cat/cat_2_7_$m.json $T $iters $seed > out/$tag.log 2>&1
  fi
  rc=$?
  last=$(tail -1 out/$tag.log)
  echo "$last" > out/$tag.done
  echo "DONE $tag rc=$rc $last"
}
case $LANE in
laneCA)
  # (2,7,17) T=36 cold 4M extension (decide cell; witness -> K=36)
  R e17_36_s12345  17 36 4000000 12345
  R e17_36_s777    17 36 4000000 777
  R e17_36_s31337  17 36 4000000 31337
  R e17_36_s121212 17 36 4000000 121212
  R e17_36_s424242 17 36 4000000 424242
  R e17_36_s999983 17 36 4000000 999983
  ;;
laneCB)
  # (2,7,14) T=33 warm 4M extension (K=32 conjecture; witness -> K=33)
  R e14_33_w11_s12345 14 33 4000000 12345 warm27_7_14_T33_w11.json
  R e14_33_w11_s777   14 33 4000000 777   warm27_7_14_T33_w11.json
  R e14_33_w22_s12345 14 33 4000000 12345 warm27_7_14_T33_w22.json
  R e14_33_w22_s777   14 33 4000000 777   warm27_7_14_T33_w22.json
  R e14_33_w33_s12345 14 33 4000000 12345 warm27_7_14_T33_w33.json
  R e14_33_w33_s777   14 33 4000000 777   warm27_7_14_T33_w33.json
  R e14_33_w44_s12345 14 33 4000000 12345 warm27_7_14_T33_w44.json
  R e14_33_w44_s777   14 33 4000000 777   warm27_7_14_T33_w44.json
  ;;
esac
echo "LANE_${LANE}_DONE"