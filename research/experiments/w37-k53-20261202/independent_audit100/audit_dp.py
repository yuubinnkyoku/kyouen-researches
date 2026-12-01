"""Audit of K1512 (double planes / theorem N / counts). Fresh implementation.

D = P_x u P_y  with P_x = {u : B(u,x)=0}  (pencil of x), x ~ y, i.e. the union of
the two polar planes.  |D| = 2(q^2+q+1) - (q+1) = 2q^2+q+1.
"""
import json
import random
import sys
import time

import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix

from board import Board

_BCACHE = {}


def get_board(q):
    if q not in _BCACHE:
        _BCACHE[q] = Board(q)
    return _BCACHE[q]


def double_plane(b, x, y):
    Px = set(b.perp_plane(x))
    Py = set(b.perp_plane(y))
    return Px | Py


def incidence_matrix(b):
    rows, cols = [], []
    for li, L in enumerate(b.lines):
        for p in L:
            rows.append(li)
            cols.append(p)
    data = np.ones(len(rows))
    return csr_matrix((data, (rows, cols)), shape=(b.nlines, b.n))


def min_blocking_ilp(b, D, F, limit_outside=True, exact_outside=None, gap=0.0):
    """min |C| s.t. C blocks every line and |C \\ D| <= F (or == exact_outside)."""
    A = incidence_matrix(b)
    c = np.ones(b.n)
    cons = [LinearConstraint(A, lb=1, ub=np.inf)]
    outside = np.array([0.0 if p in D else 1.0 for p in range(b.n)])
    if exact_outside is not None:
        cons.append(LinearConstraint(outside.reshape(1, -1),
                                     lb=exact_outside, ub=exact_outside))
    elif limit_outside:
        cons.append(LinearConstraint(outside.reshape(1, -1), lb=-np.inf, ub=F))
    t = time.time()
    r = milp(c, integrality=np.ones(b.n), bounds=Bounds(0, 1), constraints=cons,
             options={"mip_rel_gap": gap, "disp": False})
    dt = time.time() - t
    if r.x is None:
        return dict(status=r.status, value=None, seconds=dt, C=None,
                    message=r.message)
    C = [int(round(v)) for v in r.x]
    C = [p for p in range(b.n) if abs(r.x[p] - 1) < 0.5]
    return dict(status=r.status, value=int(round(r.fun)), seconds=dt, C=C,
                fun=r.fun, message=r.message,
                n_outside=sum(1 for p in C if p not in D))


def min_blocking_exact(b, allowed, best_hint=None):
    """exact minimum blocking set contained in `allowed` (independent B&B)."""
    allowed = sorted(allowed)
    masks = {}
    for p in allowed:
        m = 0
        for li in b.point_lines[p]:
            m |= 1 << li
        masks[p] = m
    full = (1 << b.nlines) - 1
    # greedy upper bound
    covered = 0
    pick = []
    while covered != full:
        best_p, best_gain = None, -1
        for p in allowed:
            if p in pick:
                continue
            gain = bin(masks[p] & ~covered).count("1")
            if gain > best_gain:
                best_gain, best_p = gain, p
        if best_p is None or best_gain <= 0:
            return None, None
        pick.append(best_p)
        covered |= masks[best_p]
    best = [len(pick), pick[:]]
    if best_hint is not None and best_hint < best[0]:
        best[0] = best_hint

    def dfs(covered, chosen):
        if covered == full:
            if len(chosen) < best[0]:
                best[0] = len(chosen)
                best[1] = chosen[:]
            return
        if len(chosen) + 1 >= best[0]:
            return
        # uncovered line with fewest available points
        unc = full & ~covered
        best_line = None
        cands = None
        m = unc
        while m:
            b_ = m & -m
            li = b_.bit_length() - 1
            m ^= b_
            cs = [p for p in b.lines[li] if p in masks]
            if not cs:
                return
            if cands is None or len(cs) < len(cands):
                cands = cs
                best_line = li
                if len(cs) == 1:
                    break
        for p in cands:
            dfs(covered | masks[p], chosen + [p])

    dfs(0, [])
    return best[0], best[1]


