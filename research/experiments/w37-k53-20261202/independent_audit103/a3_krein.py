"""Audit 103 / K1520: Krein parameters of the 3-class scheme of W(3,q).

Scheme (symmetric, 3 classes) on the v = (q+1)(q^2+1) points of W(3,q):
  R_0 : equality
  R_1 : collinear          (valency k1 = q(q+1))
  R_2 : not collinear      (valency k2 = v-1-k1)
i.e. the association scheme of the dual polar graph W(3,q) (srg(v,k1,q-1,q+1)).

Two independent computations:
  (A) exact linear algebra: build A_0=I, A_1, A_2 as integer matrices, get the
      primitive idempotents E_i = sum_j (P^{-1})[i][j] A_j (exact rationals via
      sympy), verify E_i E_j = delta_ij E_i and sum E_i = I, then read the Krein
      parameters off  E_i o E_j = (1/v) sum_k q^k_{ij} E_k.
  (B) the standard closed formula  q^k_{ij} = (v/m_k) sum_r v k_r e_k(r) e_i(r) e_j(r)
      with e_i(r) = (1/v)(P^{-1})[i][r], verified against (A).
Then the same formula symbolically in q (sympy) for closed forms / positivity.
"""
from __future__ import annotations

import json
import os

import numpy as np
import sympy as sp
from sympy import Rational, symbols, simplify, factor, Poly

HERE = os.path.dirname(os.path.abspath(__file__))


def scheme_params(q):
    v = (q + 1) * (q ** 2 + 1)
    k1 = q * (q + 1)
    k2 = v - 1 - k1
    r = q - 1
    s = -(q + 1)
    f = q * (q + 1) ** 2 // 2
    g = q * (q ** 2 + 1) // 2
    assert f + g == v - 1
    assert k1 + f * r + g * s == 0
    return dict(v=v, k=[1, k1, k2], P=[[1, 1, 1], [k1, r, s], [k2, -1 - r, -1 - s]],
                m=[1, f, g])


def krein_from_formula(par):
    """(v/m_k) * sum_r v*k_r*e_k(r)e_i(r)e_j(r),  e_i(r) = (1/v)(P^{-1})[i][r]."""
    P = sp.Matrix(par["P"])
    Pinv = P.inv()
    v = par["v"]
    k = par["k"]
    m = par["m"]
    e = [[sp.nsimplify(Pinv[i, r]) for r in range(3)] for i in range(3)]
    q = {}
    for kk in range(3):
        for i in range(3):
            for j in range(3):
                tot = sum(v * k[r] * e[kk][r] * e[i][r] * e[j][r] for r in range(3))
                q[(kk, i, j)] = sp.nsimplify(sp.Rational(tot) * v / m[kk])
    return q


def exact_matrices(q):
    """A_0, A_1, A_2 as integer numpy arrays, built from an explicit collinearity check."""
    from w3q import W3Q
    W = W3Q(q)
    v = W.n
    A0 = np.eye(v, dtype=np.int64)
    A1 = np.zeros((v, v), dtype=np.int64)
    for i in range(v):
        for j in W.nbr[i]:
            A1[i, j] = 1
    A2 = np.ones((v, v), dtype=np.int64) - A0 - A1
    return W, [A0, A1, A2]


