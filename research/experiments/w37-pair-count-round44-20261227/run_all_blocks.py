"""Run per-block exact neutral counting for idx57/16/18 with DRAT proof."""
import os, sys, json, subprocess, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
from lib import *
import numpy as np
X = np.load(os.path.join(HERE, 'known_X.npy')); pms = np.load(os.path.join(HERE, 'known_pms.npy'))
rows = read_census_table()
outdir = os.path.join(HERE, 'blocks_exact'); os.makedirs(outdir, exist_ok=True)
summary = {}
for idx in [57, 16, 18]:
    r = next(x for x in rows if x['idx'] == idx)
    known_idx = np.where(pms == r['rep_mask'])[0].tolist()
    svs = set(load_instance()['sing_vars'])
    blocks = {}
    for k, i in enumerate(known_idx):
        b = tuple(sorted(j for j in np.nonzero(X[i])[0].tolist() if j in svs))
        blocks.setdefault(b, []).append(k)
    reps = [v[0] for v in blocks.values()]
    print(f'idx={idx} blocks={len(blocks)} reps={reps}', flush=True)
    def run_one(k):
        prefix = os.path.join(outdir, f'idx{idx}_k{k}')
        cmd = [sys.executable, os.path.join(HERE, 'solve_block.py'), '--idx', str(idx), '--solver', 'cadical195', '--tlim', '0', '--label', f'block{k}', '--fix-known', str(k), '--block-mode', 'singneut', '--proof', '--out', prefix]
        t0 = time.time()
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
            tail = '\n'.join(p.stdout.splitlines()[-4:])
            rc = p.returncode
        except subprocess.TimeoutExpired:
            tail = 'EXTERNAL_TIMEOUT'; rc = -999
        dt = time.time() - t0
        print(f'[{idx} block k={k}] rc={rc} dt={dt:.2f} tail={tail[-500:]}', flush=True)
        jp = prefix + '.json'
        j = json.load(open(jp)) if os.path.exists(jp) else {}
        return dict(k=k, rc=rc, dt=dt, sat=j.get('sat'), expected=j.get('expected'), status=j.get('status'), drat_status=j.get('drat_status'), drat_full_status=j.get('drat_full_status'), proof_add_lines=j.get('proof_add_lines'), proof_del_lines=j.get('proof_del_lines'), conflicts=j.get('stats', {}).get('conflicts'), elapsed=j.get('elapsed'))
    with ThreadPoolExecutor(max_workers=16) as ex:
        res_list = list(ex.map(run_one, reps))
    res_list.sort(key=lambda x: reps.index(x['k']))
    summary[idx] = dict(expected_total=r['count'], distinct_blocks=len(blocks), block_sizes=[len(v) for v in blocks.values()], results=res_list)
    exact_counts = [x['expected'] for x in res_list if x['sat'] is False]
    print(f'IDX {idx} blocks_proven_exact={len(exact_counts)} sum={sum(exact_counts)} expected={r["count"]}', flush=True)
json.dump(summary, open(os.path.join(HERE, 'blocks_exact_summary.json'), 'w'), indent=1)
print('ALL_DONE', flush=True)
