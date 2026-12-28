"""CP-SAT exact enumeration of fixed-P completions, single worker, hint from a known model.

Usage: python cpsat_enum.py --idx 57 --tlim 60 [--out result.json]
       python cpsat_enum.py --idx 0 --mask 0 ...
Every completion is checked against the independent incidence model and deduplicated by mask.
"""
import os, sys, time, json, argparse, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model import load_instance, read_census_table, load_known_masks
from ortools.sat.python import cp_model

def known_hints(I, masks=None):
    """Map pair-subset bitmask -> list of selected var sets from tracked known masks."""
    if masks is None:
        masks = load_known_masks()
    pvs = I['pair_vars']; cand = I['cand']; vp = I['vp']; dem = I['dem']
    hint = {}
    freq = collections.Counter()
    sel_cache = {}
    for lab, full in masks:
        sel = [j for j in range(372) if (full >> cand[j]) & 1]
        pm = 0
        for i, j in enumerate(pvs):
            if j in sel or ((full >> cand[j]) & 1):
                pm |= 1 << i
        freq[pm] += 1
        if pm not in hint:
            # validate model
            loads = [0] * 400
            for j in sel:
                for p in vp[j]:
                    loads[p] += 1
            assert all(loads[p] == dem[p] for p in range(400)), lab
            assert len(sel) == 96, (lab, len(sel))
            hint[pm] = sel
    return hint, freq

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--idx', type=int, required=True)
    ap.add_argument('--tlim', type=float, default=60.0)
    ap.add_argument('--out', default='')
    ap.add_argument('--no-hint', action='store_true')
    ap.add_argument('--workers', type=int, default=1)
    args = ap.parse_args()
    I = load_instance(); rows = read_census_table()
    row = rows[args.idx]
    pvs = I['pair_vars']; vp = I['vp']; dem = I['dem']
    rep_mask = row['rep_mask']
    t0 = time.time()
    hint, freq = known_hints(I)
    print('loaded known masks/frequencies in %.2fs; distinct pair subsets=%d total=%d' % (time.time()-t0, len(freq), sum(freq.values())), flush=True)
    assert rep_mask in freq, 'no known model for fixed P'
    hint_sel = hint[rep_mask]
    print('idx', args.idx, 'k', row['k'], 'rep_pairs', row['rep_pairs'], 'mask', rep_mask, 'expected known count', row['count'], flush=True)
    model = cp_model.CpModel()
    x = [model.NewBoolVar('x%d' % j) for j in range(372)]
    inc = I['inc']
    for p in range(400):
        if dem[p] == 0:
            assert not inc[p]
            continue
        model.Add(sum(x[j] for j in inc[p]) == int(dem[p]))
    for i, j in enumerate(pvs):
        model.Add(x[j] == ((rep_mask >> i) & 1))
    if not args.no_hint:
        hset = set(hint_sel)
        for j in range(372):
            model.AddHint(x[j], 1 if j in hset else 0)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = args.tlim
    solver.parameters.num_search_workers = args.workers
    solver.parameters.enumerate_all_solutions = True
    # deterministic single-thread search
    solver.parameters.random_seed = 1
    solver.parameters.log_search_progress = False
    counter = {'n': 0, 'bad': 0, 'dups': 0}
    seen = set()
    def on_solution(cb_callback):
        sel_mask = 0
        loads = [0] * 400
        sel = []
        for j in range(372):
            if cb_callback.Value(x[j]):
                sel.append(j)
                for p in vp[j]:
                    loads[p] += 1
                sel_mask |= 1 << j
        if sel_mask in seen:
            counter['dups'] += 1
        else:
            seen.add(sel_mask)
            counter['n'] += 1
        if len(sel) != 96 or any(loads[p] != dem[p] for p in range(400)):
            counter['bad'] += 1
        # check pair vars fixed consistent
    class CB(cp_model.CpSolverSolutionCallback):
        def on_solution_callback(self):
            on_solution(self)
    t1 = time.time()
    status = solver.Solve(model, CB())
    dt = time.time() - t1
    names = {cp_model.OPTIMAL: 'OPTIMAL', cp_model.FEASIBLE: 'FEASIBLE', cp_model.INFEASIBLE: 'INFEASIBLE',
             cp_model.MODEL_INVALID: 'MODEL_INVALID', cp_model.UNKNOWN: 'UNKNOWN'}
    res = dict(idx=args.idx, k=row['k'], rep_mask=rep_mask, rep_pairs=list(row['rep_pairs']),
               expected_census=row['count'], count=counter['n'], unique=counter['n'],
               bad=counter['bad'], dups=counter['dups'], status=names.get(status, status),
               complete=(status == cp_model.OPTIMAL and counter['bad'] == 0 and counter['dups'] == 0),
               wall=dt, tlim=args.tlim, workers=args.workers,
               branches=solver.NumBranches(), conflicts=solver.NumConflicts(),
               hint_known_freq=freq[rep_mask])
    print(json.dumps(res), flush=True)
    if args.out:
        json.dump(res, open(args.out, 'w'), indent=1)

if __name__ == '__main__':
    main()
