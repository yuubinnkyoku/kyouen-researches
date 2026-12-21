"""Exact regional ILP for tau(W(3,9)) -- two formulations.

cover : min |S|, S subset of R, S meets every line.
pack  : max |C|, C superset of V\\R, C line-free  (|S| = |R| - |C \\ (V\\R)|).
        Equivalently: for every line L, not all of L cap R lies in C.

usage: python ilpreg.py <spec> <form> <tlimit> <out.json>
specs: linepencils:m   -- union of perp(x) for m points of the line lines[0]
       cap:k          -- k pairwise non-collinear points
       global         -- R = whole space
       dbl2           -- two double planes with minimal intersection
"""
import sys, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
import w39lib

D = np.load("w39.npz")
PTS = D["pts"]
LINES = [[int(x) for x in l] for l in D["lines"]]
N = 820
ML = 820

# incidence: inc[l] = list of points
pt_lines = [[] for _ in range(N)]
for li, L in enumerate(LINES):
    for p in L:
        pt_lines[li].append(p)


def perp_of(p):
    return [j for j in LINES if False]  # placeholder


def build_perp():
    perp = [set() for _ in range(N)]
    for li, L in enumerate(LINES):
        for p in L:
            for q in L:
                perp[p].add(q)
    return perp


PERP = build_perp()          # perp[p] = 91 points collinear with p (incl. p)
B_MAT = np.zeros((N, N), dtype=bool)
for p in range(N):
    for q in PERP[p]:
        B_MAT[p, q] = True


def make_region(spec):
    if spec == "global":
        return list(range(N))
    kind, arg = spec.split(":")
    if kind == "linepencils":
        m = int(arg)
        X = LINES[0][:m]
        R = set()
        for x in X:
            R |= PERP[x]
        return sorted(R)
    if kind == "cap":
        k = int(arg)
        X = []
        for p in range(N):
            if all(not B_MAT[p, q] for q in X):
                X.append(p)
                if len(X) == k:
                    break
        R = set()
        for x in X:
            R |= PERP[x]
        return sorted(R)
    if kind == "dbl2":
        # double plane = perp(x) | perp(y); find two with smallest intersection
        rng = np.random.default_rng(7)
        best = None
        D1 = sorted(PERP[0] | PERP[LINES[0][1]])
        for _ in range(20000):
            x = int(rng.integers(N))
            y = int(LINES[rng.integers(ML)][rng.integers(10)])
            D2 = PERP[x] | PERP[y]
            inter = len(set(D1) & D2)
            if best is None or inter < best[0]:
                best = (inter, x, y)
                if inter == 0:
                    break
        D2 = sorted(PERP[best[1]] | PERP[best[2]])
        return (best[0], sorted(set(D1) | set(D2)))
    raise SystemExit("bad spec " + spec)


def solve_cover(R, tlimit, lp_only=False):
    Rset = set(R)
    alive = set(R)
    forced = set()
    changed = True
    while changed:
        changed = False
        for L in LINES:
            a = [p for p in L if p in alive]
            if len(a) == 1 and a[0] not in forced:
                forced.add(a[0])
                alive.discard(a[0])
                changed = True
            elif len(a) == 0 and not any(p in forced for p in L):
                return dict(status="infeasible", reason="line uncovered")
    rows, cols = [], []
    rhs = []
    alivel = sorted(alive)
    idx = {p: i for i, p in enumerate(alivel)}
    nv = len(alivel)
    nrow = 0
    for L in LINES:
        if any(p in forced for p in L):
            continue
        a = [p for p in L if p in alive]
        if not a:
            return dict(status="infeasible", reason="line covered only by forced")
        for p in a:
            rows.append(nrow)
            cols.append(idx[p])
        rhs.append(1.0)
        nrow += 1
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nrow, nv))
    c = np.ones(nv)
    integrality = np.zeros(nv) if lp_only else np.ones(nv)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lb=np.array(rhs), ub=np.full(nrow, np.inf)),
               integrality=integrality, bounds=Bounds(0, 1),
               options=dict(time_limit=tlimit, mip_rel_gap=0.0, disp=False))
    el = time.time() - t0
    out = dict(form="cover", region=len(R), forced=len(forced), free=nv,
               remaining_lines=nrow, seconds=round(el, 1),
               status=str(res.status), message=res.message,
               lp_or_obj=(None if res.fun is None else round(float(res.fun) + len(forced), 4)),
               dual=(None if lp_only else (None if res.mip_dual_bound is None
                                           else round(float(res.mip_dual_bound) + len(forced), 4))),
               gap=(None if lp_only else res.mip_gap))
    if (not lp_only) and res.x is not None:
        S = set(forced) | {p for p, v in zip(alivel, res.x) if v > 0.5}
        out["S_size"] = len(S)
        out["covers_all"] = all(any(p in S for p in L) for L in LINES)
        out["S"] = sorted(S)
    return out


