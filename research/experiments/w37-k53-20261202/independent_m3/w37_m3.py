"""Independent attack on the 3-ovoid problem for W(3,7).

Board: research/experiments/tau-q7-and-w35-census-20261202/w37_board.txt
Spread: .../independent_q7_machinery/spread_w37.txt

A 3-ovoid of W(3,7) is S subset of the 400 points with |S n L| = 3 for every line L.
|S| = 3 * (q^2+1) = 3*50 = 150.

Spread formulation: fix a spread (50 pairwise disjoint lines covering all points).
Every spread line is a line, so S must meet each spread class in exactly 3 points.
Conversely, if a choice of one 3-subset per class satisfies |S n L| = 3 for all 350
non-spread lines, then S is a 3-ovoid.

So: 50 variables with domain C(8,3)=56 values, 350 exact-3 constraints.

Modes:
  verify            : validate board + spread + machinery invariants
  sa                : vectorised tabu / simulated annealing on sum_L |dev_L|
  ilp               : scipy.optimize.milp (HiGHS) on the point formulation
  ilpspread         : HiGHS on the class/triple formulation
  check <file>      : full verification of a candidate witness against all 400 lines
"""
import json
import os
import sys
import itertools

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202", "w37_board.txt")
SPREAD = os.path.join(HERE, "..", "..", "tau-q7-and-w35-census-20261202",
                      "independent_q7_machinery", "spread_w37.txt")

N = 400          # points
NL = 400         # lines
K = 8            # points per line
M = int(os.environ.get("M_OVOID", "3"))   # target multiplicity (m of the m-ovoid)
NSUB = 56 if M == 3 else None
NSUB = __import__("math").comb(8, M)


# ---------------------------------------------------------------- loading
def load_board(path=BOARD):
    with open(path) as f:
        toks = f.read().split()
    assert toks[0] == "400" and toks[1] == "400", toks[:2]
    vals = list(map(int, toks[2:]))
    assert len(vals) == NL * K, (len(vals), NL * K)
    lines = [tuple(vals[i * K:(i + 1) * K]) for i in range(NL)]
    return lines


def load_spread(lines, path=SPREAD):
    with open(path) as f:
        idx = [int(x) for x in f.read().split()]
    assert len(idx) == 50, len(idx)
    classes = [lines[i] for i in idx]
    return idx, classes


def point_lines(lines):
    pl = [[] for _ in range(N)]
    for li, L in enumerate(lines):
        for p in L:
            pl[p].append(li)
    return pl


def check_machinery(lines, classes):
    """Hard invariants; anything false here invalidates every downstream claim."""
    pl = point_lines(lines)
    assert all(len(L) == K for L in lines)
    assert all(len(s) == len(set(s)) for s in lines)
    assert all(len(x) == 8 for x in pl), [len(x) for x in pl]
    # every pair of points on exactly one line  -> srg / GQ
    pair = np.zeros((N, N), dtype=np.int8)
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            pair[a, b] += 1
    assert pair.max() == 1 and pair.min() == 0  # off-diagonal exactly 1
    # spread: 50 disjoint lines covering all 400 points
    seen = np.zeros(N, dtype=np.int8)
    for C in classes:
        for p in C:
            seen[p] += 1
    assert seen.min() == 1 and seen.max() == 1
    # spread lines are pairwise disjoint as sets of points
    sets = [frozenset(C) for C in classes]
    for a, b in itertools.combinations(range(50), 2):
        assert not (sets[a] & sets[b])
    # each non-spread line meets 8 distinct classes in exactly 1 point each
    cid = np.full(N, -1, dtype=np.int8)
    for i, C in enumerate(classes):
        for p in C:
            cid[p] = i
    spread_line_ids = set()
    for i, C in enumerate(classes):
        for li, L in enumerate(lines):
            if frozenset(L) == frozenset(C):
                spread_line_ids.add(li)
    assert len(spread_line_ids) == 50, len(spread_line_ids)
    nonspread = [li for li in range(NL) if li not in spread_line_ids]
    assert len(nonspread) == 350
    for li in nonspread:
        assert len(set(cid[p] for p in lines[li])) == 8
    return pl, cid, sorted(spread_line_ids), nonspread


