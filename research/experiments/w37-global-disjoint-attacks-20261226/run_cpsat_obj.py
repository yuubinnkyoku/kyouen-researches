"""CP-SAT global optimization over binary free-line selections x in {0,1}^300.
Objective F(x)=sum_p |load_p(x)-2| (or L2 / max), hint=Zfree.
Any solution with F=0 is a valid disjoint 2-cover. Best possible F<=16 beats global near-solution record."""
import sys, time, json, argparse
import geom
from ortools.sat.python import cp_model

ap = argparse.ArgumentParser()
ap.add_argument('--time', type=float, default=180.0)
ap.add_argument('--workers', type=int, default=6)
ap.add_argument('--tag', default='l1_hint')
ap.add_argument('--objective', default='l1', choices=['l1', 'l2', 'max', 'edit', 'none'])
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--no-hint', action='store_true')
args = ap.parse_args()

d, Zfree, U, E = geom.zfree_seed()
free = sorted(set(Zfree) | set(U))
zf = set(Zfree)
model = cp_model.CpModel()
x = [model.NewBoolVar('x_%d' % l) for l in free]
pos = {l: i for i, l in enumerate(free)}
plines = d['plines']
load = []
for p in range(400):
    ls = [pos[l] for l in plines[p] if l in pos]
    assert len(ls) == 6
    v = model.NewIntVar(0, 6, 'load_%d' % p)
    model.Add(v == sum(x[i] for i in ls))
    load.append(v)
dev = []
for p in range(400):
    if args.objective in ('l1', 'max', 'edit'):
        dv = model.NewIntVar(0, 6, 'dev_%d' % p)
        model.Add(dv >= load[p] - 2)
        model.Add(dv >= 2 - load[p])
        dev.append(dv)
    elif args.objective == 'l2':
        dv = model.NewIntVar(0, 16, 'dev_%d' % p)
        model.Add(dv >= (load[p] - 2) * (load[p] - 2))
        dev.append(dv)
if args.objective != 'none':
    if args.objective == 'max':
        mx = model.NewIntVar(0, 6, 'mx')
        for dv in dev:
            model.Add(mx >= dv)
        model.Minimize(mx)
    else:
        model.Minimize(sum(dev))
if not args.no_hint:
    for l in free:
        model.AddHint(x[pos[l]], 1 if l in zf else 0)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = args.time
solver.parameters.num_search_workers = args.workers
solver.parameters.random_seed = args.seed
solver.parameters.log_search_progress = True
best = {'obj': None, 'solution': None}
class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__()
        self.best = None
    def on_solution_callback(self):
        obj = int(self.ObjectiveValue())
        if self.best is None or obj < self.best:
            self.best = obj
            self._best_sol = [l for i, l in enumerate(free) if self.Value(x[i]) == 1]
            print('SOLUTION obj=%d time=%.2f' % (obj, self.WallTime()), flush=True)
            if obj == 0:
                self.StopSearch()
cb = CB()
t0 = time.time()
status = solver.Solve(model, cb)
dt = time.time() - t0
rec = dict(tag=args.tag, status=solver.StatusName(status), wall_s=round(dt, 2), objective=args.objective,
           workers=args.workers, best_obj=cb.best, best_bound=solver.BestObjectiveBound() if args.objective != 'none' else None,
           conflicts=int(solver.NumConflicts()), branches=int(solver.NumBranches()))
if cb.best is not None and hasattr(cb, '_best_sol'):
    Zp = cb._best_sol
    ok, checks = geom.check_cover(Zp)
    rec['verify_ok'] = ok; rec['verify'] = checks; rec['solution'] = Zp
    rec['edits_from_Zfree'] = len(set(Zp) ^ zf)
    ld = geom.loads(Zp)
    rec['load_hist'] = {int(k): int(v) for k, v in zip(*__import__('numpy').unique(ld, return_counts=True))}
    if ok:
        json.dump(dict(rec, source='cpsat_obj'), open('CANDIDATE.json', 'w'), indent=1)
        print('CANDIDATE FOUND', flush=True)
print('RESULT', json.dumps(rec), flush=True)
json.dump(rec, open('cpsat_%s.json' % args.tag, 'w'), indent=1)
