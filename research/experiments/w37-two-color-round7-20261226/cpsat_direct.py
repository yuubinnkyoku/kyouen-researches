"""Direct OR-Tools CP-SAT for a disjoint pair X,Y of W(3,7) line-side 2-covers.

800 BoolVars x_l,y_l; for each point p sum_{l ni p} x_l == 2 and sum y_l == 2;
for each line x_l + y_l <= 1.  Redundant cardinalities sum x = sum y = 100.
Symmetry: x_0 == 1.  This is valid for EXISTENCE because any disjoint pair selects
some line l, and the symplectic group Sp(4,7) is transitive on the 400 isotropic
lines; mapping l to line 0 and swapping colours if needed puts line 0 in X.
(We separately check line-transitivity computationally in check_transitive.py.)
Also optional restriction y0 to run the 'disjoint from fixed Y0' subclass: pass --fix-y0.
"""
import os, sys, time, json, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geom
from ortools.sat.python import cp_model

ap = argparse.ArgumentParser()
ap.add_argument('--time', type=float, default=300.0)
ap.add_argument('--workers', type=int, default=10)
ap.add_argument('--seed', type=int, default=1)
ap.add_argument('--tag', default='direct')
ap.add_argument('--fix-x0', type=int, default=1)
ap.add_argument('--no-colour-fix', action='store_true', help='do not fix x0=1; run full model (no automorphism/colour symmetry break)')
ap.add_argument('--log', default=None)
args = ap.parse_args()
OUT = os.path.join(HERE, 'output')
os.makedirs(OUT, exist_ok=True)

_, lines, y0, A = geom.incidence()
plines = [list(map(int, __import__('numpy').flatnonzero(A[p]))) for p in range(400)]
assert all(len(pl) == 8 for pl in plines)
model = cp_model.CpModel()
x = [model.NewBoolVar('x_%d' % l) for l in range(400)]
y = [model.NewBoolVar('y_%d' % l) for l in range(400)]
for p in range(400):
    model.Add(sum(x[l] for l in plines[p]) == 2)
    model.Add(sum(y[l] for l in plines[p]) == 2)
for l in range(400):
    model.Add(x[l] + y[l] <= 1)
# implied by the point equalities (sum_p load_C(p)=8|C|), added as redundant constraints
model.Add(sum(x) == 100)
model.Add(sum(y) == 100)
if not args.no_colour_fix and args.fix_x0:
    model.Add(x[0] == 1)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = args.time
solver.parameters.num_search_workers = args.workers
solver.parameters.random_seed = args.seed
solver.parameters.log_search_progress = True
logpath = args.log or os.path.join(OUT, 'cpsat_%s_%s.log' % (args.tag, time.strftime('%H%M%S')))
solver.parameters.log_to_stdout = True
# capture log while also teeing to file
import contextlib
t0 = time.time()
rec = dict(tag=args.tag, time_limit=args.time, workers=args.workers, seed=args.seed,
           symmetry='x0=1' if (not args.no_colour_fix and args.fix_x0) else 'none', start=time.strftime('%Y-%m-%d %H:%M:%S'))
with open(logpath, 'w') as lf:
    class Tee:
        def write(self, s):
            sys.__stdout__.write(s); lf.write(s)
        def flush(self):
            sys.__stdout__.flush(); lf.flush()
    with contextlib.redirect_stdout(Tee()):
        print('MODEL', json.dumps(rec), flush=True)
        status = solver.Solve(model)
        dt = time.time() - t0
        rec.update(status=solver.StatusName(status), wall_s=round(dt, 3),
                   conflicts=int(solver.NumConflicts()), branches=int(solver.NumBranches()),
                   log=logpath)
        print('RESULT', json.dumps(rec), flush=True)
        if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            X = sorted(l for l in range(400) if solver.Value(x[l]) == 1)
            Y = sorted(l for l in range(400) if solver.Value(y[l]) == 1)
            ok, checks = geom.check_state(lines, X, Y, verbose=True)
            rec['verify_ok'] = bool(ok); rec['verify'] = checks
            rec['X'] = X; rec['Y'] = Y
            rec['profile_X'] = geom.profile_name(geom.profile(lines, X)); rec['profile_Y'] = geom.profile_name(geom.profile(lines, Y))
            rec['overlap_Y0_X'] = len(set(X) & set(y0)); rec['overlap_Y0_Y'] = len(set(Y) & set(y0))
            rec['sha_X'] = geom.sha(X); rec['sha_Y'] = geom.sha(Y)
            cand = os.path.join(HERE, 'CANDIDATES.jsonl')
            with open(cand, 'a') as cf:
                cf.write(json.dumps(dict(kind='disjoint_pair_cpsat', **rec)) + '\n')
            print('CANDIDATE', json.dumps({k: v for k, v in rec.items() if k not in ('X', 'Y', 'verify')}), flush=True)
json.dump(rec, open(os.path.join(OUT, 'cpsat_%s_%s.json' % (args.tag, time.strftime('%H%M%S'))), 'w'), indent=1)
print('FINAL', json.dumps({k: v for k, v in rec.items() if k not in ('X', 'Y', 'verify')}), flush=True)
