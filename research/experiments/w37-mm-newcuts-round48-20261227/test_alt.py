"""Diagnostic: compare auxiliary-IntVar r47new encoding vs linear-expression encoding."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import base_model as B
import newcuts_model as N
from ortools.sat.python import cp_model


def build_alt(P, fix_mm=None):
    P = list(P); k = len(set(P))
    model, x, info = B.build(P, cuts='enh2', fix_mm=fix_mm)
    E = info['E']; E0A = info['e0A']; E0B = info['e0B']
    a = model.NewIntVar(0, 6, 'e0A_half')
    model.Add(E0A == 2 * a)
    model.Add(E0B == 12 - 2 * a)
    EoA = sum(E[pr] for pr in N.EoA_pairs)
    EoB = sum(E[pr] for pr in N.EoB_pairs)
    zA = sum(x[j] for j in N.Z_SA)
    zB = sum(x[j] for j in N.Z_SB)
    model.Add(2 * E0A + EoB + 2 * zA == 48 + 2 * k)
    model.Add(2 * E0B + EoA + 2 * zB == 48 + 2 * k)
    return model, x, info


if __name__ == '__main__':
    trials = [(3, 0, 5419, 131), (15, 1, 7525, 182), (3, 18, 13342, 709)]
    for idx, mm, pb, pc in trials:
        P = B.TARGETS[idx]
        model, x, info = build_alt(P, fix_mm=mm)
        solver = B.make_solver(180.0, 1, 1, 1, True)
        t0 = time.time(); st = solver.Solve(model); dt = time.time() - t0
        print(f'alt idx={idx} MM={mm} status={solver.StatusName(st)} time={dt:.3f}s branches={solver.NumBranches()} conflicts={solver.NumConflicts()} prior_enh2={pb}/{pc}', flush=True)