def proj_line(b, a, c):
    va, vc = b.points[a], b.points[c]
    S = set()
    for s in range(b.q):
        for t in range(b.q):
            if s or t:
                S.add(b.point_of([s * va[k] + t * vc[k] for k in range(4)]))
    return frozenset(S)


def stars(b):
    """the star family of theorem N' at f = q."""
    q = b.q
    x = b.point_of([1, 0, 0, 0])
    y = b.point_of([0, 0, 1, 0])
    assert b.collinear(x, y)
    L = set(b.line_points(x, y))
    Px = set(b.perp_plane(x))
    D = double_plane(b, x, y)
    P = sorted(L - {x, y})
    U = Px - L
    out = []
    seen = set()
    for p in P:
        for w in sorted(Px - L):
            if w == p:
                continue
            R = proj_line(b, p, w)
            if x in R or R == frozenset(L) or R in seen:
                continue
            seen.add(R)
            Rc = b.polar_line(R)
            F = set(Rc) - {x}
            C = {y} | (set(P) - {p}) | (U - (R - {p})) | F
            out.append(dict(p=p, R=sorted(R), F=sorted(F), C=sorted(C),
                            size=len(C), outside=len(C - D),
                            blocks=all(any(p2 in C for p2 in Ln) for Ln in b.lines),
                            F_pairwise_nonin = all(
                                not b.collinear(a_, c_)
                                for i, a_ in enumerate(sorted(F))
                                for c_ in sorted(F)[i + 1:]),
                            F_in_Z=len(F & D) == 0))
    return out


def counts(b):
    q = b.q
    n = b.n
    Ds = set()
    per_point = [0] * n
    per_line = [0] * b.nlines
    mat = np.zeros((n, n), dtype=np.int64)
    Dlist = []
    for x in range(n):
        for y in b.adj[x]:
            if y < x:
                continue
            D = frozenset(double_plane(b, x, y))
            if D in Ds:
                continue
            Ds.add(D)
            Dlist.append(D)
            for p in D:
                per_point[p] += 1
            for li in range(b.nlines):
                if all(p in D for p in b.lines[li]):
                    per_line[li] += 1
    # pair counts via matrix product
    Bm = np.zeros((len(Dlist), n), dtype=np.float64)
    for i, D in enumerate(Dlist):
        for p in D:
            Bm[i, p] = 1.0
    M = Bm.T @ Bm
    M = np.rint(M).astype(np.int64)
    # triple counts for representatives of each collinearity pattern
    reps = {}
    for u in range(n):
        for v in range(u + 1, n):
            for w in range(v + 1, n):
                npair = (1 if b.collinear(u, v) else 0) + \
                        (1 if b.collinear(u, w) else 0) + \
                        (1 if b.collinear(v, w) else 0)
                if npair not in reps:
                    reps[npair] = (u, v, w)
            if len(reps) == 4:
                break
        if len(reps) == 4:
            break
    tri_counts = {}
    for t, (u, v, w) in sorted(reps.items()):
        c = sum(1 for D in Dlist if u in D and v in D and w in D)
        tri_counts[t] = dict(rep=[u, v, w], n_planes=c)
    return dict(n_planes=len(Dlist), size_D=sorted({len(D) for D in Dlist}),
                N1=sorted(set(per_point)), Nline=sorted(set(per_line)),
                n_collinear_pairs=b.npairs,
                n_noncollinear_pairs=n * (n - 1) // 2 - b.npairs,
                N2_collinear=int(M[b.adj[0][0], 0]) if False else None,
                M=M, Dlist_len=len(Dlist), tri_counts=tri_counts,
                per_point=per_point, per_line=per_line)