def solve_pack(R, tlimit, lp_only=False):
    Rset = set(R)
    alivel = sorted(Rset)
    idx = {p: i for i, p in enumerate(alivel)}
    nv = len(alivel)
    rows, cols, rhs = [], [], []
    nrow = 0
    for L in LINES:
        a = [p for p in L if p in Rset]
        if len(a) == 0:
            return dict(status="infeasible", reason="line outside region")
        for p in a:
            rows.append(nrow)
            cols.append(idx[p])
        rhs.append(float(len(a) - 1))
        nrow += 1
    A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(nrow, nv))
    c = -np.ones(nv)
    integrality = np.zeros(nv) if lp_only else np.ones(nv)
    t0 = time.time()
    res = milp(c=c, constraints=LinearConstraint(A, lb=np.full(nrow, -np.inf), ub=np.array(rhs)),
               integrality=integrality, bounds=Bounds(0, 1),
               options=dict(time_limit=tlimit, mip_rel_gap=0.0, disp=False))
    el = time.time() - t0
    free = N - len(Rset)
    out = dict(form="pack", region=len(Rset), forced_outside=free, free=nv,
               remaining_lines=nrow, seconds=round(el, 1),
               status=str(res.status), message=res.message)
    if res.x is None:
        return out
    Cfree = int(round((res.x > 0.5).sum()))
    out["C_size"] = free + Cfree
    out["S_size"] = N - (free + Cfree)
    if lp_only:
        out["lp_obj"] = round(free + (-float(res.fun)), 3)
        return out
    out["dual_C"] = None if res.mip_dual_bound is None else round(free + (-float(res.mip_dual_bound)), 3)
    out["gap"] = res.mip_gap
    S = set(p for p in range(N) if p not in Rset) | {p for p, v in zip(alivel, res.x) if v <= 0.5}
    out["S_size_verified"] = len(S)
    out["covers_all"] = all(any(p in S for p in L) for L in LINES)
    out["S"] = sorted(S)
    # complement sanity: C line-free
    C = set(range(N)) - S
    out["C_size_check"] = len(C)
    out["C_line_free"] = all(not all(p in C for p in L) for L in LINES)
    return out


if __name__ == "__main__":
    spec, form, tl, outf = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
    lp_only = len(sys.argv) > 5 and sys.argv[5] == "lp"
    reg = make_region(spec)
    if isinstance(reg, tuple):
        inter, R = reg
        print("dbl2 min intersection", inter)
    else:
        R = reg
    print(f"spec={spec} form={form} |R|={len(R)} lp_only={lp_only}", flush=True)
    t0 = time.time()
    if lp_only:
        res = solve_cover(R, 1e9, True) if form == "cover" else solve_pack(R, 1e9, True)
    else:
        res = solve_cover(R, tl) if form == "cover" else solve_pack(R, tl)
    res["spec"] = spec
    res["form_requested"] = form
    res["wall"] = round(time.time() - t0, 1)
    slim = {k: v for k, v in res.items() if k != "S"}
    print(json.dumps(slim, indent=1), flush=True)
    with open(outf, "w") as f:
        json.dump(res, f)
