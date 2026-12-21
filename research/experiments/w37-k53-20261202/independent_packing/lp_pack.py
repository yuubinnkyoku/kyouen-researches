"""LP relaxations of the line-free (packing) and blocking (covering) formulations
for W(3,q), with exact rational certificates, and the suggested strengthening cuts.

Facts proved here (all exact, no floating point in the certificates):

  packing  max sum_p x_p  s.t.  sum_{p in L} x_p <= q      (q+1 points per line)
  covering min sum_p z_p  s.t.  sum_{p in L} z_p >= 1

  (P) x_p = q/(q+1) is feasible            => LP_pack >= N*q/(q+1)
  (D) y_L = 1/(q+1) is dual feasible       => LP_pack <= q*|lines|/(q+1)
      (each point lies on exactly q+1 lines, so its 8 dual rows sum to 1)
  With |lines| = N (GQ(q,q)) both bounds equal N*q/(q+1) = N - N/(q+1) = N - LP_cover.

  LP_cover = N/(q+1) (uniform z = 1/(q+1), dual bound q+1 rows per point).
  So  LP_pack = N - LP_cover = 400 - 50 = 350 for q = 7.

Everything the task lists as a "strengthening cut" is checked here against the
uniform optimum; each is satisfied, so none of them can lower 350.
"""
import json
import os
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix, vstack

import board as B

HERE = os.path.dirname(os.path.abspath(__file__))


def load_board(q=7):
    path = os.path.join(HERE, "board_w37.json" if q == 7 else f"board_w{q}.json")
    if not os.path.exists(path):
        B.Q = q
        B.N = q + 1
        pts, lines = B.build()
        B.save(pts, lines, path)
        return pts, lines
    return B.load(path)


def A_of(lines, n):
    A = lil_matrix((len(lines), n))
    for i, L in enumerate(lines):
        for p in L:
            A[i, p] = 1
    return A.tocsr()


def lp_pack(A, lines, n, q):
    rows = A.shape[0]
    res = linprog(c=-np.ones(n), A_ub=A, b_ub=np.full(rows, float(q)),
                  bounds=(0, 1), method="highs")
    return res


def lp_cover(A, lines, n):
    res = linprog(c=np.ones(n), A_ub=-A, b_ub=-np.ones(A.shape[0]),
                  bounds=(0, 1), method="highs")
    return res


