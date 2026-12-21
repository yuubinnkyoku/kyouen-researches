"""Local (per-point) model of a 3-ovoid of W(3,q), and an exact feasibility test.

At x in S, put f(L) = |S cap L| - 1 on the q^2 non-isotropic lines through x.
Those lines are the points of an affine plane AG(2,q) (a non-isotropic line L
through x corresponds to the point PG(L) of PG(F^4/<x>) = PG(2,q) outside the
q+1 isotropic directions; a plane through x corresponds to an affine line).

Facts (proved in REPORT.md):
  sum f = m(q^2+1) - 1 - (q+1)(m-1)                       [= (q^2+1) - 1 - 2(q+1) for m=3]
  sum f^2 = (from  sum_{L ni x} C(2m-n_L,2) = C(r,2) - (q+1)C(m-1,2))
  every affine line (plane through x, not the tangent plane) has sum in {2q, 3q}
      (m = 3:  t_pi - m  with t_pi in {1+(q+1)(m-1), (q+1)m})
  in every parallel class exactly q-2 affine lines have sum 3q;
  for every point P, exactly f(P)+3 of the q+1 lines through P have sum 3q.

For q = 5 we can check all of this on the real W(3,5) 3-ovoid witness.
For q = 7 we test feasibility of the resulting integer system with MILP
(scipy.optimize.milp).  Infeasibility would prove that no 3-ovoid of W(3,7)
exists.
"""

import json
import os

import numpy as np

import geom

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))


