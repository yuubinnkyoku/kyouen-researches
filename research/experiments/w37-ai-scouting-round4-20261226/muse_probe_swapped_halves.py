"""Scout probe: non-invariant 2-cover halves swapped by an involution g.

Find H (100 lines, each point load2) such that H and g(H) are disjoint.
Then C=H union g(H) is a g-invariant m4 cover split into two swapped 2-covers.
For an involution, this is equivalent to H avoiding all g-fixed lines and
containing at most one line from each g-line-pair.
"""
import os, sys, json, time, itertools, multiprocessing as mp
from collections import Counter
import numpy as np

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
geo = wplane.build(7)
pts = geo['pts']; geom_lines = geo['iso_lines']
point_idx = {tuple(p): i for i, p in enumerate(pts)}
pair_to_line = {}
for li, L in enumerate(geom_lines):
    for a, b in itertools.combinations(L, 2):
        pair_to_line[(a, b)] = li
inv7 = [0, 1, 4, 5, 2, 3, 6]

def canonical(v):
    v = [int(x) % 7 for x in v]
    for x in v:
        if x:
            ip = inv7[x]
            return tuple((x * ip) % 7 for x in v)
    raise ValueError('zero')

def image_line(M, li):
    u, v = geom_lines[li][0], geom_lines[li][1]
    iu = point_idx[canonical(np.array(M, dtype=int) @ np.array(pts[u], dtype=int))]
    iv = point_idx[canonical(np.array(M, dtype=int) @ np.array(pts[v], dtype=int))]
    return pair_to_line[(min(iu, iv), max(iu, iv))]

def line_orbits(M):
    seen = set(); fixed = []; pairs = []
    for li in range(400):
        if li in seen:
            continue
        im = image_line(M, li)
        seen.add(li); seen.add(im)
        if im == li:
            fixed.append(li)
        else:
            pairs.append(tuple(sorted((li, im))))
    return fixed, sorted(set(pairs))

MATS = {
    'B_pseudo': [[0, 0, 6, 0], [0, 0, 0, 6], [1, 0, 0, 0], [0, 1, 0, 0]],
    'C_outer': [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 6, 0], [0, 0, 0, 6]],
}

def clauses_for(M):
    fixed, pairs = line_orbits(M)
    fixed_set = set(fixed)
    free_lines = [l for l in range(400) if l not in fixed_set]
    idx = {l: i + 1 for i, l in enumerate(free_lines)}  # DIMACS var ids
    clauses = []
    # at most one line from each g-pair
    for a, b in pairs:
        clauses.append([-idx[a], -idx[b]])
    # exactly 2 selected lines through every point, among nonfixed lines
    for p in range(400):
        lits = [idx[l] for l in range(400) if l not in fixed_set and p in geom_lines[l]]
        n = len(lits)
        if n < 2:
            clauses.append([])  # UNSAT
            continue
        # at most 2: every triple has a negative literal
        for triple in itertools.combinations(lits, 3):
            clauses.append([-x for x in triple])
        # at least 2: for each omitted literal, at least one of the other n-1 is true
        for omit in range(n):
            clauses.append([lits[j] for j in range(n) if j != omit])
    return fixed, pairs, free_lines, idx, clauses

def solve_worker(conn, clauses, timeout_s):
    from pysat.solvers import Solver
    t0 = time.time()
    with Solver(name='cadical195', bootstrap_with=clauses) as solver:
        sat = solver.solve()
        model = solver.get_model() if sat else None
    conn.send({'sat': bool(sat), 'model': model, 'seconds': time.time() - t0})
    conn.close()

def run(name, timeout_s):
    M = MATS[name]
    fixed, pairs, free_lines, idx, clauses = clauses_for(M)
    print(f'[{name}] fixed lines={len(fixed)} pairs={len(pairs)} free_lines={len(free_lines)} vars={len(free_lines)} clauses={len(clauses)}', flush=True)
    parent, child = mp.Pipe()
    proc = mp.Process(target=solve_worker, args=(child, clauses, timeout_s))
    t0 = time.time(); proc.start()
    proc.join(timeout_s + 5)
    if proc.is_alive():
        proc.terminate(); proc.join()
        print(f'[{name}] TIMEOUT after {time.time()-t0:.1f}s', flush=True)
        return None
    if parent.poll():
        res = parent.recv()
        print(f'[{name}] solver sat={res["sat"]} time={res["seconds"]:.2f}s', flush=True)
    else:
        print(f'[{name}] no result exit={proc.exitcode}', flush=True)
        return None
    if res['sat']:
        model = res['model']
        H = set(free_lines[i] for i in range(len(free_lines)) if model[i] > 0)
        A = np.zeros((400, 400), dtype=np.int8)
        for l in range(400):
            for p in geom_lines[l]:
                A[p, l] = 1
        loads = A[:, sorted(H)].sum(axis=1)
        gH = set(image_line(M, l) for l in H)
        print(f'[{name}] H size={len(H)} load hist={dict(sorted(Counter(loads.tolist()).items()))} |H & gH|={len(H & gH)} | g-fixed in H={len(H & set(fixed))}', flush=True)
        C = H | gH
        print(f'[{name}] C=H|gH size={len(C)} load hist={dict(sorted(Counter(A[:, sorted(C)].sum(axis=1).tolist()).items()))}', flush=True)
        Y0 = set(int(x) for x in json.load(open(os.path.join(ROOT, 'research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json')))['solution'])
        print(f'[{name}] Y0 overlap H={len(H & Y0)} gH={len(gH & Y0)} C={len(C & Y0)}', flush=True)
        json.dump({'name': name, 'H': sorted(H), 'gH': sorted(gH), 'C': sorted(C), 'fixed': fixed, 'pairs': pairs}, open(os.path.join(ROOT, f'scratch/opencode-round4-muse/swapped_{name}.json'), 'w'))
        return res
    return res

if __name__ == '__main__':
    for name in ['B_pseudo', 'C_outer']:
        run(name, 90)
