#!/bin/sh
# verify-complete.sh : merge workers -> complete record -> full verification battery (run after WORKER-COMPLETE x2)
cd /home/user/work/1920z
set -e
echo "== merge =="
node merge-dedup.js pa-96599.jsonl whale-96599-complete.jsonl w0.jsonl w1.jsonl | tee merge-stats.json
echo "== progress65 =="
node progress65.js whale-96599-complete.jsonl 1343013188128 | tee progress-complete.json
echo "== extract increment2 =="
node extract-inc2.js whale-96599.jsonl whale-96599-increment.jsonl whale-96599-complete.jsonl whale-96599-increment2.jsonl | tee inc2-stats.json
echo "== sample pick =="
node pick-sample.js whale-96599.jsonl whale-96599-complete.jsonl xcheck-only.txt xcheck-sample.json
echo "== fresh rerun of 16 sample slices =="
rm -f xcheck-rerun.jsonl
node canon65par.js canon-slice65 --plan plan65.jsonl --rep 96599 --out xcheck-rerun.jsonl --thresh 1000000000 --budget-ms 270000 --only xcheck-only.txt > xcheck-rerun.summary.json 2> xcheck-rerun.err
cat xcheck-rerun.summary.json
echo "== byte verify 16/16 =="
node slice_partition.js verify xcheck-rerun.jsonl whale-96599-complete.jsonl | tee xcheck-verify.json
echo "== independent python sum =="
python3 - <<'EOF' | tee py-sum.json
import json
leaves=closed=mult=cyc=nodes=0; ndone=0
for line in open('whale-96599-complete.jsonl'):
    t=line.strip()
    if not t: continue
    r=json.loads(t)
    if r.get('type')=='done' and r.get('complete'):
        ndone+=1; leaves+=r['leaves']; closed+=r['closed']; mult+=r['closedMultSum']; cyc+=r['cyclic']; nodes+=r['nodes']
print(json.dumps({'mode':'independent-python-sum','doneRecords':ndone,'leaves':leaves,'closed':closed,'closedMultSum':mult,'cyclic':cyc,'nodes':nodes}))
EOF
echo "== sha256 =="
sha256sum whale-96599-complete.jsonl whale-96599-increment2.jsonl whale-96599.jsonl whale-96599-increment.jsonl pa-96599.jsonl w0.jsonl w1.jsonl xcheck-rerun.jsonl | tee sha256-all.txt
echo "VERIFY-PIPELINE-DONE"
