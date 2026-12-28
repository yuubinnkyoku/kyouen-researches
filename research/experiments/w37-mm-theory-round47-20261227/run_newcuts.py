"""Own modest CP-SAT test with round47 new cuts on a stubborn fixed-MM case."""
import sys, os, json, time
from ortools.sat.python import cp_model
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as M
V = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
EoA_pairs = [tuple(x) for x in V['EoA_pairs']]; EoB_pairs = [tuple(x) for x in V['EoB_pairs']]
O6A = sorted(pr for pr in M.O6 if pr[0] < 6); O6B = sorted(pr for pr in M.O6 if pr[0] >= 6)
Z_SA = V['Z_SA_lines']; Z_SB = [j for j in M.ZVars if j not in set(Z_SA)]

def build_new(P, fix_mm):
    model, x, info = M.build(P, cuts='enh2', fix_mm=fix_mm)
    E = info['E']; k = len(set(P))
    E0A = info['e0A']; E0B = info['e0B']
    a = model.NewIntVar(0, 6, 'e0A_half'); b = model.NewIntVar(0, 6, 'e0B_half')
    model.Add(E0A == 2 * a); model.Add(E0B == 2 * b); model.Add(a + b == 6)
    EoA = model.NewIntVar(0, 24, 'EoA'); EoB = model.NewIntVar(0, 24, 'EoB')
    model.Add(EoA == sum(E[pr] for pr in EoA_pairs))
    model.Add(EoB == sum(E[pr] for pr in EoB_pairs))
    zA = model.NewIntVar(0, 36, 'zA'); zB = model.NewIntVar(0, 36, 'zB')
    model.Add(zA == sum(x[j] for j in Z_SA)); model.Add(zB == sum(x[j] for j in Z_SB))
    model.Add(2 * E0A + EoB + 2 * zA == 48 + 2 * k)
    model.Add(2 * E0B + EoA + 2 * zB == 48 + 2 * k)
    info.update(EoA=EoA, EoB=EoB, zA=zA, zB=zB)
    return model, x, info

if __name__ == '__main__':
    idx = int(sys.argv[1]); mm = int(sys.argv[2]); tlim = float(sys.argv[3]); workers = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    P = M.TARGETS[idx]
    t0 = time.time(); model, x, info = build_new(P, mm)
    solver = M.make_solver(tlim, workers=workers, seed=seed, lin=1, presolve=True)
    st = solver.Solve(model); dt = time.time() - t0; name = solver.StatusName(st)
    out = dict(idx=idx, P=P, fix_mm=mm, cuts='enh2+r47new', status=name, dt=dt, branches=solver.NumBranches(), conflicts=solver.NumConflicts(), tlim=tlim, workers=workers, seed=seed)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sel = [j for j in range(372) if solver.Value(x[j])]
        loads = [0] * 400
        for j in sel:
            for p in M.lines[M.cand[j]]: loads[p] += 1
        out['valid'] = all(loads[p] == M.dem[p] for p in range(400)); out['nsel'] = len(sel)
        out['sel'] = sel
        out['values'] = {k: solver.Value(v) for k, v in info.items() if k in ('E0A', 'E0B', 'EoA', 'EoB', 'zA', 'zB', 'Z')}
    print(json.dumps(out))
    json.dump(out, open(os.path.join(HERE, 'result_r47new_idx%d_MM%d_s%d.json' % (idx, mm, seed)), 'w'), indent=1)
