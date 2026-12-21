#!/bin/bash
# gate battery escalation for row 530 @30M (97th host)
cd /home/user/gatework
for p in pp5 pp6 pp7 pp8; do
  (
    ./gate --n=11 --memo=22 --only=5 --exact-order=count \
      --exact-replay=r530.input.csv --exact-replay-budget=30000000 \
      > raws/r530.${p}.out 2> raws/r530.${p}.err
    echo "$(date -u +%H:%M:%S) r530 ${p} done" >> gate-batch.log
  ) &
done
wait
cp -f raws/r530.pp5* raws/r530.pp6* raws/r530.pp7* raws/r530.pp8* /home/user/knowledge/kyouen-research/_n97-lane-kit/raws-529-544/ 2>/dev/null
echo "$(date -u +%H:%M:%S) r530 30M ALL4 DONE" >> gate-batch.log
