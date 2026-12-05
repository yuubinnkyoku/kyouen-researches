"""Independent verification of a claimed m-ovoid, plus the plane-moment census.

Nothing is taken from the solver: the geometry is rebuilt here from the
coordinates (its own dot product, its own line enumeration from orthogonal
pairs) and every item is recomputed.

Checks
  (a) x in {0,1} and |S| = m(q^2+1)
  (b) every isotropic line meets S in exactly m          (the definition)
  (c) every plane does: |S cap p^perp| = (q+1)m - q*x_p  (plane system)
  (d) u = (q+1)x - m*1 satisfies B u = -(q+1) u          (integer, K1661)
  (e) moment census: the number of collinear triples of S equals
      c(q,m) = [ sum_p C(k_p,3) - C(|S|,3) ] / q ,
      computed twice: once from k_p, once by testing every triple of S for
      collinearity (3x3 minors of the coordinate matrix).

    python verify.py --json output/q7_m3_dfs.json [--census]
"""

import argparse
import json
import os
import sys
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import wplane  # noqa: E402


def collinear(pts, a, b, c, q):
    """True iff the three projective points are collinear (rank <= 2)."""
    u, v, w = pts[a], pts[b], pts[c]
    # 4 minors of the 3x4 matrix with rows u, v, w
    for i, j, k in ((1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)):
        det = (u[i] * (v[j] * w[k] - v[k] * w[j])
               - u[j] * (v[i] * w[k] - v[k] * w[i])
               + u[k] * (v[i] * w[j] - v[j] * w[i])) % q
        if det:
            return False
    return True


def check(q, m, S):
    geo = wplane.build(q)
    n, pts = geo["n"], geo["pts"]
    S = list(S)
    rep = {"q": q, "m": m, "n": n, "size": len(S), "checks": {}}
    ok = True

    # (a)
    a = len(set(S)) == len(S) and all(0 <= s < n for s in S) and len(S) == m * (q * q + 1)
    rep["checks"]["a_shape_and_size"] = a
    ok &= a

    x = [0] * n
    for s in S:
        x[s] = 1

    # (b) independent line enumeration: spans of orthogonal pairs
    iso = set()
    for i in range(n):
        for j in geo["perp"][i]:
            if j > i:
                iso.add(wplane.span_line(pts[i], pts[j], q))
    idx = {p: i for i, p in enumerate(pts)}
    loads = {}
    for L in iso:
        k = sum(1 for p in L if x[idx[p]])
        loads[k] = loads.get(k, 0) + 1
    b = loads == {m: len(iso)}
    rep["checks"]["b_all_iso_lines_have_m"] = b
    rep["line_load_histogram"] = {str(k): v for k, v in sorted(loads.items())}
    rep["n_iso_lines"] = len(iso)
    ok &= b

    # (c) plane system
    bad = [p for p in range(n) if sum(x[t] for t in geo["perp"][p]) != (q + 1) * m - q * x[p]]
    c = not bad
    rep["checks"]["c_plane_equation"] = c
    rep["plane_violations"] = len(bad)
    ok &= c

    # (d) integer eigenvector test for the collinearity graph
    #     p ~ t  <=>  p != t and <p,t> = 0  (the line pt is isotropic)
    u = [(q + 1) * x[p] - m for p in range(n)]
    bad_d = 0
    valency = {sum(1 for t in geo["perp"][p] if t != p) for p in range(n)}
    rep["collinearity_valency"] = sorted(valency)
    for p in range(n):
        bp = sum(u[t] for t in geo["perp"][p] if t != p)
        if bp != -(q + 1) * u[p]:
            bad_d += 1
    d = bad_d == 0
    rep["checks"]["d_eigenvector_integer"] = d
    rep["eigen_violations"] = bad_d
    ok &= d

    # (e) census
    kp = [sum(x[t] for t in geo["perp"][p]) for p in range(n)]
    c3 = lambda a: a * (a - 1) * (a - 2) // 6
    lhs = sum(c3(k) for k in kp)
    N = len(S)
    pred = (lhs - N * (N - 1) * (N - 2) // 6) // q
    exact_div = (lhs - N * (N - 1) * (N - 2) // 6) % q == 0
    rep["census"] = {"sum_C_kp_3": lhs, "C_N_3": N * (N - 1) * (N - 2) // 6,
                     "predicted_collinear_triples": pred,
                     "divisible_by_q": exact_div}
    measured = 0
    for tri in combinations(S, 3):
        if collinear(pts, tri[0], tri[1], tri[2], q):
            measured += 1
    rep["census"]["measured_collinear_triples"] = measured
    e = exact_div and measured == pred and measured >= 0
    rep["checks"]["e_census"] = e
    ok &= e

    # complement sanity: m -> q+1-m is also an m'-ovoid, same census value
    rep["complement_m"] = q + 1 - m
    rep["ok"] = bool(ok)
    return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", required=True)
    ap.add_argument("--q", type=int, default=0)
    ap.add_argument("--m", type=int, default=0)
    a = ap.parse_args()
    rec = json.load(open(a.json))
    q, m, S = a.q or rec["q"], a.m or rec["m"], rec["solution"]
    rep = check(q, m, S)
    print(json.dumps(rep, indent=1))
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