# ---------------------------------------------------------------- CSP arrays
def build_csp(lines, classes, cid, nonspread):
    """Ci[i] : int8 (NSUB, 350) incidence of candidate m-subset c of class i on non-spread lines."""
    triples = np.array(list(itertools.combinations(range(8), M)), dtype=np.int8)
    assert triples.shape == (NSUB, M)
    cpos = np.zeros(N, dtype=np.int8)   # position of a point INSIDE its spread class
    for i, C in enumerate(classes):
        for j, p in enumerate(C):
            cpos[p] = j
    Ci = np.zeros((50, NSUB, 350), dtype=np.int8)
    # for each non-spread line, the (class, position-in-class) of each of its 8 points
    cls_of = np.zeros((350, 8), dtype=np.int8)
    cpos_of = np.zeros((350, 8), dtype=np.int8)
    for r, li in enumerate(nonspread):
        for j, p in enumerate(lines[li]):
            cls_of[r, j] = cid[p]
            cpos_of[r, j] = cpos[p]
    tr = triples.astype(np.int16)
    for i in range(50):
        member = (cls_of == i)                       # (350,8), at most one True per row
        rows = np.where(member.any(axis=1))[0]
        cols = member[rows].argmax(axis=1)
        pp = cpos_of[rows, cols]                     # (R,) position in class i
        assert len(rows) == 56, (i, len(rows))
        # contribution of subset c to line rows[r] = number of c's points equal to pp[r]
        blk = (tr[:, None, :] == pp[None, :, None]).sum(axis=2).astype(np.int8)  # (NSUB,R)
        Ci[i][:, rows] = blk
        assert int(Ci[i].sum()) == NSUB * 7 * M, (i, int(Ci[i].sum()))
    return triples, Ci, cls_of, cpos_of


def class_candidates(classes, fix0):
    """All NSUB index subsets (into the 8 points of a class); optionally restrict class 0.

    fix0 uses point-transitivity of Aut(W(3,7)): if an m-ovoid exists, so does one
    containing point 0, hence one whose class-0 subset contains position 0 of that class.
    """
    allidx = list(range(NSUB))
    if not fix0:
        return allidx, allidx
    tr = list(itertools.combinations(range(8), M))
    return allidx, [c for c in allidx if 0 in tr[c]]


# ---------------------------------------------------------------- local search
def cost_from_counts(cnt):
    return int(np.abs(cnt.astype(np.int16) - M).sum())


def solve_sa(Ci, triples, allowed0, seed, seconds, report=None, tlo=7, thi=13):
    """Tabu search with full-neighbourhood scans; vectorised over the NSUB candidates."""
    import time
    rng = np.random.default_rng(seed)
    allowed = [np.arange(NSUB) if i else np.array(allowed0, dtype=int) for i in range(50)]
    cur = np.array([rng.choice(a) for a in allowed], dtype=np.int8)
    cnt = np.zeros(350, dtype=np.int8)
    for i in range(50):
        cnt += Ci[i][cur[i]]
    cost = cost_from_counts(cnt)
    best, best_state = cost, cur.copy()
    tabu = np.zeros((50, NSUB), dtype=np.int64)
    # int16 copies for the delta computation
    Ci16 = [Ci[i].astype(np.int16) for i in range(50)]
    it = 0
    t0 = time.time()
    stall = 0
    while cost > 0:
        it += 1
        if (it & 31) == 0 and time.time() - t0 > seconds:
            break
        if rng.random() < 0.40:
            dev = cnt.astype(np.int16) - M
            bad = np.where(dev != 0)[0]
            if len(bad):
                L = int(bad[rng.integers(len(bad))])
                nz = np.where((Ci16[0] is not None) and False)[0] if False else None
                # classes meeting line L (exactly 8): found via any candidate row
                nz = [i for i in range(50) if Ci16[i][cur[i], L]]
                if not nz:
                    nz = [i for i in range(50) if Ci16[i][:, L].any()]
                i = int(nz[rng.integers(len(nz))])
            else:
                i = int(rng.integers(50))
        else:
            i = int(rng.integers(50))
        old = int(cur[i])
        base = cnt - Ci[i][old]
        tot = np.abs(base.astype(np.int16)[None, :] + Ci16[i] - M).sum(axis=1)
        pool = allowed[i]
        vals = tot[pool]
        ok = tabu[i][pool] <= it
        if ok.any():
            v = np.where(ok, vals, 10 ** 9)
            mn = v.min()
            ties = pool[v == mn]
            c = int(ties[rng.integers(len(ties))])
        else:
            c = int(pool[rng.integers(len(pool))])
        cnt = base + Ci[i][c]
        cur[i] = c
        cost = int(tot[c])
        tabu[i][old] = it + tlo + int(rng.integers(thi - tlo))
        if cost < best:
            best, best_state = cost, cur.copy()
            stall = 0
            if report:
                print(f"[sa {seed}] it={it} t={time.time()-t0:.1f} new best dev={best}", flush=True)
        else:
            stall += 1
        if stall > 5000:
            cur = best_state.copy()
            for _ in range(int(rng.integers(3, 10))):
                j = int(rng.integers(50))
                cur[j] = allowed[j][rng.integers(len(allowed[j]))]
            cnt = np.zeros(350, dtype=np.int8)
            for j in range(50):
                cnt += Ci[j][cur[j]]
            cost = cost_from_counts(cnt)
            stall = 0
    return dict(best=int(best), state=best_state.tolist(), iters=int(it),
                seconds=round(time.time() - t0, 1))


