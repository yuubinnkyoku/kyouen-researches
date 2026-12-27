import sys, os, time, json, argparse
import multiprocessing as mp

HERE = os.path.dirname(os.path.abspath(__file__))

def get_rows():
    rows = []
    with open(os.path.join(HERE, 'root_pair_orbits.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip(): continue
            p = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3], orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    return rows

def one(args):
    idx, tlim, workers = args
    sys.path.insert(0, HERE)
    from lib_residual import analyze
    from cpsat_probe import rows, build
    import time
    from ortools.sat.python import cp_model
    r = rows[idx]
    m, x = build(r['mask'])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tlim
    s.parameters.num_search_workers = workers
    s.parameters.random_seed = 1
    t = time.time()
    st = s.Solve(m)
    dt = time.time() - t
    names = {cp_model.OPTIMAL: 'OPTIMAL', cp_model.FEASIBLE: 'FEASIBLE', cp_model.INFEASIBLE: 'INFEASIBLE', cp_model.MODEL_INVALID: 'MODEL_INVALID', cp_model.UNKNOWN: 'UNKNOWN'}
    return dict(idx=idx, k=r['k'], mask=r['mask'], pairs=r['pairs'], known=r['known'], status=names[st], dt=dt,
                branches=s.NumBranches(), conflicts=s.NumConflicts())

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--tlim', type=float, default=4.0)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--procs', type=int, default=8)
    ap.add_argument('--known', action='store_true')
    ap.add_argument('--ids', default='')
    args = ap.parse_args()
    rows = get_rows()
    if args.ids:
        ids = [int(x) for x in args.ids.split(',')]
    else:
        ids = [r['idx'] for r in rows if (args.known or not r['known'])]
    tasks = [(i, args.tlim, args.workers) for i in ids]
    out = []
    t0 = time.time()
    with mp.Pool(args.procs) as pool:
        for res in pool.imap_unordered(one, tasks):
            out.append(res)
            print(f"idx={res['idx']} k={res['k']} mask={res['mask']} pairs={res['pairs']!r} known={res['known']} {res['status']} dt={res['dt']:.2f} branches={res['branches']} conflicts={res['conflicts']}", flush=True)
    out.sort(key=lambda z: z['idx'])
    json.dump(dict(tlim=args.tlim, workers=args.workers, wall=time.time() - t0, results=out), open(os.path.join(HERE, 'cpsat_batch_results.json'), 'w'), indent=1)
    from collections import Counter
    print('SUMMARY', Counter(z['status'] for z in out), 'wall', round(time.time() - t0, 1), flush=True)
    for st in ['INFEASIBLE', 'UNKNOWN', 'OPTIMAL', 'FEASIBLE']:
        print(st, [(z['idx'], z['k'], z['mask'], round(z['dt'], 2)) for z in out if z['status'] == st], flush=True)
