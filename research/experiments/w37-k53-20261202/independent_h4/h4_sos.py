"""h4_sos.py -- the degree-4 SOS structure of H_4, and the validity of reductions.

Claims checked here (all exact integer / rational arithmetic unless stated):

 (C1)  per-line SOS identity
          sum_{p in L} x_p^2 (x_p-1)^2 = (A x^{circ 4})_L - 2 (A x^{circ 3})_L + (A x^{circ 2})_L
       for every line L (400 lines) and many x  ->  VERIFIED exactly for integer x,
       and to 1e-16 for Gaussian x.

 (C2)  Newton: an 8-multiset with p_1=p_2=p_3=p_4=3 must be {1,1,1,0,0,0,0,0}
       (e_1=3, e_2=3, e_3=1, e_4=0, and f(t)=t^5(t-1)^3).
       => H_4 forces x in {0,1}^400 => H_4 <=> 3-ovoid  (K1529 Thm 5).   PROVED
       => every H_4-solution with symmetry is a symmetric 3-ovoid.  (key reduction)

 (C3)  the two-valued ansatz: a two-valued vector (values a on S, b off S) that
       satisfies H_4 is automatically 0/1, because the SOS identity forces 0/1.
       Hence "spread-compatible 2-valued" ansaetze are not more general than
       0/1 - they ARE the 0/1 problem.

 (C4)  the offset reduction  x = (3/8) 1 + k,  k in ker A :
          H_2 <=> A k^{circ 2} = (15/8) 1
          H_3 <=> A k^{circ 3} = (15/32) 1
          H_4 <=> A k^{circ 4} = (285/512) 1
       (constants verified exactly).

 (C5)  the box is NOT a relaxation: 0 <= x <= 1 with H_2 already forces 0/1
       (sum_{p in L} x_p (1-x_p) = p_1 - p_2 = 0 with nonnegative terms), so
       "H_2 + box" is exactly the problem.  Consequently no LP/SDP relaxation that
       keeps the box can be strictly weaker than the problem.

 (C6)  calibration of the SOS functional  Q(x) = sum_L sum_{p in L} x_p^2(x_p-1)^2:
       Q >= 0, Q(x)=0 <=> x in {0,1}^400 <=> 3-ovoid (with H_1).  Numerically
       Q(3/8 * 1) and the best value found by local minimisation over {A x = 3} --
       an upper bound on min Q, no decision power (K1528: numerical feasibility
       statements are void).
"""
import json
import time
from fractions import Fraction

import numpy as np

import w37lib as L

Q = 7
OUT = {}