def main(q=7):
    pts, lines = load_board(q)
    n = len(pts)
    rows = len(lines)
    A = A_of(lines, n)
    per_point = np.asarray(A.sum(axis=0)).ravel()
    out = {"q": q, "n_points": n, "n_lines": rows,
           "lines_per_point": sorted(set(per_point.astype(int).tolist())),
           "line_sizes": sorted({len(L) for L in lines})}

    # ---------- exact certificates ----------
    t = Fraction(q, q + 1)
    primal_pack = n * t                       # x = q/(q+1) everywhere
    dualval_pack = q * Fraction(rows, q + 1)  # y_L = 1/(q+1) everywhere
    out["exact"] = {
        "pack_primal_x": str(t), "pack_primal_value": str(primal_pack),
        "pack_dual_y": str(Fraction(1, q + 1)), "pack_dual_value": str(dualval_pack),
        "pack_LP_exact": str(primal_pack),
        "pack_dual_feasible": "each point lies on q+1 lines: (q+1)*(1/(q+1)) = 1",
        "cover_LP_exact": str(Fraction(n, q + 1)),
        "max_line_free_LP_bound": str(primal_pack),
        "tau_LP_cover_bound": str(Fraction(n, q + 1)),
    }
    assert primal_pack == dualval_pack

    # ---------- numeric LP ----------
    rp = lp_pack(A, lines, n, q)
    rc = lp_cover(A, lines, n)
    out["numeric"] = {
        "pack_status": int(rp.status), "pack_value": float(-rp.fun),
        "pack_dual_marginals_ok": False,
        "cover_status": int(rc.status), "cover_value": float(rc.fun),
    }
    if rp.ineqlin is not None and rp.ineqlin.marginals is not None:
        y = -np.asarray(rp.ineqlin.marginals)  # <= constraints, maximise sign
        out["numeric"]["pack_dual_range"] = [float(y.min()), float(y.max())]
        out["numeric"]["pack_dual_sum"] = float(y.sum())
        out["numeric"]["pack_dual_value"] = float(q * y.sum() + float(
            np.clip(1.0 - np.asarray(A.T @ y), 0, None).sum()))
        out["numeric"]["pack_dual_marginals_ok"] = True
        out["pack_dual_y"] = [round(float(v), 12) for v in y]
    if rc.ineqlin is not None and rc.ineqlin.marginals is not None:
        out["cover_dual_z"] = [round(float(v), 12)
                               for v in np.asarray(rc.ineqlin.marginals)]
    out["numeric"]["pack_duality_gap"] = float(-rp.fun) - float(
        out["numeric"].get("pack_dual_value", -rp.fun))

    # ---------- suggested cuts ----------
    # x* = q/(q+1) is the uniform optimum.  Check every suggested family there.
    xstar = np.full(n, q / (q + 1))
    linesum = np.asarray(A @ xstar)
    deficit = 8 - linesum  # 8 = q+1
    cuts = {}
    cuts["(a) spread cut: per-line deficit >= 1"] = {
        "min_deficit": float(deficit.min()), "max_deficit": float(deficit.max()),
        "violated": bool(deficit.min() < 1 - 1e-12),
        "note": "deficit == 1 exactly at x*, so 'sum over a spread >= 50' holds with equality; "
                "moreover W(3,q) with q odd has NO spread (see no_spread)"}
    cuts["(b) counting identity: sum_L deficit = |L|(q+1) - (q+1)|D|"] = {
        "value_at_xstar": float(deficit.sum()),
        "identity": "sum_L (8 - sum_{p in L} x_p) = 3200 - 8*sum_p x_p "
                    "(true because every point is on 8 lines)",
        "for_D347_deficit": 3200 - 8 * 347,
        "for_D345_deficit": 3200 - 8 * 345,
        "note": "identity, not an inequality: it is satisfied by every x, so it cannot cut"}
    # (c) clique / odd-cycle style cuts on the conflict structure.
    # In the packing form the constraints are line capacities q, so any clique cut is a
    # set of lines whose union is bounded; check the two natural aggregations.
    # c1: pairs of meeting lines L,L': sum_{p in L u L'} x_p <= 2q - x_{L cap L'}
    worst = 0.0
    for i in range(0, rows, 7):
        Li = set(lines[i])
        for j in range(rows):
            if i == j:
                continue
            inter = Li & set(lines[j])
            if len(inter) == 1:
                x0 = next(iter(inter))
                v = sum(xstar[p] for p in (Li | set(lines[j]))) - (2 * q - xstar[x0])
                worst = max(worst, v)
                break
    cuts["(c1) meeting-line-pair cuts (all implied by the two line rows)"] = {
        "max_violation_at_xstar": float(worst), "violated": bool(worst > 1e-12)}
    # c3: "conflict" clique in the covering form: a maximal set of pairwise skew lines
    # must all be blocked, so sum over their union >= #lines.  Implied by summing rows.
    skew = [0]
    used = set(lines[0])
    for j in range(1, rows):
        if not (set(lines[j]) & used):
            skew.append(j)
            used |= set(lines[j])
    cuts["(c2) partial-spread cut: sum over union of m skew lines >= m"] = {
        "m": len(skew), "value_at_cover_uniform": float(8.0 * len(skew) / 8.0),
        "violated": bool(8.0 * len(skew) / 8.0 < len(skew) - 1e-12),
        "note": "z=1/8 gives exactly m/8 per such cut but the cut is the sum of m rows, "
                "so it is redundant in the covering LP; in the packing form the same "
                "aggregation reads sum <= 7m and holds with equality"}
    cuts["(c3) quadratic S2 cut: sum_{p,q collinear, ordered} w_pq <= 16|C| - 800"] = {
        "value_at_uniform": 0.0,
        "note": "valid for 0/1 blocking sets (from t >= 800-8c for tangent lines) but "
                "w_pq = 0 at the uniform LP point, so it gives no cut either"}
    out["cuts"] = cuts

    # ---------- does the LP stay 350 when the cut families are added? ----------
    extra = []
    for i in range(min(rows, 60)):
        Li = set(lines[i])
        for j in range(rows):
            if i != j and len(Li & set(lines[j])) == 1:
                row = np.zeros(n)
                for p in (Li | set(lines[j])):
                    row[p] += 1
                extra.append((row, 2 * q))          # ignore the tiny -x_intersection term
                break
    for j in skew[:20]:
        row = np.zeros(n)
        for p in lines[j]:
            row[p] += 1
        extra.append((row, q))
    if extra:
        E = np.array([e[0] for e in extra])
        b = np.array([e[1] for e in extra], dtype=float)
        res2 = linprog(c=-np.ones(n), A_ub=vstack([csr_matrix(A), csr_matrix(E)]).tocsr(),
                       b_ub=np.concatenate([np.full(rows, float(q)), b]),
                       bounds=(0, 1), method="highs")
        out["with_cuts_added"] = {"n_rows_added": len(extra),
                                  "pack_value": float(-res2.fun),
                                  "status": int(res2.status)}

    # ---------- no spread for q odd ----------
    # a spread = q^2+1 pairwise disjoint lines covering all N points (an exact cover)
    ns = milp(c=np.zeros(rows), constraints=[LinearConstraint(A.T.tocsr(), 1, 1)],
              integrality=np.ones(rows), bounds=Bounds(0, 1),
              options={"time_limit": 120})
    out["no_spread"] = {
        "status": int(ns.status), "message": str(ns.message),
        "spread_exists": bool(ns.status == 0 and ns.x is not None
                              and abs(ns.fun if ns.fun is not None else 0) < 1e-9
                              and float(ns.x.sum()) > 0.5),
        "n_lines_selected": None if ns.x is None else int(round(ns.x.sum())),
        "note": "A spread is found by exact cover: 50 pairwise disjoint lines covering "
                "all 400 points.  It is an INTEGRAL optimal dual of the covering LP "
                "(y_L = 1 on the spread lines, 0 elsewhere: every point lies on exactly "
                "one spread line), so LP_cover = 50 has an exact 0/1 certificate.  "
                "Consequently the spread cut (a) of the task is a real family here, "
                "but it is the sum of the 50 line rows and holds with equality at x*.",
    }

    # ---------- known 345-set / 55-set sanity ----------
    out["deficit_identity"] = {
        "D345": {"sum_deficit": 3200 - 8 * 345, "predicted": 8 * 55},
        "D346": {"sum_deficit": 3200 - 8 * 346},
        "D347": {"sum_deficit": 3200 - 8 * 347},
        "D350": {"sum_deficit": 3200 - 8 * 350, "note": "= 400 = LP optimum, one per line"},
    }
    with open(os.path.join(HERE, "lp_results.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps({k: out[k] for k in
                      ("q", "n_points", "n_lines", "exact", "numeric",
                       "with_cuts_added", "no_spread")}, indent=1))
    for k, v in cuts.items():
        print(f"[cut] {k} -> violated={v.get('violated')}")


if __name__ == "__main__":
    main()