# ---------------------------------------------------------------- witness I/O
def state_to_points(state, triples, classes):
    pts = []
    for i, c in enumerate(state):
        for j in triples[c]:
            pts.append(int(classes[i][int(j)]))
    return sorted(pts)


def histogram(S, lines):
    h = {}
    for L in lines:
        d = len(S.intersection(L)) if isinstance(S, (set, frozenset)) else len([p for p in L if p in S])
        h[d] = h.get(d, 0) + 1
    return dict(sorted(h.items()))


# ---------------------------------------------------------------- ILP
def run_ilp(lines, time_limit, fix_point=None, use_spread=False):
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix, csr_matrix
    A = lil_matrix((NL, N), dtype=np.float64)
    for li, L in enumerate(lines):
        for p in L:
            A[li, p] = 1.0
    cons = [LinearConstraint(csr_matrix(A), 3, 3)]
    if use_spread:
        # nothing extra: spread lines are already lines of the board
        pass
    c = np.zeros(N)
    integrality = np.ones(N)
    bounds = Bounds(np.zeros(N), np.ones(N))
    if fix_point is not None:
        bounds.lb[fix_point] = 1
    res = milp(c, constraints=cons, integrality=integrality, bounds=bounds,
               options=dict(time_limit=time_limit, disp=False, presolve=True, mip_rel_gap=0.0))
    return res