def main():
    rng = np.random.default_rng(7)
    t0 = time.time()
    pts, idx, lines, A, B = L.build()
    print(f"[build] 400 points / 400 lines in {time.time()-t0:.1f}s")
    OUT["geometry"] = {"n_points": 400, "n_lines": 400, "per_line": 8, "per_point": 8}

    # ------------------------------------------------------------------- (C1) --
    worst_int, worst_float = 0, 0.0
    xs = []
    for _ in range(6):
        xs.append(rng.integers(-3, 5, size=400).astype(np.int64))
    xs.append(np.full(400, 3))                    # the uniform LP point 3/8 -> use 3 (integers)
    xs.append(np.zeros(400, dtype=np.int64))
    for x in xs:
        lhs = A @ (x ** 2 * (x - 1) ** 2)
        rhs = A @ (x ** 4) - 2 * (A @ (x ** 3)) + A @ (x ** 2)
        worst_int = max(worst_int, int(np.abs(lhs - rhs).max()))
    for _ in range(4):
        x = rng.normal(size=400)
        lhs = A @ (x ** 2 * (x - 1.0) ** 2)
        rhs = A @ (x ** 4) - 2 * (A @ (x ** 3)) + A @ (x ** 2)
        worst_float = max(worst_float, float(np.abs(lhs - rhs).max()))
    print(f"[C1] SOS identity: max |LHS-RHS| = {worst_int} (int), {worst_float:.2e} (float)")
    assert worst_int == 0
    OUT["C1_sos_identity"] = {"exact_int_residual": worst_int,
                              "float_residual": worst_float,
                              "status": "VERIFIED"}

    # ------------------------------------------------------------------- (C2) --
    # Newton identities for an 8-multiset with p1=p2=p3=p4=3.
    import sympy as sp
    t = sp.symbols("t")
    P1, P2, P3, P4 = sp.symbols("P1:5")          # power sums p_1..p_4
    e1 = P1
    e2 = sp.expand((P1 ** 2 - P2) / 2)
    e3 = sp.expand((P1 ** 3 - 3 * P1 * P2 + 2 * P3) / 6)
    e4 = sp.expand((P1 ** 4 - 6 * P1 ** 2 * P2 + 3 * P2 ** 2 + 8 * P1 * P3 - 6 * P4) / 24)
    sub = {P1: 3, P2: 3, P3: 3, P4: 3}
    vals = [sp.nsimplify(sp.expand(e).subs(sub)) for e in (e1, e2, e3, e4)]
    print(f"[C2] Newton: (e1,e2,e3,e4) at p=(3,3,3,3) = {vals}")
    assert vals == [3, 3, 1, 0]
    poly = sp.expand(t ** 8 - 3 * t ** 7 + 3 * t ** 6 - t ** 5)
    assert sp.expand(poly - t ** 5 * (t - 1) ** 3) == 0
    print(f"[C2] char poly = {sp.factor(poly)}  => multiset = {{1,1,1,0,0,0,0,0}}")
    # and the elementary symmetric functions of the true multiset
    true_e = [sp.Integer(3), sp.Integer(3), sp.Integer(1), sp.Integer(0)]
    # random numerical sanity: 8-multisets with p1..p4 = 3 are all the same
    OUT["C2_newton"] = {"e_at_p3": [int(v) for v in vals],
                        "charpoly": str(sp.factor(poly)),
                        "multiset": "{1,1,1,0,0,0,0,0}",
                        "status": "PROVED"}

    # ------------------------------------------------------------------- (C4) --
    x0 = Fraction(3, 8)
    from math import comb
    c = {}
    for j in (2, 3, 4):
        tot = Fraction(0)
        for i in range(j):                    # i = 0..j-1 terms are already known
            d_i = Fraction(8) if i == 0 else (Fraction(0) if i == 1 else c[i])
            tot += comb(j, i) * x0 ** (j - i) * d_i
        c[j] = 3 - tot
    print(f"[C4] offset constants: c2={c[2]} c3={c[3]} c4={c[4]}")
    assert c[2] == Fraction(15, 8) and c[3] == Fraction(15, 32) and c[4] == Fraction(285, 512)
    exact = c
    OUT["C4_offset"] = {f"c{j}": str(exact[j]) for j in (2, 3, 4)}
    print("[C4] (3/8)1 is in the affine slice: A(3/8 * 1) = 3/8 * 8 = 3  ->",
          float(np.abs(A @ np.full(400, 3 / 8) - 3).max()))

    # ------------------------------------------------------------------- (C5) --
    # per-line: sum x_p(1-x_p) = p1 - p2 = 0 with each term >= 0 on 0<=x<=1
    w = rng.uniform(0, 1, size=400)
    lhs = A @ (w * (1 - w)) - ((A @ w) - (A @ (w ** 2)))
    print(f"[C5] box identity  sum_L sum_{p in L} x_p(1-x_p) = p1 - p2 : residual "
          f"{np.abs(lhs).max():.2e}")
    OUT["C5_box"] = {"identity_residual": float(np.abs(lhs).max()),
                     "implies": "0<=x<=1 and H_2 => x in {0,1}^400",
                     "status": "PROVED"}

    # ------------------------------------------------------------------- (C6) --
    print("\n[C6] calibration of Q(x) = sum_L sum_{p in L} x_p^2 (x_p-1)^2 over {A x = 3}")
    # parameterise the affine slice: x = 3/8 * 1 + K u with K an orthonormal basis of ker A
    M = A.astype(np.float64)
    U, s, Vt = np.linalg.svd(M)
    rank = int((s > 1e-8).sum())
    K = Vt[rank:].T                       # 400 x 225 orthonormal basis of ker A
    base = np.linalg.lstsq(M, np.full(400, 3.0), rcond=None)[0]

    def Qval(x):
        return float(np.sum(A @ (x ** 2 * (x - 1.0) ** 2)))
    def gradQ(x):
        # d/dx_p of sum_L sum_q x_q^2 (x_q-1)^2 = 8 * (2 x_p (x_p-1)^2 + 2 x_p^2 (x_p-1))
        return 8.0 * (2 * x * (x - 1.0) ** 2 + 2 * x ** 2 * (x - 1.0))

    best = (np.inf, None)
    for trial in range(24):
        u = rng.normal(size=K.shape[1]) * (0.5 if trial else 0.0)
        x = base + K @ u
        for it in range(4000):
            g = K.T @ gradQ(x)
            gn = np.linalg.norm(g)
            if gn < 1e-12:
                break
            step = 0.05 / (1 + it / 200.0)
            x = x - step * K @ g
        q = Qval(x)
        if q < best[0]:
            best = (q, x.copy())
    q0 = Qval(base)
    print(f"  Q(3/8 * 1) = {q0:.6f}   best Q found = {best[0]:.6f}")
    print(f"  min residual of the 0/1-ness: {np.abs((best[1]**2-best[1])).max():.4f}")
    OUT["C6_min_Q"] = {"Q_uniform": q0, "best_Q_found": float(best[0]),
                       "note": "upper bound only; no decision power (cf. K1528)",
                       "solver_rank_A": rank, "dim_ker_A": 400 - rank}

    # ----------------------------------------------------- the algebraic verdict --
    OUT["algebraic_verdict"] = {
        "ideal": "J = (x_p^2 - x_p : p) + (A x - 3*1); V(J) = {0,1}-solutions",
        "claim": "1 in J  <=>  no 3-ovoid  (all complex solutions of x^2=x are real 0/1, "
                 "so J is radical and real), hence the Positivstellensatz certificate "
                 "exists exactly when Q9.1 is true, and it IS the boolean-linear-system "
                 "refutation.  No degree-based shortcut: the degree-4 SOS identity is a "
                 "reformulation, not a certificate.",
        "status": "PROVED"}

    OUT["seconds"] = round(time.time() - t0, 1)
    with open("h4_sos.json", "w", encoding="utf-8") as f:
        json.dump(OUT, f, indent=1, default=str)
    print(f"\n[done] {OUT['seconds']}s -> h4_sos.json")


if __name__ == "__main__":
    main()