def krein_by_matrices(q):
    par = scheme_params(q)
    W, A = exact_matrices(q)
    v = par["v"]
    P = sp.Matrix(par["P"])
    Pinv = P.inv()
    den = sp.ilcm(*[sp.denom(x) for x in Pinv])
    Mint = sp.Matrix([[sp.nsimplify(sp.cancel(Pinv[i, j] * den)) for j in range(3)] for i in range(3)])
    Mint = [[int(Mint[i, j]) for j in range(3)] for i in range(3)]
    # Ehat_i = sum_j Mint[i][j] A_j = v*den*E_i
    Ehat = []
    for i in range(3):
        M = sum(Mint[i][j] * A[j] for j in range(3))
        Ehat.append(M)
    scale = den
    # idempotency / partition of unity, exactly
    checks = {}
    checks["sum_E_eq_I_scaled"] = bool(np.array_equal(sum(Ehat), scale * np.eye(v, dtype=np.int64)))
    checks["idempotent"] = all(bool(np.array_equal(Ehat[i] @ Ehat[i], scale * Ehat[i])) for i in range(3))
    checks["orthogonal"] = all(bool(np.array_equal(Ehat[i] @ Ehat[j], np.zeros((v, v), dtype=np.int64)))
                              for i in range(3) for j in range(3) if i != j)
    tr = [int(np.trace(Ehat[i])) for i in range(3)]
    checks["traces"] = [t // scale for t in tr]
    checks["traces_match_m"] = checks["traces"] == par["m"]
    # Krein via  sum_{xy} Ehat_k Ehat_i Ehat_j  ->  q = (v/m_k) * sum / scale^3
    Q = {}
    for kk in range(3):
        for i in range(3):
            for j in range(3):
                S = int(np.sum(Ehat[kk] * Ehat[i] * Ehat[j]))
                Q[(kk, i, j)] = sp.Rational(v, par["m"][kk]) * sp.Rational(S, scale ** 3)
    return Q, checks


def main():
    out = {"schemes": {}, "krein": {}}
    for q in (3, 5):
        par = scheme_params(q)
        Qf = krein_from_formula(par)
        Qm, checks = krein_by_matrices(q)
        agree = all(sp.simplify(Qf[key] - Qm[key]) == 0 for key in Qf)
        out["schemes"][q] = dict(par={k: par[k] for k in ("v", "k", "m")}, checks=checks,
                                 formula_agrees_with_matrices=agree)
        # the item's triple is (q^0_22, q^1_22, q^2_22)
        triple = [sp.nsimplify(Qf[(kk, 2, 2)]) for kk in range(3)]
        out["krein"][q] = {
            "q0_22": str(triple[0]), "q1_22": str(triple[1]), "q2_22": str(triple[2]),
            "triple": [str(t) for t in triple],
            "all_positive_(i,j,k>=1)": all(Qf[(kk, i, j)] > 0 for kk in (1, 2) for i in (1, 2) for j in (1, 2)),
            "any_zero_(i,j,k>=1)": any(Qf[(kk, i, j)] == 0 for kk in (1, 2) for i in (1, 2) for j in (1, 2)),
            "full_table": {f"q^{kk}_{i}{j}": str(sp.nsimplify(Qf[(kk, i, j)]))
                           for kk in range(3) for i in range(3) for j in range(3)},
        }
        print(q, out["schemes"][q], flush=True)
        print(q, "triple(q^0_22,q^1_22,q^2_22) =", [str(t) for t in triple], flush=True)

    # ---------------- symbolic in q -------------------------------------------
    Q = symbols("q", positive=True)
    v = (Q + 1) * (Q ** 2 + 1)
    k1 = Q * (Q + 1)
    k2 = v - 1 - k1
    P = sp.Matrix([[1, 1, 1], [k1, Q - 1, -(Q + 1)], [k2, -Q, Q]])
    # A_2 eigenvalues: -1-(q-1) = -q,  -1-(-(q+1)) = q
    m = [1, Q * (Q + 1) ** 2 / 2, Q * (Q ** 2 + 1) / 2]
    Pinv = sp.simplify(P.inv())
    e = [[sp.cancel(Pinv[i, r]) for r in range(3)] for i in range(3)]
    sym = {}
    for kk in range(3):
        for i in range(3):
            for j in range(3):
                tot = sum(v * [1, k1, k2][r] * e[kk][r] * e[i][r] * e[j][r] for r in range(3))
                sym[(kk, i, j)] = sp.cancel(tot * v / m[kk])
    out["symbolic"] = {f"q^{kk}_{i}{j}": str(sp.factor(sym[(kk, i, j)]))
                       for kk in range(3) for i in range(3) for j in range(3)}
    # positivity for all odd q >= 3 of the (i,j>=1) block
    pos = {}
    for kk in (1, 2):
        for i in (1, 2):
            for j in (1, 2):
                expr = sym[(kk, i, j)]
                num, den = sp.fraction(sp.together(expr))
                vals = [sp.nsimplify(expr.subs(Q, qq)) for qq in range(3, 40, 2)]
                pos[f"q^{kk}_{i}{j}"] = dict(expr=str(sp.factor(expr)),
                                             positive_on_odd_q_3_39=all(x > 0 for x in vals),
                                             zero_on_odd_q_3_39=any(x == 0 for x in vals))
    out["positivity"] = pos
    out["item_numbers"] = {
        "q=3 quoted [15, 20/3, 10/3]": [str(sym[(kk, 2, 2)].subs(Q, 3)) for kk in range(3)],
        "q=5 quoted [65, 156/5, 104/5]": [str(sp.nsimplify(sym[(kk, 2, 2)].subs(Q, 5))) for kk in range(3)],
    }
    json.dump(out, open(os.path.join(HERE, "a3_krein_report.json"), "w"), indent=1,
              default=str)
    print(json.dumps(out["item_numbers"], indent=1))
    print(json.dumps({k: v for k, v in out["symbolic"].items() if k.startswith(("q^0", ))} , indent=1))
    for kk in range(3):
        print("q^%d_22(q) =" % kk, sp.factor(sym[(kk, 2, 2)]))
    print("positivity:", json.dumps(pos, indent=1)[:1200])


if __name__ == "__main__":
    main()