def run_ilp_spread(classes, triples, nonspread, lines, cid, cls_of, cpos_of, time_limit, fix_triple0=None):
    """Variables y[i,c] in {0,1}, sum_c y[i,c]=1, sum a[L,i,c] y[i,c] = 3."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix, csr_matrix
    nv = 50 * 56
    Aeq = lil_matrix((350, nv))
    inc = np.zeros((350, 50, 8), dtype=np.int8)   # inc[r,i,pos] = 1 if line r contains pos of class i
    for r in range(350):
        for j in range(8):
            inc[r, int(cls_of[r, j]), int(cpos_of[r, j])] = 1
    # a[r,i,c] = sum over j in triples[c], inc[r,i,j]
    tr = triples.astype(np.int16)
    A_dense = np.zeros((350, 50, 56), dtype=np.float64)
    for i in range(50):
        A_dense[:, i, :] = inc[:, i, :][:, tr].sum(axis=2)
    for r in range(350):
        for i in range(50):
            for c in range(56):
                v = A_dense[r, i, c]
                if v:
                    Aeq[r, i * 56 + c] = v
    B = lil_matrix((50, nv))
    for i in range(50):
        for c in range(56):
            B[i, i * 56 + c] = 1.0
    cons = [LinearConstraint(csr_matrix(Aeq), 3, 3), LinearConstraint(csr_matrix(B), 1, 1)]
    cvec = np.zeros(nv)
    integrality = np.ones(nv)
    bounds = Bounds(np.zeros(nv), np.ones(nv))
    if fix_triple0 is not None:
        for c in range(56):
            if c != fix_triple0:
                bounds.ub[c] = 0
    res = milp(cvec, constraints=cons, integrality=integrality, bounds=bounds,
               options=dict(time_limit=time_limit, disp=False, presolve=True))
    return res


# ---------------------------------------------------------------- main
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "verify"
    lines = load_board()
    idx, classes = load_spread(lines)
    pl, cid, spread_ids, nonspread = check_machinery(lines, classes)
    pos = np.zeros((NL, N), dtype=np.int8)
    for li, L in enumerate(lines):
        for j, p in enumerate(L):
            pos[li, p] = j

    if mode == "verify":
        triples, Ci, cls_of, pos_of = build_csp(lines, classes, cid, nonspread)
        # sanity: uniform y=1/56 is an LP solution -> LP bound is trivially 150
        # sanity: a random state reproduces counts from Ci
        st = np.random.default_rng(0).integers(0, 56, 50)
        c1 = np.zeros(350, dtype=np.int8)
        for i in range(50):
            c1 += Ci[i][st[i]]
        pts = state_to_points(list(st), triples, classes)
        c2 = np.zeros(350, dtype=np.int8)
        for r, li in enumerate(nonspread):
            c2[r] = sum(1 for p in lines[li] if p in set(pts))
        assert (c1 == c2).all(), "Ci mismatch"
        print("verify: OK board=GQ(400,8) spread=50 disjoint lines, Ci consistent")
        print("verify: total incidence sum over non-spread lines =", int(c1.sum()), "(must be 150*7=1050)")
        # histogram of a random state / of a spread-union state
        print("random state hist:", histogram(set(pts), lines))
        print("random state cost:", cost_from_counts(c1))
        allpts = set(range(N))
        print("all-points hist:", histogram(allpts, lines))
    elif mode == "sa":
        seed = int(sys.argv[2]); seconds = float(sys.argv[3])
        fix0 = len(sys.argv) > 4 and sys.argv[4] == "fix0"
        tag = sys.argv[5] if len(sys.argv) > 5 else f"sa_{seed}"
        tlo = int(sys.argv[6]) if len(sys.argv) > 6 else 7
        thi = int(sys.argv[7]) if len(sys.argv) > 7 else 13
        triples, Ci, cls_of, pos_of = build_csp(lines, classes, cid, nonspread)
        _, allowed0 = class_candidates(classes, fix0)
        r = solve_sa(Ci, triples, allowed0, seed, seconds, report=True, tlo=tlo, thi=thi)
        pts = state_to_points(r["state"], triples, classes)
        h = histogram(set(pts), lines)
        out = dict(mode="sa", seed=seed, seconds=seconds, fix0=fix0, tlo=tlo, thi=thi,
                   best=r["best"],
                   iters=r["iters"], elapsed=r["seconds"],
                   hist={str(k): v for k, v in h.items()}, points=pts, state=r["state"])
        with open(os.path.join(HERE, f"{tag}.json"), "w") as f:
            json.dump(out, f)
        print("BEST", tag, r["best"], "iters", r["iters"], "elapsed", r["seconds"], "hist", h)
    elif mode == "ilp":
        tl = float(sys.argv[2])
        res = run_ilp(lines, tl)
        print("status", res.status, res.message, "fun", res.fun)
        if res.x is not None:
            S = set(int(round(v)) for v in res.x if v > 0.5)
            print("size", len(S), "hist", histogram(S, lines))
    elif mode == "ilpspread":
        tl = float(sys.argv[2])
        triples, Ci, cls_of, cpos_of = build_csp(lines, classes, cid, nonspread)
        res = run_ilp_spread(classes, triples, nonspread, lines, cid, cls_of, cpos_of, tl)
        print("status", res.status, res.message, "fun", res.fun)
    elif mode == "check":
        S = set(json.load(open(sys.argv[2]))["points"])
        h = histogram(S, lines)
        ok = (len(S) == 150 and h == {3: 400})
        print("candidate size", len(S), "hist", h, "3-OVOID" if ok else "not a 3-ovoid")
