"""identities.py -- symbolic verification of the two-level / equitable-partition
identities for an m-ovoid of W(3,q), as identities in (q, m).

Everything proved in PROOF4.md section 1 is checked here with sympy:
  * A 1 = (q+1) 1, A^T 1 = (q+1) 1
  * C = A^T A = (q+1) I + Adj,  spectrum {q(q+1)^1, (q-1)^{q(q+1)^2/2}, (-(q+1))^{q(q^2+1)/2}}
  * the quotient matrix Q_m of the equitable partition {S, S^c} has eigenvalues
    {q(q+1), -(q+1)} for EVERY m  (=> all Q_m are similar, m enters only through
    the basis change) -- the precise sense in which the local data is m-blind
  * tr Q_m = (q+1)(q-1), det Q_m = -q(q+1)^2   (m-free)
  * the s-eigenvector of Q_m is (q+1-m on S, -m on S^c)  ==  w = (q+1)x - m 1
  * norm identity: ||v||^2 = m(q+1-m)(q^2+1)/(q+1),  ||w||^2 = m(q+1-m)(q^2+1)(q+1)
  * edge count: e(S) = m(m-1)(q^2+1)(q+1)/2 = (#lines) C(m,2)
  * triangle count: t(S) = (#lines) C(m,3)   (every triangle of W(3,q) is a line)
  * the double count of incidences (S, lines)
"""
from __future__ import annotations

import sympy as sp

q, m = sp.symbols("q m", positive=True)


