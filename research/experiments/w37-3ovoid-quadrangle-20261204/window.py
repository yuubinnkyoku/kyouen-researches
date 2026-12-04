"""Exact integer window for the quadrangle count of a hypothetical 3-ovoid of
W(3,7), plus the congruence scan.  Pure integer arithmetic.

Input identities (proved in derive.py, verified on real witnesses in calibrate.py):

    c = 2625 - 9a - 4b            (a = #lines with n=0 = n=6, b = #lines with n=1 = n=5)
    d = 16a + 6b - 2800           (d = #lines with n=3)
    Q := sum over non-adjacent pairs {p,q} of C(mu(p,q),2)
       = sum_M C(n,2) C(6-n,2) = 12c + 9d = 6300 + 36a + 6b = 6300 + 6*N5
    #induced 4-cycles = Q/2 = 3150 + 18a + 3b = 3150 + 3*N5
    K4 := #4-subsets of S on a line = sum_M C(n,4) = 2625 + 6a + b = 2625 + N5

with N5 = 6a + b = #5-subsets of S on a line.  D (K1523) = 17,246,775 + 7 K4.
"""

import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

q, m = 7, 3
N = m * (q * q + 1)              # 150
L = q * q * (q * q + 1)          # 2450
NE = N * (N - 1 - (q + 1) * (m - 1)) // 2   # 9975


def main():
    feas = []
    for a in range(0, 400):
        for b in range(0, 4000):
            c = 2625 - 9 * a - 4 * b
            d = -2800 + 16 * a + 6 * b
            if c < 0:
                continue
            if d < 0:
                continue
            Q = 12 * c + 9 * d
            assert Q == 6300 + 36 * a + 6 * b
            K4 = 15 * a + 5 * b + c
            N5 = 6 * a + b
            assert K4 == 2625 + 6 * a + b == 2625 + N5
            assert K4 == NE - 3 * L + N5
            feas.append(dict(a=a, b=b, c=c, d=d, Q=Q, X4=Q // 2, K4=K4, N5=N5,
                             D=17246775 + 7 * K4))
    Qs = [f["Q"] for f in feas]
    Qmin, Qmax = min(Qs), max(Qs)
    X4s = [f["X4"] for f in feas]
    N5s = [f["N5"] for f in feas]
    K4s = [f["K4"] for f in feas]
    Ds = [f["D"] for f in feas]
    res = {
        "n_feasible": len(feas),
        "Q": [Qmin, Qmax],
        "X4": [min(X4s), max(X4s)],
        "N5": [min(N5s), max(N5s)],
        "K4": [min(K4s), max(K4s)],
        "D": [min(Ds), max(Ds)],
        "argmin_Q": [f for f in feas if f["Q"] == Qmin][:5],
        "argmax_Q": [f for f in feas if f["Q"] == Qmax][:5],
    }
    print("feasible (a,b):", len(feas))
    print("Q =", res["Q"], " X4 =", res["X4"], " N5 =", res["N5"], " K4 =", res["K4"],
          " D =", res["D"])
    print("argmin:", res["argmin_Q"], " argmax:", res["argmax_Q"])

    # congruence scan: for every modulus listed, do all residues occur?
    cong = {}
    for p in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 24]:
        r = sorted({v % p for v in Qs})
        cong[str(p)] = dict(residues=r, all=p == len(r))
    res["congruence_Q"] = cong
    # mod 3 and mod 2 must be 0 (Q is divisible by 6? check)
    res["Q_divisible_by"] = [dd for dd in [2, 3, 4, 5, 6, 7, 12] if all(v % dd == 0 for v in Qs)]
    print("Q residues:", {k: v["residues"] for k, v in cong.items()})
    print("Q always divisible by:", res["Q_divisible_by"])

    # calibration values of the same identities at q=5 (real 3-ovoid witness)
    q5 = dict(q=5, N=78, L=650, NE=2535)
    a5, b5, c5, d5 = 13, 82, 140, 180
    res["calibration_q5"] = dict(
        a=a5, b=b5, c=c5, d=d5,
        c_formula=2625 - 9 * a5 - 4 * b5,       # q-specific, must NOT be used at q=5
        Q_blocks=12 * c5 + 9 * d5,
        Q_formula=6300 + 36 * a5 + 6 * b5 - (6300 - 2340),   # 2340 = q5 constant
        K4=15 * a5 + 5 * b5 + c5,
        N5=6 * a5 + b5,
        NE_minus_3L_plus_N5=q5["NE"] - 3 * q5["L"] + (6 * a5 + b5),
    )
    print("q5 calibration:", res["calibration_q5"])

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "window.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("written")


if __name__ == "__main__":
    main()
