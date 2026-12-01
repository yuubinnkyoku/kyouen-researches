"""Task 3: counting / structure.  Why q^2+q-1 is forced inside perp(x) u perp(y).

Checks performed here (all independent of the parent artifacts):
 A. the bipartite collinearity graph  (P_x\\L) vs (P_y\\L)  is q copies of K_{q,q};
 B. it has a perfect matching, hence every vertex cover has >= q^2 points
    (Koenig / matching lower bound);
 C. exhaustive for q=3: no vertex cover of size <= 8, exactly 2^q = 8 of size 9;
 D. exhaustive for q=3: no blocking set of size <= 10 inside P_x u P_y
    (the L\\{x,y} part is forced, so only C(20,8) = 125970 cases);
 E. q=3: tau(W(3,3)) = 11 by an exact MIP (no blocking set of size 10);
 F. the extreme T choices fail exactly on one pencil (consistency of the picture).
"""
from __future__ import annotations

import itertools
import json

from gq import Board
from task2_general import components, dp_set


def covers(U, W, nbr, size):
    """Enumerate all vertex covers A u B (A <= U, B <= W) with |A|+|B| = size."""
    U, W = sorted(U), sorted(W)
    res = []
    for k in range(size + 1):
        for A in itertools.combinations(U, k):
            # B must contain every neighbour of U \\ A
            rest = [u for u in U if u not in A]
            need = set()
            for u in rest:
                need |= nbr[u] & set(W)
            if len(A) + len(need) == size:
                res.append((list(A), sorted(need)))
    return res


