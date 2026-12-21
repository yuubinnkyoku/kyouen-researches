#!/bin/sh
W=/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/work
S=/home/user/knowledge/kyouen-research/_dimcirc7-mstab7/scripts
cd $W || exit 9
LOG=t710_status.txt
run6() {
  tag=$1; shift
  ck=ck_t710_$tag.json; out=out_t710_$tag.json; log=log_t710_$tag.txt
  if [ -f "$out" ] && [ ! -f "$ck" ]; then echo "$(date -u +%H:%M:%S) SKIP t710 $tag" >> $LOG; return 0; fi
  start=$(date +%s)
  while :; do
    env "$@" node $S/pack_enum6.js 7 10 quads_7x10.json $ck 900000 >> $out 2>> $log
    rc=$?
    echo "$(date -u +%H:%M:%S) t710 $tag rc=$rc" >> $LOG
    if [ $rc -ne 3 ]; then break; fi
    now=$(date +%s); if [ $((now - start)) -gt 14400 ]; then echo "TIMECAP t710 $tag" >> $LOG; break; fi
  done
}
echo "T710 RUNNER START $(date -u +%H:%M:%S)" >> $LOG
while IFS= read -r line; do
  eval "$line"
done < t710_configs.txt
echo "T710 ALL DONE $(date -u +%H:%M:%S)" >> $LOG