def main():
    out = {}
    rng = random.Random(7)

    # ---------- theorem N: all-Z ILP, q = 3, 5, 7 ----------
    ilp = {}
    for q, Fs in ((3, range(0, 7)), (5, range(0, 6)), (7, range(0, 7))):
        b = get_board(q)
        x = b.point_of([1, 0, 0, 0])
        y = b.adj[x][0]
        D = double_plane(b, x, y)
        row = dict(D=[sorted(D)][0], size_D=len(D), x=x, y=y, results={})
        for F in Fs:
            r = min_blocking_ilp(b, set(D), F)
            row["results"][F] = r
            print(f"q={q} F={F}: value={r['value']} status={r['status']} "
                  f"outside={r.get('n_outside')} {r['seconds']:.2f}s", flush=True)
        # exact-outside variant at F = q
        r = min_blocking_ilp(b, set(D), q, exact_outside=q)
        row["exact_q"] = r
        print(f"q={q} |C\\D| == {q}: value={r['value']} status={r['status']}", flush=True)
        ilp[q] = row

    # ---------- q=3: exhaustive over ALL Z with |Z| <= 2, sample for 3 ----------
    b3 = get_board(3)
    x = b3.point_of([1, 0, 0, 0]); y = b3.adj[x][0]
    D3 = set(double_plane(b3, x, y))
    Z3 = [p for p in range(b3.n) if p not in D3]
    from itertools import combinations
    allZ = {}
    for F in (0, 1, 2):
        vals = {}
        bad = 0
        t0 = time.time()
        for j in range(0, F + 1):
            for Z in combinations(Z3, j):
                m, _ = min_blocking_exact(b3, D3 | set(Z))
                vals[m] = vals.get(m, 0) + 1
        allZ[F] = dict(dist=vals, min=min(vals), seconds=time.time() - t0)
        print(f"q=3 exhaustive |Z|<={F}: min={min(vals)} dist={vals} "
              f"({time.time()-t0:.1f}s)", flush=True)
    ilp[3]["allZ_exhaustive"] = allZ

    # ---------- star family ----------
    star_rows = {}
    for q in (3, 5):
        b = get_board(q)
        ss = stars(b)
        sizes = sorted({s["size"] for s in ss})
        outs = sorted({s["outside"] for s in ss})
        star_rows[q] = dict(n=len(ss), expected=q * (q - 1), sizes=sizes,
                            outside=outs, all_block=all(s["blocks"] for s in ss),
                            all_z=all(s["F_in_Z"] for s in ss),
                            all_pairwise=all(s["F_pairwise_nonin"] for s in ss),
                            all_size_ok=all(s["size"] == q * q + q - 1 for s in ss),
                            all_out_ok=all(s["outside"] == q for s in ss),
                            sample=ss[0]["C"] if ss else None)
        print(f"q={q} stars: {len(ss)} (expect {q*(q-1)}), sizes={sizes}, "
              f"outside={outs}, all block={star_rows[q]['all_block']}", flush=True)

    # ---------- counts (q = 3, 5, 7) ----------
    cnt = {}
    for q in (3, 5, 7):
        b = get_board(q)
        t0 = time.time()
        c = counts(b)
        M = c.pop("M")
        c["N2_collinear"] = int(M[b.adj[0][0], 0])
        nc = None
        for p in range(b.n):
            for r_ in range(p + 1, b.n):
                if not b.collinear(p, r_):
                    nc = int(M[r_, p]); break
            if nc is not None:
                break
        c["N2_noncollinear"] = nc
        c["seconds"] = time.time() - t0
        cnt[q] = c
        print(f"q={q}: |#D|={c['n_planes']} sizes={c['size_D']} "
              f"N1={c['N1']} Nline={c['Nline']} N2={c['N2_collinear']}/"
              f"{c['N2_noncollinear']} tri={c['tri_counts']} "
              f"({c['seconds']:.1f}s)", flush=True)

    out["ilp"] = {str(k): v for k, v in ilp.items()}
    out["stars"] = {str(k): v for k, v in star_rows.items()}
    out["counts"] = {str(k): v for k, v in cnt.items()}
    with open("dp_results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1, default=str)
    print("wrote dp_results.json")


if __name__ == "__main__":
    main()
