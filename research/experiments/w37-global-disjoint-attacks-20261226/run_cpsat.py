"""OR-Tools CP-SAT direct feasibility for 2-cover disjoint from Y0.
300 free-line BoolVars, each point sum == 2. Hint from Zfree."""
import sys, time, json, argparse
import geom
from ortools.sat.python import cp_model

ap = argparse.ArgumentParser()
ap.add_argument('--time', type=float, default=180.0)
ap.add_argument('--workers', type=int, default=8)
ap.add_argument('--tag', default='hint_default')
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--no-hint', action='store_true')
ap.add_argument('--objective', default='none', choices=['none', 'edit', 'random'])
ap.add_argument('--random-seed', type=int, default=1)
args = ap.parse_args()

d, Zfree, U, E = geom.zfree_seed()
free = sorted(set(Zfree) | set(U))
zf = set(Zfree)
model = cp_model.CpModel()
x = {l: model.NewBoolVar('x_%d' % l) for l in free}
plines = d['plines']
for p in range(400):
    ls = [l for l in plines[p] if l in x]
    assert len(ls) == 6
    model.Add(sum(x[l] for l in ls) == 2)
if not args.no_hint:
    for l in free:
        model.AddHint(x[l], 1 if l in zf else 0)
if args.objective == 'edit':
    model.Minimize(sum(x[l] for l in U) + sum(1 - x[l] for l in Zfree))
elif args.objective == 'random':
    import random
    rng = random.Random(args.random_seed)
    model.Minimize(sum(x[l] * rng.randint(1, 1000) for l in free))

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = args.time
solver.parameters.num_search_workers = args.workers
solver.parameters.random_seed = args.seed
solver.parameters.log_search_progress = True
# keep logs modest
solver.parameters.log_to_stdout = True
t0 = time.time()
status = solver.Solve(model)
dt = time.time() - t0
rec = dict(tag=args.tag, status=solver.StatusName(status), wall_s=round(dt, 2),
           workers=args.workers, objective=args.objective,
           conflicts=int(solver.NumConflicts()), branches=int(solver.NumBranches()),
           hint=not args.no_hint)
print('RESULT', json.dumps(rec), flush=True)
if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    Zp = sorted(l for l in free if solver.Value(x[l]) == 1)
    ok, checks = geom.check_cover(Zp)
    rec['verify_ok'] = ok; rec['verify'] = checks
    rec['solution'] = Zp
    rec['edits_from_Zfree'] = len(set(Zp) ^ zf)
    if ok:
        json.dump(rec, open('CANDIDATE.json', 'w'), indent=1)
        print('CANDIDATE FOUND saved', flush=True)
json.dump(rec, open('cpsat_%s.json' % args.tag, 'w'), indent=1)
