"""Single-worker CP-SAT residual-cover worker for final2-round45 (task-215).

Model reconstructed from tracked round40 cnf_meta.json + round44 orbit table:
  372 binary candidate-line vars, 400 point demand equalities (sum x = dem[p]),
  12 pair variables fixed according to the chosen pair-subset orbit mask.
All writes stay inside scratch/final2-round45.
"""
import argparse, json, os, sys, time
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
R40 = os.path.join(ROOT, 'research', 'experiments', 'w37-c4-sat-enum-round40-20261227')
R44 = os.path.join(ROOT, 'research', 'experiments', 'w37-pair-hard-round44-20261227')


def load_meta():
    with open(os.path.join(R40, 'cnf_meta.json')) as f:
        return json.load(f)


def load_rows():
    rows = []
    with open(os.path.join(R44, 'root_pair_orbits.tsv')) as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            rows.append(dict(idx=int(p[0]), k=int(p[1]), mask=int(p[2]), pairs=p[3],
                             orbit_size=int(p[4]), known=int(p[5]), count=int(p[6])))
    return rows


def build(idx, lin=1, presolve=1, sym=2, extra=None):
    meta = load_meta()
    rows = load_rows()
    r = rows[idx]
    lines = meta['lines']
    cand = list(map(int, meta['cand']))
    dem = list(map(int, meta['dem']))
    inc = [[] for _ in range(400)]
    for j, l in enumerate(cand):
        for p in lines[l]:
            inc[p].append(j)
    # derive the 12 pair variables exactly as in tracked round42 lib_residual.py
    D1 = [p for p in range(400) if dem[p] == 1]
    pvs = []
    for j, l in enumerate(cand):
        h = [p for p in lines[l] if dem[p] == 1]
        if len(h) == 2:
            pvs.append(j)
    assert len(pvs) == 12, len(pvs)
    m = cp_model.CpModel()
    x = [m.NewBoolVar('x%d' % j) for j in range(372)]
    for p in range(400):
        if dem[p] == 0:
            assert not inc[p], p
            continue
        m.Add(sum(x[j] for j in inc[p]) == int(dem[p]))
    for i, j in enumerate(pvs):
        m.Add(x[j] == ((r['mask'] >> i) & 1))
    s = cp_model.CpSolver()
    p = s.parameters
    p.num_search_workers = 1
    p.linearization_level = lin
    p.cp_model_presolve = bool(presolve)
    p.symmetry_level = sym
    p.log_search_progress = True
    p.log_to_stdout = True
    return m, x, s, r, pvs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('idx', type=int)
    ap.add_argument('tlim', type=float)
    ap.add_argument('--seed', type=int, default=1)
    ap.add_argument('--lin', type=int, default=1)
    ap.add_argument('--presolve', type=int, default=1)
    ap.add_argument('--sym', type=int, default=2)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--extra', default='{}')
    ap.add_argument('--outdir', required=True)
    ap.add_argument('--tag', default='')
    ap.add_argument('--reqtlim', type=float, default=0.0)
    ap.add_argument('--seed_sym', type=int, default=-1)
    a = ap.parse_args()
    outdir = os.path.abspath(a.outdir)
    os.makedirs(outdir, exist_ok=True)
    os.chdir(outdir)
    t = time.time(); wall_start = time.time()
    m, x, s, r, pvs = build(a.idx, a.lin, a.presolve, a.sym)
    p = s.parameters
    p.random_seed = a.seed
    p.max_time_in_seconds = a.tlim
    p.num_search_workers = a.workers
    if a.seed_sym >= 0:
        p.randomize_search = True
    for k, v in json.loads(a.extra).items():
        setattr(p, k, v)
    st = s.Solve(m)
    dt = time.time() - t
    wall_end = time.time()
    names = {cp_model.OPTIMAL: 'OPTIMAL', cp_model.FEASIBLE: 'FEASIBLE',
             cp_model.INFEASIBLE: 'INFEASIBLE', cp_model.MODEL_INVALID: 'MODEL_INVALID',
             cp_model.UNKNOWN: 'UNKNOWN'}
    status = names.get(st, str(st))
    res = dict(idx=a.idx, k=r['k'], mask=r['mask'], pairs=r['pairs'], orbit_size=r['orbit_size'],
               status=status, dt=dt, wall_start=wall_start, wall_end=wall_end,
               branches=s.NumBranches(), conflicts=s.NumConflicts(), workers=a.workers,
               seed=a.seed, tlim=a.tlim, tlim_requested=a.reqtlim or a.tlim,
               lin=a.lin, presolve=a.presolve, sym=a.sym, extra=a.extra, tag=a.tag,
               solver='ortools 9.15.6755', python=sys.version.split()[0],
               deterministic_single_worker=(a.workers == 1), error=None)
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        sel = [j for j in range(372) if s.Value(x[j])]
        res['nsel'] = len(sel)
        res['pairs_true'] = [pvs[i] for i in range(12) if (r['mask'] >> i) & 1]
        json.dump(dict(idx=a.idx, k=r['k'], mask=r['mask'], pairs=r['pairs'], sel=sel,
                       pair_var_indices=pvs), open(os.path.join(outdir, 'solution.json'), 'w'), indent=1)
    tmp = os.path.join(outdir, 'result.json.tmp')
    json.dump(res, open(tmp, 'w'), indent=1)
    os.replace(tmp, os.path.join(outdir, 'result.json'))
    print('RESULT_JSON', json.dumps(res), flush=True)


if __name__ == '__main__':
    main()
