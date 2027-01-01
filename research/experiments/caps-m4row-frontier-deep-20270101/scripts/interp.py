#!/usr/bin/env python3
"""FRONT-DECOMP theorem machinery: exact bivariate two-base decomposition
of every near-diagonal slice of the caps m=4 row t=0 column.

For the diagonal a = k + j (j >= 1) and every v >= 1:

  d_k(0)|(a,v) * S^(j+1) = k! * [ (v+1)^(a-4) * Pval(a)
                                + v^(a-1)     * Qval(a) ]   (S = v(v+1))

with Pval = P_j(a,v), Qval = Q_j(a,v) explicit polynomials in a of
degree <= 2j+2 (universal derivation: near-diagonal Stirling
polynomials x Faulhaber symmetric functions; see K-item).

This script:
  (1) interpolates P_j(.,v), Q_j(.,v) exactly (Fractions) for
      j in {1,2,3} and v in [1,10],
  (2) verifies the fits on holdout a-points,
  (3) cross-checks j=1 against K8430 J2-BIVAR published coefficients
      (p_i_val = v^2 * p_i_K8430, q_i_val = (v+1)^2 * q_i_K8430),
  (4) cross-checks the reconstructed d against the direct engine,
  (5) extracts the a-leading coefficients p_{2j+2}(v), q_{2j+2}(v),
      fits them as polynomials in v, and reports their sign pattern.
"""

import json
import sys
import time
from fractions import Fraction

sys.path.insert(0, ".")
from engine import d_direct
from fastfront import DiagScan

# ---- K8430 J2-BIVAR published coefficients (their normalization:
# D(a,v) = d_{a-1}(0)|(a,v)/(a-1)! = (v+1)^(a-6) P + v^(a-3) Q).
K8430_P = {
    0: [(1, Fraction(4)), (2, Fraction(-22)), (3, Fraction(-6)), (4, Fraction(-30))],
    1: [(1, Fraction(-1, 6)), (2, Fraction(5, 12)), (3, Fraction(25, 4)),
        (4, Fraction(47, 12)), (5, Fraction(37, 12)), (6, Fraction(-1))],
    2: [(2, Fraction(-11, 8)), (3, Fraction(-65, 8)), (4, Fraction(-49, 8)),
        (5, Fraction(-29, 8)), (6, Fraction(1))],
    3: [(1, Fraction(1, 6)), (2, Fraction(13, 12)), (3, Fraction(9, 4)),
        (4, Fraction(31, 12)), (5, Fraction(5, 12))],
    4: [(2, Fraction(-1, 8)), (3, Fraction(-3, 8)), (4, Fraction(-3, 8)),
        (5, Fraction(1, 8))],
}
K8430_Q = {
    0: [(0, Fraction(-1)), (1, Fraction(-1))],
    1: [(0, Fraction(31, 12)), (1, Fraction(1)), (2, Fraction(-19, 12)), (3, Fraction(1))],
    2: [(0, Fraction(-19, 8)), (1, Fraction(3, 4)), (2, Fraction(13, 8)), (3, Fraction(-1))],
    3: [(0, Fraction(11, 12)), (1, Fraction(-1)), (2, Fraction(1, 12))],
    4: [(0, Fraction(-1, 8)), (1, Fraction(1, 4)), (2, Fraction(-1, 8))],
}


def eval_vpoly(terms, v):
    return sum(c * v ** e for e, c in terms)


def solve_poly(xs, ys, deg):
    """Fit y = sum_{i<=deg} c_i x^i exactly; returns Fraction coeffs."""
    n = deg + 1
    assert len(xs) >= n
    A = [[Fraction(x ** i) for i in range(n)] + [Fraction(y)]
         for x, y in zip(xs[:n], ys[:n])]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[col])]
    return [A[i][n] for i in range(n)]


