import json,glob,statistics
from collections import Counter
from pathlib import Path
HERE=Path('scratch/neardefect-round10')
recs=[json.loads(l) for l in (HERE/'canonical835_sa_fixed.jsonl').read_text().splitlines() if l.strip()]
print('partial canonical835 records',len(recs),'idx range',min(r['idx'] for r in recs),max(r['idx'] for r in recs))
Ds=Counter(r['fixed100']['D'] for r in recs); Es=Counter(r['fixed100']['E'] for r in recs)
print('D distribution sorted',dict(sorted(Ds.items())))
print('min D',min(Ds),'max D',max(Ds),'mean',round(statistics.mean(r['fixed100']['D'] for r in recs),2),'median',statistics.median(r['fixed100']['D'] for r in recs))
low=sorted(recs,key=lambda r:(r['fixed100']['D'],r['idx']))[:10]
print('lowest:',[(r['idx'],r['fixed100']['D'],r['fixed100']['E'],r['fixed100']['loads']) for r in low])
high=sorted(recs,key=lambda r:(-r['fixed100']['D'],r['idx']))[:5]
print('highest:',[(r['idx'],r['fixed100']['D'],r['fixed100']['loads']) for r in high])
# intensive results
for fn in ['sa_long4.json','sa_intensive4.json']:
    a=json.loads((HERE/fn).read_text()); print(fn,[(r['idx'],r['fixed100']['D'],r['fixed100']['E'],r['fixed100']['loads']) for r in a])
# bench8
b=[json.loads(l) for l in (HERE/'bench8.jsonl').read_text().splitlines() if l.strip()]
print('bench8 free',[(r['idx'],r['status'],r.get('D'),r.get('best_bound'),r['wall_s']) for r in b if not r['fix_size']])
print('bench8 fixed',[(r['idx'],r['status'],r.get('D'),r.get('best_bound'),r['wall_s']) for r in b if r['fix_size']])
print('probes',[json.loads(l) for l in (HERE/'cpsat_probe.jsonl').read_text().splitlines()])