def affine_lines(q):
    """all affine lines of AG(2,q) as lists of point indices"""
    pts = [(x, y) for y in range(q) for x in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    dirs = []
    for v in range(q):
        dirs.append((0, 1))          # x = c  (vertical)
        break
    dirs = [(1, 0)]                  # y = c
    for s in range(q):
        dirs.append((s, 1))          # y = s x + c   (slope s)
    # dirs: (a,b) meaning  a*x + b*y = c ; (1,0) -> x=c ; (s,1) -> s x + y = c
    lines = []
    for (a, b) in dirs:
        for c in range(q):
            L = [idx[(x, y)] for (x, y) in pts if (a * x + b * y) % q == c]
            assert len(L) == q
            lines.append((a, b, c, L))
    assert len(lines) == q * (q + 1)
    return pts, dirs, lines


def witness_f(q, m, S):
    """f on the non-isotropic lines through a point x in S, as a function of AG(2,q)."""
    W = geom.W(q)
    x = sorted(S)[0]
    # identify AG(2,q) points with the non-isotropic lines through x
    # point P=(a,b) of AG(2,q)  <->  line through x in direction of a*v1 + b*v2,
    # where v1,v2 are two vectors with F^4 = <x> (+) <v1> (+) ... -- instead we use
    # the actual lines: build the q^2 non-isotropic lines through x and index them
    # by their intersection with a fixed hyperplane.  Simpler: return a dict
    # keyed by the line, and let the caller only check the counts (which do not
    # need an AG(2,q) labelling compatible with lines).
    lines_x = [L for L in W.noniso if x in L]
    f = {}
    for L in lines_x:
        f[L] = len(S & L) - 1
    return W, x, f


def check_local_witness(q, m, S):
    """verify the local system on a real witness"""
    from collections import defaultdict
    W, x, f = witness_f(q, m, S)
    vals = sorted(f.values())
    res = dict(q=q, m=m, x=x, n_lines=len(f), sum_f=sum(f.values()),
               sum_f2=sum(v * v for v in vals), min_f=min(vals), max_f=max(vals))
    byplane = defaultdict(set)
    Ls = list(f)
    for i in range(len(Ls)):
        for j in range(i + 1, len(Ls)):
            y1 = next(v for v in Ls[i] if v != x)
            y2 = next(v for v in Ls[j] if v != x)
            pole = W.perp[x] & W.perp[y1] & W.perp[y2]
            assert len(pole) == 1
            p_ = next(iter(pole))
            byplane[p_].add(Ls[i])
            byplane[p_].add(Ls[j])
    assert all(len(S_) == q for S_ in byplane.values()), [len(S_) for S_ in byplane.values()]
    sums = [sum(f[L] for L in S_) for S_ in byplane.values()]
    hist = {}
    for s_ in sums:
        hist[s_] = hist.get(s_, 0) + 1
    res["plane_sums_histogram"] = {str(k): v for k, v in sorted(hist.items())}
    res["n_planes_with_noniso_lines"] = len(byplane)
    res["n_planes_total"] = q * q + q + 1
    res["pole_in_S_count"] = sum(1 for p_ in byplane if p_ in S)
    return res


def milp_feasible(q, m, time_limit=120):
    """integer feasibility of the local system (m = 3)"""
    from scipy.optimize import milp, LinearConstraint, Bounds
    from scipy.sparse import lil_matrix

    target_sum = m * (q * q + 1) - 1 - (q + 1) * (m - 1)
    # sum f^2
    r = (q + 1) * (m - 1)
    from math import comb
    nb_nonadj = comb(r, 2) - (q + 1) * comb(m - 1, 2)      # non-adjacent pairs in N(x)
    # sum_{L} (2m - n_L)(2m - n_L - 1)/2 = nb_nonadj  ->  sum f^2
    # with n = f+1: (2m-1-f)(2m-2-f) = f^2 - (4m-3) f + (2m-1)(2m-2)
    # so sum f^2 = 2*nb_nonadj + (4m-3) sum f - L*(2m-1)(2m-2)
    nlines = q * q
    sum_f2 = (2 * nb_nonadj + (4 * m - 3) * target_sum
              - nlines * (2 * m - 1) * (2 * m - 2))
    pts, dirs, lines = affine_lines(q)
    np_ = q * q
    nz = np_ * 5                       # z[P,i], i=0..4  -> f = sum z
    ny = len(lines)
    nv = nz + ny
    # constraints
    rows, lb, ub = [], [], []
    A = lil_matrix((20000, nv))
    r_ = 0

    def addrow(coefs, lo, hi):
        nonlocal r_
        for j, c in coefs:
            A[r_, j] += c
        lb.append(lo)
        ub.append(hi)
        r_ += 1

    # f(P) = sum_i z[P,i]
    def fvars(P):
        return [(P * 5 + i, 1) for i in range(5)]

    # monotone z
    for P in range(np_):
        for i in range(4):
            addrow([(P * 5 + i, 1), (P * 5 + i + 1, -1)], 0, np.inf)
    # line sums: sum_{P in L} f(P) - q*y = 2q     (y=0 -> 2q ; y=1 -> 3q)
    for li, (a, b, c, L) in enumerate(lines):
        coefs = []
        for P in L:
            coefs += fvars(P)
        coefs.append((nz + li, -q))
        addrow(coefs, 2 * q, 2 * q)
    # total
    coefs = []
    for P in range(np_):
        coefs += fvars(P)
    addrow(coefs, target_sum, target_sum)
    # sum of y
    addrow([(nz + li, 1) for li in range(ny)], (q - 2) * (q + 1), (q - 2) * (q + 1))
    # sum f^2 = sum_i (2i+1) z[P,i]
    coefs = []
    for P in range(np_):
        for i in range(5):
            coefs.append((P * 5 + i, 2 * i + 1))
    addrow(coefs, sum_f2, sum_f2)

    A = A[:r_].tocsr()
    res = milp(c=np.zeros(nv), constraints=LinearConstraint(A, lb, ub),
               integrality=np.ones(nv), bounds=Bounds(0, 1),
               options={"time_limit": time_limit, "presolve": True})
    out = dict(q=q, m=m, status=str(res.status), message=str(res.message),
               fun=(None if res.fun is None else float(res.fun)),
               target_sum=target_sum, target_sum_f2=sum_f2, nb_nonadj=nb_nonadj,
               n_constraints=r_, n_vars=nv, feasible=(res.x is not None))
    if res.x is not None:
        x = res.x
        f = [int(round(sum(x[P * 5 + i] for i in range(5)))) for P in range(np_)]
        out["f"] = f
        out["f_sum"] = sum(f)
        out["f_sum2"] = sum(v * v for v in f)
        out["max_f"] = max(f)
        out["min_f"] = min(f)
        out["line_sums_ok"] = all(2 * q <= sum(f[P] for P in L) <= 3 * q
                                  and sum(f[P] for P in L) in (2 * q, 3 * q)
                                  for (_, _, _, L) in lines)
        out["per_direction_ok"] = all(
            sum(1 for (a2, b2, c2, L) in lines if (a2, b2) == d
                and sum(f[P] for P in L) == 3 * q) == q - 2 for d in dirs)
    return out


def main():
    results = {}
    # ---- validation on the real W(3,5) 3-ovoid ----
    import json as js
    with open(os.path.join(ROOT,
              "research/experiments/w35-movoid-class-20261201/independent_intersect/result.json")) as fh:
        d = js.load(fh)
    S5 = set(d["S3_source"]["S3_points"])
    results["witness_q5"] = check_local_witness(5, 3, S5)
    print("q5 witness local check:", json.dumps(results["witness_q5"], indent=1))
    # predicted values
    q, m = 5, 3
    results["predicted_q5"] = dict(sum_f=q * q * (m - 1) + m - 1 - 0,
                                   note="sum f = m(q^2+1)-1-(q+1)(m-1)")
    # ---- q = 5 MILP (must be feasible: the witness provides a solution) ----
    results["milp_q5"] = milp_feasible(5, 3, time_limit=60)
    print("q5 MILP:", {k: results["milp_q5"][k] for k in
                       ("status", "feasible", "f_sum", "f_sum2", "line_sums_ok",
                        "per_direction_ok") if k in results["milp_q5"]})
    # ---- q = 7 ----
    results["milp_q7"] = milp_feasible(7, 3, time_limit=180)
    print("q7 MILP:", {k: results["milp_q7"][k] for k in
                       ("status", "message", "feasible", "n_vars", "n_constraints",
                        "target_sum", "target_sum_f2")})
    if results["milp_q7"].get("feasible"):
        print("   f_sum", results["milp_q7"]["f_sum"], "f_sum2", results["milp_q7"]["f_sum2"],
              "line_sums_ok", results["milp_q7"]["line_sums_ok"],
              "per_direction_ok", results["milp_q7"]["per_direction_ok"])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "local.json"), "w") as fh:
        json.dump(results, fh, indent=1)
    print("written")


if __name__ == "__main__":
    main()