def decomp_series(j, v, a_lo, a_hi):
    """Exact (Pval, Qval) for a in [a_lo, a_hi] (a = k+j, k >= 10)."""
    k_lo = a_lo - j
    assert k_lo >= 10
    sc = DiagScan(j, v, k_lo)
    out = {}
    while sc.k <= a_hi - j:
        if sc.k >= k_lo:
            P, Q = sc.cell(want_decomp=True)
            out[sc.k + j] = (P, Q)
        if sc.k < a_hi - j:
            sc.step()
        else:
            break
    return out


def main():
    t0 = time.time()
    report = {"theorem": "FRONT-DECOMP", "kind": "theorem_machinery_verification",
              "slices": {}}
    leadP = {}   # (j, v) -> leading coeff of P in a
    leadQ = {}
    all_ok = True
    for j in (1, 2, 3):
        deg = 2 * j + 2
        a_lo = 10 + j
        n_fit = deg + 1
        n_verify = 5
        a_fit = list(range(a_lo, a_lo + n_fit))
        a_ver = list(range(a_lo + n_fit, a_lo + n_fit + n_verify))
        for v in range(1, 11):
            vals = decomp_series(j, v, a_lo, a_lo + n_fit + n_verify - 1)
            Pfit = solve_poly(a_fit, [vals[a][0] for a in a_fit], deg)
            Qfit = solve_poly(a_fit, [vals[a][1] for a in a_fit], deg)
            okP = all(sum(c * a ** i for i, c in enumerate(Pfit)) == vals[a][0]
                      for a in a_ver)
            okQ = all(sum(c * a ** i for i, c in enumerate(Qfit)) == vals[a][1]
                      for a in a_ver)
            # engine cross-check at two fresh points (endpoints of verify range)
            okE = True
            for a in (a_ver[0], a_ver[-1]):
                k = a - j
                S = v * (v + 1)
                P = sum(c * a ** i for i, c in enumerate(Pfit))
                Q = sum(c * a ** i for i, c in enumerate(Qfit))
                d = d_direct(k, j, v)
                okE &= (d * S ** (j + 1)
                        == __import__("math").factorial(k)
                        * ((v + 1) ** (a - 4) * P + v ** (a - 1) * Q))
            leadP[(j, v)] = Pfit[deg]
            leadQ[(j, v)] = Qfit[deg]
            ok = okP and okQ and okE
            all_ok &= ok
            report["slices"][f"j{j}_v{v}"] = {
                "P": [[i, str(c)] for i, c in enumerate(Pfit)],
                "Q": [[i, str(c)] for i, c in enumerate(Qfit)],
                "holdoutP": okP, "holdoutQ": okQ, "engine": okE,
            }
            if j == 1:
                # cross-check vs K8430: p_i_val = v^2 * p_i^K8430
                okK = True
                for i in range(5):
                    expect = (v ** 2) * eval_vpoly(K8430_P[i], v)
                    got = Pfit[i]
                    okK &= (expect == got)
                for i in range(5):
                    expect = (v + 1) ** 2 * eval_vpoly(K8430_Q[i], v)
                    okK &= (expect == Qfit[i])
                all_ok &= okK
                report["slices"][f"j1_v{v}"]["K8430_match"] = okK
                if not okK:
                    print(f"K8430 MISMATCH at v={v}!")
    print(f"all slices verified: {all_ok} ({round(time.time()-t0,1)}s)")
    # leading-coefficient sign pattern in v
    for j in (1, 2, 3):
        print(f"j={j} leading coeffs p_{2*j+2}(v) for v=1..10:")
        for v in range(1, 11):
            print(f"   v={v}: P_lead={leadP[(j,v)]}  "
                  f"sign={'NEG' if leadP[(j,v)]<0 else 'POS'}")
    report["leadP"] = {f"j{j}_v{v}": str(leadP[(j, v)]) for j in (1,2,3)
                       for v in range(1, 11)}
    report["leadQ"] = {f"j{j}_v{v}": str(leadQ[(j, v)]) for j in (1,2,3)
                       for v in range(1, 11)}
    out = sys.argv[1] if len(sys.argv) > 1 else "output/decomp_results.json"
    with open(out, "w") as f:
        json.dump(report, f, sort_keys=True, indent=1)
    print("->", out)


if __name__ == "__main__":
    main()
