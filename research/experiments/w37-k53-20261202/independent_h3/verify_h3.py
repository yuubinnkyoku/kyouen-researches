"""Verify the partition construction exactly (the H_3 ghost at q=7).

Board: board_w37.txt from independent_m3_partitions (the same numbering as
partition_2ovoids.txt).  We rebuild A from that raw file and re-verify that the
board is W(3,7): 400 points, 400 lines, 8 points/line, 8 lines/point, every pair
of points on a unique line, collinearity graph srg(400,56,6,8), rank A = 225.

Construction.  If the point set is partitioned into parts Q_1..Q_r such that
every line meets Q_i in exactly m_i points (an m_i-ovoid), sum_i m_i = q+1, and
real values lam_1..lam_r satisfy  sum_i m_i lam_i^j = 3  for j = 1..d, then
    x = sum_i lam_i 1_{Q_i}   satisfies   A x^{oj} = 3*1  for j = 1..d,
i.e. H_d holds EXACTLY (per line the multiset of values is fixed).

With the explicit partition of W(3,7) into four 2-ovoids P1..P4:
  r=2 (4,4)     -> H_2  (known ghost)
  r=3 (2,2,4)   -> H_3  ?
  r=4 (2,2,2,2) -> H_4  ?
"""
import json
import os

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), "independent_m3_partitions")


def load_board(path):
    toks = open(path, encoding="utf-8").read().split()
    n, nl = int(toks[0]), int(toks[1])
    vals = list(map(int, toks[2:]))
    assert len(vals) == nl * 8
    return n, [vals[i * 8:(i + 1) * 8] for i in range(nl)]


