#!/bin/bash
# gate battery driver for class-12643 rows 529..544 (97th host, all @15M)
# after each row: copy the 4 raws to the knowledge mount so a sandbox reset
# cannot lose completed rows
cd /home/user/gatework
for r in 529 530 531 532 533 534 535 536 537 538 539 540 541 542 543 544; do
  ./gate4.sh r$r r$r.input.csv 15000000
  cp -f raws/r${r}.pp*.out /home/user/knowledge/kyouen-research/_n97-lane-kit/raws-529-544/ 2>/dev/null
  cp -f raws/r${r}.pp*.err /home/user/knowledge/kyouen-research/_n97-lane-kit/raws-529-544/ 2>/dev/null
done
echo "$(date -u +%H:%M:%S) BATCH16 ALL DONE" >> gate-batch.log
