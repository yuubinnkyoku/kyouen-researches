import sys, os, time, argparse
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze
from ortools.sat.python import cp_model

A = analyze()
lines = A['lines']; cand = A['cand']; dem = A['dem']
pvs = [j for j, l in A['pair_vars']]
rows = []
with open(os.path.join(os.path.dirname(__file__), 'root_pair_orbits.tsv')) as f:
    for line in f:
        if line.startswith('#') or not line.strip(): continue
        p = line.rstrip('\n').split('\t')
        rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3], orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))

def build(mask=None, fixed=None):
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f'x{j}') for j in range(372)]
    # incidence
    inc = [[] for _ in range(400)]
    for j, l in enumerate(cand):
        for p in lines[l]: inc[p].append(j)
    for p in range(400):
        if dem[p] == 0:
            assert not inc[p]
            continue
        m.Add(sum(x[j] for j in inc[p]) == int(dem[p]))
    if mask is not None:
        for i, j in enumerate(pvs):
            m.Add(x[j] == ((mask >> i) & 1))
    if fixed:
        for j, v in fixed.items():
            m.Add(x[j] == v)
    return m, x

def run(idx, tlim=10.0, workers=1, fixed=None, solver_name='default'):
    r = rows[idx]
    m, x = build(r['mask'], fixed)
    if solver_name == 'default':
        s = cp_model.CpSolver()
    elif solver_name == 'core':
        s = cp_model.CpSolver()
        s.parameters.num_search_workers = workers
    s.parameters.max_time_in_seconds = tlim
    s.parameters.num_search_workers = workers
    s.parameters.log_search_progress = False
    t = time.time()
    st = s.Solve(m)
    dt = time.time() - t
    names = {cp_model.OPTIMAL: 'OPTIMAL', cp_model.FEASIBLE: 'FEASIBLE', cp_model.INFEASIBLE: 'INFEASIBLE', cp_model.MODEL_INVALID: 'MODEL_INVALID', cp_model.UNKNOWN: 'UNKNOWN'}
    extra = ''
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        sel = [j for j in range(372) if s.Value(x[j])]
        extra = f' selected={len(sel)}'
    print(f'idx={idx} k={r["k"]} mask={r["mask"]} known={r["known"]} workers={workers} tlim={tlim}: {names.get(st, st)} dt={dt:.3f}{extra} stats={s.ResponseStats() if False else ""}', flush=True)
    return st, dt

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('ids', nargs='*', type=int)
    ap.add_argument('--tlim', type=float, default=10.0)
    ap.add_argument('--workers', type=int, default=1)
    args = ap.parse_args()
    ids = args.ids if args.ids else [0, 3, 5, 6, 11, 111, 1, 2, 13, 16, 18, 57]
    for idx in ids:
        run(idx, args.tlim, args.workers)
