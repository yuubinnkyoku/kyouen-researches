"""Round48 own modest CP-SAT check: enh2 + r47new + 6 new refined degree-8
sub-block identities (validated on all 37,296 census masks zero failures).
Usage: run_refined.py idx mm tlim [workers=1] [seed=1] [tag]
"""
import sys, os, json, time
from ortools.sat.python import cp_model
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as B

V = json.load(open(os.path.join(HERE, 'newcuts_validation.json')))
RC = json.load(open(os.path.join(HERE, 'refined_cuts_validation.json')))
O6A = sorted(pr for pr in B.O6 if pr[0] < 6); O6B = sorted(pr for pr in B.O6 if pr[0] >= 6)
EoA_pairs = sorted(tuple(x) for x in V['EoA_pairs']); EoB_pairs = sorted(tuple(x) for x in V['EoB_pairs'])
Z_SA = list(V['Z_SA_lines']); Z_SB = [j for j in B.ZVars if j not in set(Z_SA)]

def build(P, fix_mm):
    P = list(P); k = len(set(P))
    model, x, info = B.build(P, cuts='enh2', fix_mm=fix_mm)
    E = info['E']; E0A = info['e0A']; E0B = info['e0B']
    a = model.NewIntVar(0, 6, 'e0A_half'); b = model.NewIntVar(0, 6, 'e0B_half')
    model.Add(E0A == 2 * a); model.Add(E0B == 2 * b); model.Add(a + b == 6)
    EoA = model.NewIntVar(0, 36, 'EoA'); EoB = model.NewIntVar(0, 36, 'EoB')
    model.Add(EoA == sum(E[pr] for pr in EoA_pairs)); model.Add(EoB == sum(E[pr] for pr in EoB_pairs))
    eoA2 = model.NewIntVar(0, 18, 'EoA_half'); eoB2 = model.NewIntVar(0, 18, 'EoB_half')
    model.Add(EoA == 2 * eoA2); model.Add(EoB == 2 * eoB2)
    zA = model.NewIntVar(0, 36, 'zA'); zB = model.NewIntVar(0, 36, 'zB')
    model.Add(zA == sum(x[j] for j in Z_SA)); model.Add(zB == sum(x[j] for j in Z_SB))
    model.Add(2 * E0A + EoB + 2 * zA == 48 + 2 * k)
    model.Add(2 * E0B + EoA + 2 * zB == 48 + 2 * k)
    info.update(EoA=EoA, EoB=EoB, zA=zA, zB=zB)
    # new refined identities
    ncut = 0
    for cut in RC['cutsA'] + RC['cutsB']:
        pr = tuple(cut['pr'])
        blk = B.A if cut['block'] == 'A' else B.B
        others = set(blk) - set(pr)
        lhs = 4 * E[pr]
        lhs = lhs + 2 * sum(x[j] for js in cut['EoBact'].values() for j in js)
        lhs = lhs + 2 * sum(x[j] for j in cut['H']) + 2 * sum(x[j] for j in cut['Z'])
        rhs = 40 + 2 * len(set(P) & others)
        model.Add(lhs == rhs); ncut += 1
    info.update(ncut=ncut)
    return model, x, info

if __name__ == '__main__':
    idx = int(sys.argv[1]); mm = int(sys.argv[2]); tlim = float(sys.argv[3])
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    tag = sys.argv[6] if len(sys.argv) > 6 else 'r48deep_idx%d_MM%d_s%d' % (idx, mm, seed)
    P = B.TARGETS[idx]
    t0 = time.time(); model, x, info = build(P, mm); build_dt = time.time() - t0
    solver = B.make_solver(tlim, workers=workers, seed=seed, lin=1, presolve=True)
    tb = time.time(); st = solver.Solve(model); solve_dt = time.time() - tb
    name = solver.StatusName(st)
    out = dict(tag=tag, idx=idx, P=P, fix_mm=mm, cuts='enh2+r47new+r48deep6', tlim=tlim, workers=workers, seed=seed,
               status=name, dt=round(time.time() - t0, 2), build_dt=round(build_dt, 2), solve_dt=round(solve_dt, 2),
               wall_time=float(solver.WallTime()), branches=int(solver.NumBranches()), conflicts=int(solver.NumConflicts()),
               ncut=info['ncut'])
    if st in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        sel = [j for j in range(372) if solver.Value(x[j])]
        loads = [0] * 400
        for j in sel:
            for p in B.lines[B.cand[j]]: loads[p] += 1
        out['valid_residual'] = all(loads[p] == B.dem[p] for p in range(400))
        out['sel'] = sel
        out['vals'] = {k: int(solver.Value(info[k])) for k in ('e0A', 'e0B', 'EoA', 'EoB', 'zA', 'zB', 'EA', 'EB', 'MMs')}
    with open(os.path.join(HERE, tag + '.json'), 'w') as f: json.dump(out, f, indent=1)
    print(json.dumps(out), flush=True)