def main():
    out = {}
    # ---------- A, B ----------
    for q in (3, 5, 7):
        B = Board(q)
        x, y = B.idx[(1, 0, 0, 0)], B.idx[(0, 0, 1, 0)]
        L, comps = components(B, x, y)          # asserts completeness => K_{q,q}
        Px, Py = B.plane_pts(x), B.plane_pts(y)
        U, W = Px - L, Py - L
        out[f"q{q}"] = {
            "U_size": len(U), "W_size": len(W),
            "components": len(comps),
            "each_component_K_qq": all(len(a) == len(b) == q for a, b in comps),
            "degrees": sorted({len(B.nbr[u] & W) for u in U}),
            "lower_bound_from_pencils": (q - 1) + q * q,
            "q^2+q-1": q * q + q - 1,
        }
        assert out[f"q{q}"]["degrees"] == [q]

    # ---------- C, D : exhaustive at q = 3 ----------
    B = Board(3)
    q = 3
    x, y = B.idx[(1, 0, 0, 0)], B.idx[(0, 0, 1, 0)]
    L = B.proj_line(x, y)
    Px, Py = B.plane_pts(x), B.plane_pts(y)
    U, W = Px - L, Py - L
    rest = sorted(Px | Py)                     # all points, U/W relabelled below
    # C: no vertex cover of size <= 8, exactly 8 of size 9
    small = []
    for s in range(0, q * q):
        small += covers(U, W, B.nbr, s)
    nine = covers(U, W, B.nbr, q * q)
    out["q3_vertex_covers"] = {
        "covers_of_size_<=8": len(small),
        "covers_of_size_9": len(nine),
        "expected_2^q": 2 ** q,
    }
    assert len(small) == 0 and len(nine) == 2 ** q

    # D: exhaustive blocking sets of size <= 10 inside P_x u P_y
    pts = sorted(Px | Py)
    bit = {p: 1 << i for i, p in enumerate(pts)}
    linemask = []
    for Ln in B.lines:
        m = 0
        for p in Ln:
            if p in bit:
                m |= bit[p]
        linemask.append(m)
    full = (1 << len(pts)) - 1
    restmask = [m for m in linemask if m]      # every line meets P_x u P_y
    assert len(restmask) == B.nl
    forced = list(set(L) - {x, y})
    fm = 0
    for p in forced:
        fm |= bit[p]
    pool = [p for p in pts if p not in forced]
    n_block, tested = 0, 0
    for comb in itertools.combinations(pool, 8):   # 2 forced + 8 = 10 points
        m = fm
        for p in comb:
            m |= bit[p]
        tested += 1
        if all(m & lm for lm in restmask):
            n_block += 1
    out["q3_exhaustive_size10"] = {
        "subsets_tested": tested, "blocking_sets_found": n_block,
        "conclusion": "no blocking set of size <= 10 inside perp(x) u perp(y)",
    }
    assert n_block == 0

    # ---------- E: tau(W(3,3)) = 11 by exact MIP ----------
    B3 = Board(3)
    import numpy as np
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix
    n = B3.np
    A = lil_matrix((B3.nl, n))
    for li, Ln in enumerate(B3.lines):
        for p in Ln:
            A[li, p] = 1
    A = A.tocsr()
    res = {}
    for k in (10, 11):
        c = np.zeros(n)
        cons = [LinearConstraint(A, lb=np.ones(B3.nl), ub=np.full(B3.nl, np.inf)),
                LinearConstraint(np.ones((1, n)), lb=k, ub=k)]
        r = milp(c, constraints=cons, integrality=np.ones(n),
                 bounds=Bounds(0, 1), options={"time_limit": 240})
        res[k] = {"status": int(r.status), "message": r.message,
                  "obj": None if r.x is None else float(r.fun),
                  "support": None if r.x is None else sorted(
                      int(i) for i in range(n) if r.x[i] > 0.5)}
    out["q3_mip"] = {str(k): {"status": v["status"], "message": v["message"],
                              "support_size": None if v["support"] is None else len(v["support"])}
                     for k, v in res.items()}
    out["q3_mip"]["tau_W33"] = 11 if res[11]["support"] and res[10]["status"] == 2 else None
    if res[11]["support"]:
        out["q3_mip"]["witness11"] = res[11]["support"]
        assert B3.blocks(res[11]["support"])
    assert res[10]["status"] == 2, res[10]["message"]  # infeasible
    assert res[11]["status"] == 0

    # ---------- F ----------
    out["extreme_T_fails_on_one_pencil"] = {}
    for qq in (3, 5, 7):
        Bq = Board(qq)
        xx, yy = Bq.idx[(1, 0, 0, 0)], Bq.idx[(0, 0, 1, 0)]
        row = {}
        for name, TT in (("T_empty", set()), ("T_all", set(range(qq)))):
            SS = dp_set(Bq, xx, yy, TT)
            unc = set(Bq.uncovered(SS))
            row[name] = {
                "uncovered": len(unc),
                "equals_x_pencil": unc == set(Bq.through[xx]) - {Bq.line_id(xx, yy)},
                "equals_y_pencil": unc == set(Bq.through[yy]) - {Bq.line_id(xx, yy)},
            }
        out["extreme_T_fails_on_one_pencil"][f"q{qq}"] = row

    with open("task3_counting.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("=" * 78)
    print("TASK 3  -- counting / structure")
    print("=" * 78)
    for q in (3, 5, 7):
        r = out[f"q{q}"]
        print(f"q={q}: |U|=|W|={r['U_size']}, {r['components']} components, "
              f"each K_{{{q},{q}}}: {r['each_component_K_qq']}, degrees {r['degrees']}"
              f"  =>  |S| >= (q-1) + q^2 = {r['lower_bound_from_pencils']}")
    print("\nq=3 vertex covers of P_x\\L u P_y\\L:",
          out["q3_vertex_covers"], " (Koenig: min = max matching = 9)")
    print("q=3 exhaustive size-10 test inside perp(x) u perp(y):",
          out["q3_exhaustive_size10"])
    print("q=3 exact MIP:", json.dumps(out["q3_mip"])[:400])
    print("extreme T:", json.dumps(out["extreme_T_fails_on_one_pencil"]))
    print("\nwrote task3_counting.json")


if __name__ == "__main__":
    main()
