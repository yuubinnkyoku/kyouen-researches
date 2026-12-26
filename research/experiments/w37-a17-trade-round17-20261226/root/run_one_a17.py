import sys, json, time
from pathlib import Path
sys.path.insert(0, 'research/experiments/w37-quotient-exact-20261206')
sys.path.insert(0, 'research/experiments/w37-trade-small-round16-20261226')
import common
from ortools.sat.python import cp_model
n2 = int(sys.argv[1]); rp = [int(sys.argv[2]), int(sys.argv[3])]; timeout = float(sys.argv[4]); workers = int(sys.argv[5]); out = Path(sys.argv[6])
pts, lines, through, pop = common.get_geom()
m = cp_model.CpModel()
P = [m.NewBoolVar(f'P{l}') for l in range(400)]
N = [m.NewBoolVar(f'N{l}') for l in range(400)]
m.Add(sum(P) == 17); m.Add(sum(N) == 17)
for l in range(400):
    m.Add(P[l] + N[l] <= 1)
m.Add(P[0] == 1); m.Add(P[1] == 1); m.Add(N[rp[0]] == 1); m.Add(N[rp[1]] == 1)
z = []
for p in range(400):
    kp = m.NewIntVar(0, 2, f'k{p}'); kn = m.NewIntVar(0, 2, f'kn{p}'); zp = m.NewBoolVar(f'z{p}')
    m.Add(kp == sum(P[l] for l in through[p])); m.Add(kn == sum(N[l] for l in through[p])); m.Add(kp == kn)
    m.Add(kp <= 1 + zp); m.Add(kp >= 2 * zp); z.append(zp)
m.Add(sum(z) == n2)
solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = timeout; solver.parameters.num_search_workers = workers; solver.parameters.random_seed = 2026122617
t = time.time(); st = solver.Solve(m)
rec = {'rep': rp, 'n2': n2, 'status': solver.StatusName(st), 'wall': round(solver.WallTime(), 2), 'conflicts': solver.NumConflicts(), 'branches': solver.NumBranches(), 'workers': workers, 'timeout': timeout}
if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
    A = [l for l in range(400) if solver.Value(P[l])]; R = [l for l in range(400) if solver.Value(N[l])]
    ok = common.verify(A, R, lines); rec.update(A=A, R=R, verify=ok)
    print('FOUND A17!!!', rec, flush=True)
    json.dump(rec, open(out.with_name(out.stem + '_FOUND.json'), 'w'), indent=1)
out.write_text(json.dumps(rec, indent=1) + '\n')
print('RESULT', rec, flush=True)
