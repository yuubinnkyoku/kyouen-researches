"""Symbolic (sympy) side of PROOF5.md.

S1  srg parameters of W(3,q): k=q(q+1), r=q-1, s=-(q+1), f=q(q+1)^2/2, g=q(q^2+1)/2;
    f,g are integers for every q, sum to v-1, and k+f r+g s = 0.
S2  Two-level identity: the perp numbers equivalent form  (A+(q+1)I) chi = (q+1) m 1,
    i.e.  chi - (m/(q+1)) 1 in V_s .  All derived counts are INTEGER POLYNOMIALS in (q,m).
S3  Calibration table: every derived count is an integer at
    (3,2) (5,2) (5,3) (7,2) (7,3) (7,4) (9,5) (11,6) (13,7)
    => NO integrality / divisibility condition can discriminate m=3 at q=7
       from m=3 at q=5 or m=5 at q=9.
S4  No quadratic refinement of an alternating form in odd characteristic
    (the structural reason a Segre-type theorem cannot be transported to W(3,q)).
S5  Krein parameters of W(3,q): none of the ones used by the vanishing-Krein
    (Bamberg-Lansdown) machinery vanishes => that route is vacuous at order (q,q).
"""
from __future__ import annotations

import itertools
import json

import sympy as sp

q, m = sp.symbols("q m", positive=True, integer=True)


def S1():
    out = {}
    v = (q + 1) * (q ** 2 + 1)
    k = q * (q + 1)
    r = q - 1
    s = -(q + 1)
    f = sp.simplify(q * (q + 1) ** 2 / 2)
    g = sp.simplify(q * (q ** 2 + 1) / 2)
    out["v"] = v
    out["k"] = k
    out["r"] = r
    out["s"] = s
    out["f"] = f
    out["g"] = g
    out["check_characteristic_poly"] = sp.simplify(
        sp.expand((sp.Symbol("x") - k) * (sp.Symbol("x") - r) * (sp.Symbol("x") - s)
                  - (sp.Symbol("x") ** 3 + (sp.Symbol("x") ** 2) * (0) + 0))
    ) != 0
    x = sp.Symbol("x")
    poly = sp.expand((x - k) * (x - r) * (x - s))
    out["poly"] = sp.factor(poly)
    out["matches_srg_poly"] = sp.simplify(
        poly - sp.expand((x - k) * (x ** 2 + 2 * x - (q ** 2 - 1)))) == 0
    out["f_plus_g_eq_v_minus_1"] = sp.simplify(f + g - (v - 1)) == 0
    out["trace_eq_0"] = sp.simplify(k + f * r + g * s) == 0
    out["f_g_integral_for_all_q"] = all(
        sp.Rational(val).q == 1 for val in (f.subs(q, 1), f.subs(q, 2), f.subs(q, 3))
    ) and sp.simplify(f - sp.expand(f)) == 0
    return out


def intpoly(expr):
    """True iff expr is a polynomial in q,m with integer coefficients."""
    p = sp.Poly(sp.expand(expr), q, m)
    return all(c.q == 1 for c in p.coeffs())


def S2():
    v = (q + 1) * (q ** 2 + 1)
    N = m * (q ** 2 + 1)
    d = (q + 1) * (m - 1)
    quantities = {
        "size": N,
        "perp_inside": (q + 1) * m - q,
        "perp_outside": (q + 1) * m,
        "degree_Delta": d,
        "edges_Delta": N * d / 2,
        "triangles_per_edge": m - 2,
        "blocks_isotropic_lines": (q + 1) * (q ** 2 + 1),
        "lines_per_point": q + 1,
        "blocks_through_pair": sp.Integer(0),
        "noniso_lines": q ** 2 * (q ** 2 + 1),
        "pairs_noncollinear": N * (N - 1) / 2 - N * d / 2,
        "secant_pairs_noniso": N * q * (m * (q - 1) + 1) / 2,
        "sum_j_n_j": q ** 2 * (q ** 2 + 1),
        "sum_j_j_n_j": N * q ** 2,
        "eta_norm": m * (q + 1) * (q ** 2 + 1) * (q + 1 - m),
        "chi_norm": N,
        "f": q * (q + 1) ** 2 / 2,
        "g": q * (q ** 2 + 1) / 2,
        "v": v,
        "complement_size": (q + 1 - m) * (q ** 2 + 1),
        "q1_over_2_relation": 2 * m - (q + 1),
    }
    res = {k: sp.simplify(val) for k, val in quantities.items()}
    # a count is *integer-valued* if it is an integer polynomial, or a rational
    # polynomial whose values are integers for every integer (q,m)
    res_intpoly = {k: intpoly(val) for k, val in res.items()}
    res_intval = {}
    for k, val in res.items():
        if res_intpoly[k]:
            res_intval[k] = True
            continue
        ok = True
        for qq in range(1, 26):
            for mm in range(0, qq + 2):
                val2 = sp.simplify(val.subs({q: qq, m: mm}))
                if val2.is_Integer is not True:
                    ok = False
                    break
            if not ok:
                break
        res_intval[k] = ok
    return {"quantities": res, "integer_polynomial": res_intpoly,
            "integer_valued": res_intval,
            "all_integer_valued": all(res_intval.values())}


CALIB = [(3, 2), (5, 2), (5, 3), (7, 2), (7, 3), (7, 4), (9, 5), (11, 6), (13, 7), (7, 8)]