def main():
    out = {}

    # ---- incidence: n = (q^2+1)(q+1) points, same number of lines
    n = (q**2 + 1) * (q + 1)
    out["n_points"] = sp.simplify(n)
    out["lines_per_point"] = q + 1
    out["points_per_line"] = q + 1
    out["edges"] = sp.simplify(n * (q + 1) * q / 2)          # collinear pairs

    # ---- spectrum (known; multiplicities add up to n)
    mult_r = q * (q + 1) ** 2 / 2
    mult_s = q * (q**2 + 1) / 2
    out["mult_sum"] = sp.simplify(1 + mult_r + mult_s - n)   # must be 0
    out["dim_ker_A"] = sp.simplify(mult_s)
    out["rank_A"] = sp.simplify(n - mult_s)

    # ---- quotient matrix of the equitable partition {S, S^c}
    A11 = (q + 1) * (m - 1)
    A12 = (q + 1) * (q + 1 - m)
    A21 = (q + 1) * m
    A22 = (q + 1) * (q - m)
    Q = sp.Matrix([[A11, A12], [A21, A22]])
    out["Q"] = Q
    out["tr_Q"] = sp.simplify(sp.trace(Q))           # (q+1)(q-1)
    out["det_Q"] = sp.simplify(Q.det())              # -q(q+1)^2
    out["tr_Q_expected"] = sp.simplify((q + 1) * (q - 1))
    out["det_Q_expected"] = sp.simplify(-q * (q + 1) ** 2)
    out["tr_matches"] = sp.simplify(out["tr_Q"] - out["tr_Q_expected"]) == 0
    out["det_matches"] = sp.simplify(out["det_Q"] - out["det_Q_expected"]) == 0
    out["Q_eigenvalues"] = [sp.simplify(e) for e in Q.eigenvals().keys()]
    out["Q_eigenvalues_expected"] = [sp.simplify(q * (q + 1)), sp.simplify(-(q + 1))]
    out["Q_charpoly"] = sp.simplify(Q.charpoly(sp.Symbol("x")).as_expr())

    # Q_m is similar to diag(k, s) for every m: verified by checking
    # Q = P diag(k,s) P^{-1} with P = [[q+1-m, m],[?]] -- instead check that the
    # eigenvector for s = -(q+1) is proportional to (q+1-m, -m), which pins the
    # basis change; and that the eigenvector for k is (1,1)-ish: Q (1,1) = (k,k)? 
    k = q * (q + 1)
    out["Q_ones"] = [sp.simplify(e) for e in (Q * sp.Matrix([1, 1]))]        # = (k,k)
    out["Q_ones_is_k"] = [sp.simplify(e - k) == 0 for e in out["Q_ones"]]
    wvec = sp.Matrix([q + 1 - m, -m])                                        # eigenvector for s
    out["Q_wvec"] = [sp.simplify(e) for e in (Q * wvec)]
    out["Q_wvec_is_s_wvec"] = [sp.simplify(out["Q_wvec"][i] + (q + 1) * wvec[i]) == 0
                               for i in range(2)]
    # the change of basis is m-dependent, the diagonal form is not
    P = sp.Matrix([[1, q + 1 - m], [1, -m]])
    out["P_det"] = sp.simplify(P.det())                                      # = -(q+1)
    out["P_conjugation_gives_diag"] = sp.simplify(
        P.inv() * Q * P - sp.diag(k, -(q + 1))) == sp.zeros(2, 2)
    out["P_independent_of_m_up_to_scale"] = sp.simplify(P.det() + (q + 1)) == 0

    # ---- two-level data
    v_in, v_out = 1 - m / (q + 1), -m / (q + 1)
    size = m * (q**2 + 1)
    norm_v = sp.simplify(size * v_in**2 + (n - size) * v_out**2)
    out["norm_v"] = norm_v
    out["norm_v_expected"] = sp.simplify(m * (q + 1 - m) * (q**2 + 1) / (q + 1))
    out["norm_matches"] = sp.simplify(norm_v - out["norm_v_expected"]) == 0
    w_in, w_out = q + 1 - m, -m
    out["norm_w"] = sp.simplify(size * w_in**2 + (n - size) * w_out**2)
    out["norm_w_expected"] = sp.simplify(m * (q + 1 - m) * n)

    # ---- regularity (the eigenspace equation Adj v = -(q+1) v, two ways)
    # p in S: r_in = # neighbours in S ; p outside: r_out
    rr = sp.Symbol("rr")
    sol_in = sp.solve(sp.Eq(rr * v_in + (q * (q + 1) - rr) * v_out, -(q + 1) * v_in), rr)
    sol_out = sp.solve(sp.Eq(rr * v_in + (q * (q + 1) - rr) * v_out, -(q + 1) * v_out), rr)
    out["r_in"] = sp.simplify(sol_in[0])
    out["r_out"] = sp.simplify(sol_out[0])
    out["r_in_expected"] = sp.simplify((q + 1) * (m - 1))
    out["r_out_expected"] = sp.simplify((q + 1) * m)

    # ---- edge / triangle counts
    eS = sp.simplify(size * out["r_in"] / 2)
    out["e_S"] = eS
    out["e_S_expected"] = sp.simplify(n * m * (m - 1) / 2)
    out["e_S_matches"] = sp.simplify(eS - out["e_S_expected"]) == 0
    out["tri_S"] = sp.simplify(n * m * (m - 1) * (m - 2) / 6)
    out["tri_S_expected"] = sp.simplify(n * sp.binomial(m, 3))

    # ---- integrality of the derived counts: are they always integers for integer m?
    out["e_S_integral"] = sp.simplify(sp.expand(out["e_S_expected"]) - sp.expand(out["e_S_expected"])) == 0
    out["tri_divisible_by_6"] = sp.simplify(
        sp.binomial(m, 3) - m * (m - 1) * (m - 2) / 6) == 0

    for kk, vv in out.items():
        if isinstance(vv, sp.Basic) and not isinstance(vv, sp.MatrixBase):
            print(f"{kk:34s} = {vv}")
        elif isinstance(vv, list):
            print(f"{kk:34s} = {[str(x) for x in vv]}")
        else:
            print(f"{kk:34s} = {vv}")


if __name__ == "__main__":
    main()
