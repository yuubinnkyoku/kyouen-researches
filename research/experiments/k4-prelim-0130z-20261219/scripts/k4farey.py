#!/usr/bin/env python3
# k4farey.py — Farey-grid exact check of Conjecture C4: model brute vs criterion.
#
# For coprime (A,B), t = A/B in (1,3] (B <= 48) and (3,30] (B <= 12),
# build the 18-point model with EXACT INTEGER T4a formulas
#   p = A^2+B^2, c = A^2-B^2, d = 2AB  (homogeneous degree 8 in (A,B)):
#   x1 = p^3 d,                    H1 = p^3 c
#   x2 = p^2 * 2cd,                H2 = p^2 |c^2-d^2|
#   x3 = p |d(3c^2-d^2)|,          H3 = p |c(c^2-3d^2)|
#   x4 = |4cd(c^2-d^2)|,           H4 = |c^4-6c^2d^2+d^4|
#   H0 = p^4
# (primality of p is NOT required: these are always 18 integer points on the
#  circle x^2+y^2 = p^8, and equal B^8 * model(t) with t = A/B).
# W, D by exact integer brute over orbit-canonical 5-subsets; failure ⟺ D == W.
# Criterion (C4): s = (A/B)^2, P = 9s^3-53s^2+59s-7, Q = 5s^2-22s+5,
#   R = s^2-5s+2; failure ⟺ (P>0 ∧ Q<0) ∨ (Q>0 ∧ R<0)  (exact Fractions).
#
# Speed: float pre-filter (error << threshold); exact integer brute only when
# |D-W| float is below threshold = maxcoord * 1e-5. Exact spans are integers,
# so a float gap above threshold certifies D != W.
# Extra checks on failures: W = 2*x4 (interval 1) or W = 2*max(x3,x4) (interval 2).

from fractions import Fraction as Fr
from math import gcd
import json, sys, time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from k4map import brute, REPS  # brute works on ints and floats alike

def pts_int(A, B):
    p = A*A + B*B
    c = A*A - B*B
    d = 2*A*B
    c2 = c*c; d2 = d*d
    x1 = p**3 * d
    H1 = p**3 * c
    x2 = p**2 * 2*c*d
    H2 = p**2 * abs(c2 - d2)
    x3 = p * abs(d*(3*c2 - d2))
    H3 = p * abs(c*(c2 - 3*d2))
    x4 = abs(4*c*d*(c2 - d2))
    H4 = abs(c*c*c2 - 6*c2*d2 + d2*d2)
    H0 = p**4
    xs = [abs(x1), abs(x2), abs(x3), abs(x4)]
    Hs = [abs(H0), abs(H1), abs(H2), abs(H3), abs(H4)]
    P = [(0, Hs[0]), (0, -Hs[0])]
    for i in range(4):
        x = xs[i]; H = Hs[i+1]
        P.append((x, H)); P.append((x, -H)); P.append((-x, H)); P.append((-x, -H))
    return P, xs, Hs

def crit(A, B):
    s = Fr(A*A, B*B)
    P = 9*s**3 - 53*s*s + 59*s - 7
    Q = 5*s*s - 22*s + 5
    R = s*s - 5*s + 2
    return (P > 0 and Q < 0) or (Q > 0 and R < 0)

def WD_exact(P):
    W, _ = brute(P, REPS)
    Rr = [(a-b, a+b) for (a, b) in P]
    D, _ = brute(Rr, REPS)
    return W, D

def WD_float(Pf):
    W, _ = brute(Pf, REPS)
    Rf = [(a-b, a+b) for (a, b) in Pf]
    D, _ = brute(Rf, REPS)
    return W, D

def sweep(Bmax, tlo, thi, label):
    n = 0; nfail = 0; mism = 0; fallback = 0; wstruct_bad = 0
    t0 = time.time()
    for B in range(1, Bmax+1):
        Alo = B if tlo == 1 else tlo*B  # t > tlo  (strict)
        Alo = Alo + 1
        Ahi = thi*B
        for A in range(Alo, Ahi+1):
            if gcd(A, B) != 1:
                continue
            n += 1
            cf = crit(A, B)
            P, xs, Hs = pts_int(A, B)
            Pf = [(float(a), float(b)) for (a, b) in P]
            maxc = max(max(abs(a), abs(b)) for (a, b) in P)
            Wf, Df = WD_float(Pf)
            if abs(Df - Wf) > maxc * 1e-5:
                mf = False  # exact spans are integers; gap above threshold certifies D != W
            else:
                fallback += 1
                W, D = WD_exact(P)
                mf = (D == W)
            if mf:
                nfail += 1
                if cf:  # criterion agrees; verify winner-structure claim
                    s2 = Fr(A*A, B*B)
                    if s2 < Fr(2):  # interval 1: (1, beta4), beta4^2 ~ 1.297
                        ok = (W == 2*xs[3])
                    else:          # interval 2
                        ok = (W == 2*max(xs[2], xs[3]))
                    if not ok:
                        wstruct_bad += 1
                        print("WSTRUCT BAD", A, B, W, xs)
            if mf != cf:
                mism += 1
                print("MISMATCH", A, B, "model_fail=", mf, "crit=", cf)
    print("%s: points=%d failures=%d mismatches=%d fallbacks=%d wstruct_bad=%d  (%.1fs)" %
          (label, n, nfail, mism, fallback, wstruct_bad, time.time()-t0))
    return {"label": label, "points": n, "failures": nfail, "mismatches": mism,
            "fallbacks": fallback, "wstruct_bad": wstruct_bad}

def main():
    print("canonical reps:", len(REPS))
    res = []
    res.append(sweep(48, 1, 3, "farey B<=48 t in (1,3]"))
    res.append(sweep(12, 3, 30, "farey B<=12 t in (3,30]"))
    ok = all(r["mismatches"] == 0 and r["wstruct_bad"] == 0 for r in res)
    json.dump(res, open("k4farey.json", "w"), indent=1)
    print("K4FAREY " + ("OK" if ok else "FAILED"))

if __name__ == "__main__":
    main()
