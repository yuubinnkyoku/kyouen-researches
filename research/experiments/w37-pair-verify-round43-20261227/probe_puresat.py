"""Test CP-SAT pure-SAT clause model + output_drat_proof -> external drat-trim."""
import sys, os, time, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import incidence, load_orbits, R40
from ortools.sat.python import cp_model
idx = int(sys.argv[1]); tlim = float(sys.argv[2]); wdir = sys.argv[3]
os.makedirs(wdir, exist_ok=True); os.chdir(wdir)
ORB = load_orbits(); A = incidence(); pv = A['pv']; r = ORB[idx]
with open(os.path.join(R40, 'residual.cnf')) as f:
    next(f); clauses = [list(map(int, ln.split()[:-1])) for ln in f if ln.strip()]
m = cp_model.CpModel()
x = [m.NewBoolVar(f'x{j+1}') for j in range(372)]
for cl in clauses:
    m.AddBoolOr([x[v - 1] if v > 0 else x[-v - 1].Not() for v in cl])
for i, j in enumerate(pv):
    if (r['mask'] >> i) & 1: m.AddBoolOr([x[j]])
    else: m.AddBoolOr([x[j].Not()])
s = cp_model.CpSolver()
s.parameters.num_search_workers = 1
s.parameters.cp_model_presolve = False
s.parameters.linearization_level = 0
s.parameters.symmetry_level = 0
s.parameters.max_time_in_seconds = tlim
s.parameters.output_drat_proof = True
s.parameters.log_search_progress = False
t = time.time(); st = s.Solve(m); dt = time.time() - t
print('idx', idx, 'status', s.StatusName(st), 'time', round(dt, 3), 'branches', s.NumBranches(), 'conflicts', s.NumConflicts(), flush=True)
files = os.listdir(wdir); print('files', files, flush=True)
if s.StatusName(st) == 'INFEASIBLE':
    # rebuild fixed cnf for external checking
    sys.path.insert(0, HERE)
    from build_fixed_cnf import write_fixed
    cnf = os.path.join(wdir, 'fixed.cnf'); write_fixed(r['mask'], cnf)
    exe = os.path.join(HERE, 'drat-trim.exe')
    t2 = time.time()
    cp = subprocess.run([exe, cnf, os.path.join(wdir, 'drat.txt')], capture_output=True, text=True)
    print('drat exit', cp.returncode, 'time', round(time.time() - t2, 3))
    print('\n'.join(cp.stdout.splitlines()[-10:]))
    print('drat size', os.path.getsize(os.path.join(wdir, 'drat.txt')))
