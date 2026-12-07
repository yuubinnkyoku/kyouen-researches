#!/bin/sh
# (8,9) k=18 = 3a-6 complete enumeration lane (pack_enum8, 758 configs:
# 6P 16 + 4P1S 140 + 2P2S 234 + 3S 28 + 3P1E 156 + P1S1E 168 + 2E 16).
# Decides K_2D(8,9): all found:false => K_2D(8,9) = 17 EXACT (K1797 witness, unconditional;
# also the 3rd cell of the even-a exception family (4,5)=9,(6,7)=13,(8,9)=17=2a+1).
# Any found:true => K_2D(8,9) >= 18 (verify witness with verify_witness.py box [8,9,1])
# AND falsifies K1808 (k=18 requires 2t+u-R0 = 9 > a = 8).
W=/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/work
S=/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/scripts
cd $W || exit 9
LOG=t89k18_status.txt
run8() {
  tag=$1; shift
  ck=ck_t89k18_$tag.json; out=out_t89k18_$tag.json; log=log_t89k18_$tag.txt
  if [ -f "$out" ] && [ ! -f "$ck" ]; then echo "$(date -u +%H:%M:%S) SKIP t89k18 $tag" >> $LOG; return 0; fi
  start=$(date +%s)
  while :; do
    env "$@" node $S/pack_enum8.js 8 9 quads_8x9.json $ck 900000 >> $out 2>> $log
    rc=$?
    echo "$(date -u +%H:%M:%S) t89k18 $tag rc=$rc" >> $LOG
    if [ $rc -ne 3 ]; then break; fi
    now=$(date +%s); if [ $((now - start)) -gt 28800 ]; then echo "TIMECAP t89k18 $tag" >> $LOG; break; fi
  done
}
echo "T89K18 RUNNER START $(date -u +%H:%M:%S)" >> $LOG
while IFS= read -r line; do
  eval "$line"
done < t89k18_configs.txt
echo "T89K18 ALL DONE $(date -u +%H:%M:%S)" >> $LOG
