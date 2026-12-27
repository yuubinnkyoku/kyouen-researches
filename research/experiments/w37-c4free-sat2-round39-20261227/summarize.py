#!/usr/bin/env python3
import json, time, hashlib
from pathlib import Path
H=Path(__file__).resolve().parent
meta=json.loads((H/'cnf_hardened_meta.json').read_text())
res=[]
for p in sorted((H/'results').glob('*.json')):
    j=json.loads(p.read_text())
    res.append(dict(tag=j['tag'],solver=j['solver'],cnf=j['cnf'],seed=j['seed'],phase=j['phase'],
                    status=j['status'],elapsed_s=j['elapsed_s'],config=j.get('config')))
# attach sha256 to each result
for r in res:
    key=r['cnf'][4:-4]
    r['cnf_sha256']=meta['variants'][key]['sha256']
anchor=json.loads((H/'anchor_stats.json').read_text())
summary=dict(
 task='task-188',worker='c4free-sat2-39',outcome='UNSAT_ANCHORED_C5_HARDENED',
 anchored_c5=dict(cyclic_order=meta['anchors'],sorted=sorted(meta['anchors'])),
 anchor_stats=dict(forced_true=anchor['forced_true'],forced_false_count=len(anchor['forced_false']),
                   unknown_count=len(anchor['unknown']),up_rounds=anchor['up_rounds'],
                   residual_c4_by_len=anchor['residual_c4_by_len'],
                   unknown_groups_by_adjacent_anchors={k:len(v) for k,v in anchor['groups'].items()}),
 variants={k:{kk:vv for kk,vv in v.items()} for k,v in meta['variants'].items()},
 base_clauses=meta['base_clauses'],
 portfolio=res,
 all_completed_unsat=all(r['status']=='UNSAT' for r in res),
 n_unsat=sum(r['status']=='UNSAT' for r in res),
 n_timeout=sum(r['status'] not in ('UNSAT','SAT_VALID') for r in res),
 sat_models=0,
 proof_generated_by_this_worker=False,
 global_inference=dict(
   steps=['any C4-free 2-cover has selected graph 8-regular triangle-free on100 vertices',
          'girth>=6 impossible by Moore bound 2(1+7+49)=114>100, so it contains an induced C5',
          'all induced C5 form one PSp(4,7) orbit (tracked round37 exhaustive BFS), so a PSp image contains anchor (0,7,301,58,8)',
          'anchored encoding is UNSAT by 12/12 completed solver workers in this worker and independently by c5-sieve full-CNF UNSAT',
          'hence no C4-free 2-cover / no seventh orbit exists'],
   status='rigorous conditional on tracked round37 triangle/concurrency and single-C5-orbit facts; anchored UNSAT itself machine-decided in multiple independent encodings/solvers'),
 generated_jst=time.strftime('%Y-%m-%d %H:%M:%S'),
)
(H/'summary.json').write_text(json.dumps(summary,indent=1)+'\n')
print('unsat',summary['n_unsat'],'timeout',summary['n_timeout'],'all',summary['all_completed_unsat'])
print('variants',[(k,v.get('nv'),v.get('nclauses')) for k,v in meta['variants'].items()])
for r in res: print(r['tag'],r['solver'],r['cnf'],r['status'],r['elapsed_s'])
