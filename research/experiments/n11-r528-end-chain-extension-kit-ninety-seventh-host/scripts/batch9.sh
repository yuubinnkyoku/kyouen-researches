#!/bin/bash
# gate battery driver for class-12643 rows 520..528 (97th host, all @15M)
cd /home/user/gatework
for r in 520 521 522 523 524 525 526 527 528; do
  ./gate4.sh r$r r$r.input.csv 15000000
done
echo "$(date -u +%H:%M:%S) BATCH9 ALL DONE" >> gate-batch.log
