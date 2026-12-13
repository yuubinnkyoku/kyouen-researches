#!/bin/bash
# pincheck_7791_completion.sh -- run AFTER LANE7791_DONE (queue complete).
# 7791 has NO backward dup pins (0 at staging, re-verified 1050Z re-audit kit).
# Forward dups create obligations for the partner rows when measured here:
#   r2504 = r3550 (class 6372), r2549 = r7149 (class 9330).
# WIN-form rows get the node-ratio band check (~1.185, 20423 r6921 precedent).
set -u
L=/home/user/knowledge/kyouen-research/_n11-224th-class7791-lane
O=$L/output
echo "=== pincheck 7791 completion $(date -u +%F' '%T)"
n=$(ls $O | grep -cE "^r[0-9]+\.done$"); t=$(ls $O | grep -cE "^r[0-9]+\.third\.done$")
echo "done_rows=$n third_done_rows=$t (expect 56/56)"
for r in 2504 2549; do
  g=$(cat $O/r${r}.done 2>/dev/null); th=$(cat $O/r${r}.third.done 2>/dev/null)
  echo "forward-dup r$r: gate=[$g] third=[$th]"
  case "$r" in 2504) p="r3550 (class 6372)";; 2549) p="r7149 (class 9330)";; esac
  echo "  -> ARMED pin for $p: partner must reproduce these node-exact at the same caps"
done
echo "=== WIN-form node-ratio check"
for f in $(ls $O | grep -E "^r[0-9]+\.done$"); do
  r=${f#r}; r=${r%.done}
  [ "$(cut -d' ' -f1 $O/$f)" = "1" ] || continue
  gn=$(awk '{print $2}' $O/$f)
  if [ -s $O/r${r}.third.done ]; then
    tn=$(awk '{print $2}' $O/r${r}.third.done)
    ratio=$(awk -v a=$tn -v b=$gn 'BEGIN{printf "%.4f", a/b}')
    echo "  WIN row r$r: gate=$gn third=$tn ratio=$ratio (band ~1.185)"
  else
    echo "  WIN row r$r: gate=$gn third=PENDING"
  fi
done
echo "PINCHECK_7791 END"