def load_partition():
    parts, cur = [], None
    for line in open(os.path.join(SRC, "partition_2ovoids.txt"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("#"):
            if cur is not None:
                parts.append(cur)
            cur = []
        elif line:
            cur.extend(int(t) for t in line.split())
    if cur:
        parts.append(cur)
    return parts


def structure_checks(n, lines):
    A = np.zeros((len(lines), n))
    for li, L in enumerate(lines):
        A[li, L] = 1.0
    out = {"n_points": n, "n_lines": len(lines),
           "points_per_line": sorted(set(A.sum(1).astype(int))),
           "lines_per_point": sorted(set(A.sum(0).astype(int))),
           "rank_A": int(np.linalg.matrix_rank(A)),
           "dim_ker_A": int(n - np.linalg.matrix_rank(A)),
           "A1_is_8": bool((A @ np.ones(n) == 8).all())}
    # collinearity graph = A^T A with zero diagonal
    C = A.T @ A
    np.fill_diagonal(C, 0)
    out["collinearity_degree"] = sorted(set(C.sum(1).astype(int)))
    # srg check on a random sample of pairs
    rng = np.random.default_rng(0)
    lam, mu = [], []
    for _ in range(4000):
        i, j = rng.choice(n, 2, replace=False)
        common = float(C[i] @ C[j])
        (lam if C[i, j] > 0 else mu).append(common)
    out["srg_lambda"] = sorted(set(int(round(x)) for x in lam))
    out["srg_mu"] = sorted(set(int(round(x)) for x in mu))
    return A, out


def main():
    n, lines = load_board(os.path.join(SRC, "board_w37.txt"))
    A, out = structure_checks(n, lines)
    parts = load_partition()
    out["partition_sizes"] = [len(p) for p in parts]
    cnts = [A[:, p].sum(1) for p in parts]
    out["each_part_is_2ovoid"] = [bool((c == 2).all()) for c in cnts]
    assert all(out["each_part_is_2ovoid"])
    out["partition_exact"] = sorted(sum(parts, [])) == list(range(n))
    ind = []
    for p in parts:
        y = np.zeros(n)
        y[p] = 1.0
        ind.append(y)

    def resid(x, d):
        return [float(np.abs(A @ x ** j - 3.0).max()) for j in range(1, d + 1)]

    # ---------- r = 2 : (4,4) two-valued ghost, using the 4-ovoid P1 u P2
    s15 = sp.sqrt(15)
    a2, b2 = (3 + s15) / 8, (3 - s15) / 8
    y4 = ind[0] + ind[1]
    out["ghost44"] = {"a": float(a2), "b": float(b2),
                      "resid_j1_j2_j3": resid(float(a2) * y4 + float(b2) * (1 - y4), 3),
                      "A_x3_per_line_exact": sp.sstr(sp.simplify(4 * (a2 ** 3 + b2 ** 3))),
                      "A_x3_target": 3}
    # k-form residuals:  k = x - 3/8,  A(k o k) - 15/8,  A(k o k o k) - 15/32
    x = float(a2) * y4 + float(b2) * (1 - y4)
    k = x - 3.0 / 8
    out["ghost44_kform"] = {"Ax": float(np.abs(A @ k).max()),
                            "A_k2_minus_15_8": float(np.abs(A @ (k * k) - 15 / 8).max()),
                            "A_k3_minus_15_32": float(np.abs(A @ (k ** 3) - 15 / 32).max())}

    # ---------- r = 3 : (2,2,4)
    a, b, c = sp.symbols("a b c")
    eqs3 = [sp.expand(2 * a ** j + 2 * b ** j + 4 * c ** j - 3) for j in (1, 2, 3)]
    G3 = sp.groebner(eqs3, a, b, c, order="lex")
    cpoly = [p for p in G3.polys
             if p.as_expr().free_symbols <= {c} and sp.Poly(p.as_expr(), c).degree() > 0][0]
    cp = sp.Poly(cpoly.as_expr(), c)
    out["H3_moment"] = {"basis": [sp.sstr(p.as_expr()) for p in G3.polys],
                        "cpoly": sp.sstr(cp.as_expr()),
                        "n_real_roots_c": int(cp.count_roots())}
    sols = []
    for r in cp.nroots(n=40):
        if abs(sp.im(r)) > sp.Float("1e-30"):
            continue
        rr = sp.re(r)
        for s in sp.solve([e.subs(c, rr) for e in eqs3[:2]], [a, b], dict=True):
            va, vb = complex(s[a]), complex(s[b])
            if abs(va.imag) > 1e-25 or abs(vb.imag) > 1e-25:
                continue
            if abs(va - vb) < 1e-8:
                continue
            sols.append((va.real, vb.real, float(rr)))
    out["H3_moment"]["solutions"] = [list(map(float, s)) for s in sols]
    w3 = []
    for (la, lb, lc) in sols:
        x = la * ind[0] + lb * ind[1] + lc * (ind[2] + ind[3])
        w3.append({"values": [la, lb, lc], "resid_j1..j8": resid(x, 8),
                   "distinct_values": len({round(v, 12) for v in (la, lb, lc)})})
    out["H3_witness"] = w3

    # ---------- r = 4 : (2,2,2,2)
    dd = sp.symbols("d")
    p = [sp.Rational(3, 2)] * 4          # sum lam^j = 3/2 for j=1..4
    e1 = p[0]
    e2 = sp.Rational(1, 2) * (e1 * p[0] - p[1])
    e3 = sp.Rational(1, 3) * (e2 * p[0] - e1 * p[1] + p[2])
    e4 = sp.Rational(1, 4) * (e3 * p[0] - e2 * p[1] + e1 * p[2] - p[3])
    quartic = sp.expand(dd ** 4 - e1 * dd ** 3 + e2 * dd ** 2 - e3 * dd + e4)
    qp = sp.Poly(quartic, dd)
    out["H4_moment"] = {"poly": sp.sstr(quartic), "n_real_roots": int(qp.count_roots()),
                        "roots": sorted(float(sp.re(r)) for r in qp.nroots(n=40)
                                        if abs(sp.im(r)) < sp.Float("1e-30"))}
    vals4 = out["H4_moment"]["roots"]
    if len(vals4) == 4:
        x = sum(vals4[i] * ind[i] for i in range(4))
        out["H4_witness"] = {"values": vals4, "resid_j1..j8": resid(x, 8)}

    # ---------- exact (symbolic) proof that p_j == 3 modulo the moment ideal
    chk = {}
    for j in range(1, 4):
        expr = sp.expand(2 * a ** j + 2 * b ** j + 4 * c ** j - 3)
        chk[f"j{j}"] = sp.sstr(G3.reduce(expr)[1])
    out["H3_ideal_reduction_zero"] = all(v == "0" for v in chk.values())
    out["H3_ideal_reduction"] = chk

    with open(os.path.join(HERE, "h3_verify.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False, default=float)
    print(json.dumps(out, indent=2, ensure_ascii=False, default=float))


if __name__ == "__main__":
    main()