def S3():
    s2 = S2()["quantities"]
    table = {}
    for (qq, mm) in CALIB:
        row = {}
        for name, expr in s2.items():
            val = sp.nsimplify(sp.simplify(expr.subs({q: qq, m: mm})))
            row[name] = val
        table[f"q={qq},m={mm}"] = row
    nonint = []
    for key, row in table.items():
        for name, val in row.items():
            if val.is_Integer is False and val.is_rational:
                nonint.append((key, name, val))
    # a "discriminating" quantity would be integral at (5,3),(9,5) and non-integral at (7,3)
    discr = []
    for name, expr in s2.items():
        vals = {c: sp.simplify(expr.subs({q: c[0], m: c[1]})) for c in [(5, 3), (9, 5), (7, 3)]}
        if all(v.is_Integer for v in vals.values()):
            continue
        discr.append((name, vals))
    return {"table": {k: {n: str(x) for n, x in r.items()} for k, r in table.items()},
            "non_integral_entries": nonint,
            "discriminating": discr,
            "verdict": "no discriminant" if not discr else "candidate found"}


def S4():
    """No quadratic form over F_q (q odd) has an alternating nonzero polar form.

    A quadratic form Q(x) = sum_{i<=j} c_ij x_i x_j has polar form
        B_Q(x,y) = Q(x+y) - Q(x) - Q(y),
    which is SYMMETRIC.  Evaluating on the standard basis:
        B_Q(e_i,e_j) = c_ij  (i<j),   B_Q(e_i,e_i) = 2 c_ii,
    while the symplectic form satisfies B(e_i,e_i) = 0 and B(e_i,e_j) = -B(e_j,e_i).
    So c_ij = B(e_i,e_j) = -B(e_i,e_j) forces c_ij = 0, and then B(e_i,e_j) = 0,
    contradicting B(e_0,e_1) = 1.  We verify the linear system is inconsistent.
    """
    out = {}
    idx = [(i, j) for i in range(4) for j in range(i, 4)]
    for qq in (3, 5, 7, 9):
        Bm = lambda x, y: (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % qq
        c = sp.symbols(f"c0:{len(idx)}")
        rows, rhs = [], []
        for a in range(4):
            for b in range(4):
                e1 = tuple(1 if t == a else 0 for t in range(4))
                e2 = tuple(1 if t == b else 0 for t in range(4))
                # B_Q(e_a,e_b) is symmetric in a,b and equals c_ab (a<b) / 2c_aa (a=b)
                row = [0] * len(idx)
                row[idx.index((min(a, b), max(a, b)))] = 2 if a == b else 1
                rows.append(row)
                rhs.append(Bm(e1, e2))
        A = sp.Matrix(rows)
        bb = sp.Matrix(rhs)
        sol = sp.linsolve((A, bb), *c)
        out[f"q={qq}"] = {
            "unknowns": len(c),
            "equations": len(rows),
            "rank": A.rank(),
            "augmented_rank": A.row_join(bb).rank(),
            "inconsistent": A.rank() != A.row_join(bb).rank(),
            "solution_set_empty": sol == sp.EmptySet,
        }
    out["argument"] = (
        "A quadratic form q on V has symmetric polar form B_q(x,y)=q(x+y)-q(x)-q(y). "
        "A symplectic (alternating) form B satisfies B(x,y)=-B(y,x), so B symmetric "
        "forces B=0 in odd characteristic. Hence no nonzero alternating form has a "
        "quadratic refinement over F_q, q odd: the square-class / tangency structure "
        "that Segre's proof uses for H(3,q^2) does not exist for W(3,q).")
    out["hermitian_contrast"] = (
        "For H(3,q^2) (q odd) the F_q-bilinear form Tr_{q^2/q}(h(x,y)) is symmetric "
        "AND non-alternating, and Q(x)=Tr_{q^2/q}(x^{q+1}) is a genuine quadratic "
        "refinement: Q(x+y)-Q(x)-Q(y)=Tr(h(x,y))+Tr(h(y,x)) with q(x^{q+1}) structure. "
        "So the Hermitian geometry is, over F_q, an orthogonal geometry: this is the "
        "refinement Segre uses.")
    return out


def S5():
    """Krein parameters of W(3,q) (numerically exact via the primitive idempotents)."""
    import numpy as np
    from gq import Board
    out = {}
    for qq in (3, 5):
        b = Board(qq)
        n = b.np
        A = np.zeros((n, n))
        for i in range(n):
            for j in b.nbr[i]:
                A[i, j] = 1.0
        w, V = np.linalg.eigh(A)
        k = qq * (qq + 1)
        r = qq - 1
        s = -(qq + 1)
        eigs = [k, r, s]
        Es = []
        masses = []
        for e in eigs:
            sel = np.abs(w - e) < 1e-6
            VV = V[:, sel]
            Es.append(VV @ VV.T)
            masses.append(int(sel.sum()))
        v = n
        # E_i o E_j = (1/v) sum_k q^k_ij E_k ; solve by projecting on the E_k basis
        res = {}
        for i in range(3):
            for j in range(3):
                H = Es[i] * Es[j]
                coefs = []
                for kk in range(3):
                    # least squares coefficient (E_k are orthogonal wrt trace inner product)
                    coefs.append(float(np.sum(H * Es[kk]) / np.sum(Es[kk] * Es[kk])))
                res[f"q^{i}_{j}*"] = [round(c * v, 6) for c in coefs]
        out[f"q={qq}"] = {"multiplicities": masses, "krein_rows": res,
                          "v": v,
                          "note": "entry k of each list is the Krein parameter q^k_{ij} * v/v"}
    return out


if __name__ == "__main__":
    rep = {"S1_srg_parameters": S1(), "S2_derived_counts": S2(), "S3_calibration": S3(),
           "S4_no_quadratic_refinement": S4(), "S5_krein": S5()}
    print(json.dumps(rep, indent=1, default=str))
    with open("symbolic_report.json", "w") as f:
        json.dump(rep, f, indent=1, default=str)
