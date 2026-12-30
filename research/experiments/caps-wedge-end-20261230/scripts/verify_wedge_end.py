#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8187-caps-wedge-end verifier.

Theorems (hand-proved; this script machine-corroborates):
  W1: Fixed w, t->inf with k=t, N=(w-1)t:  g_j(t) = A(w,j)*t + O(1),
      A(w,j) = rho^(j-3) + rho^(-2) - 2,  rho = (w-2)/(w-1).
  W2: A>0 => wedge continues in t (D_j >= 0 for large t);
      A<0 => wedge ends in t (D_j < 0 for large t).
  W3 (sign table, universal): j=4: A>0 for all w; j=5: A>0 for all w;
      w=4: A>0 for all j; j>=6, w>=5: A>0 <=> rho^(j-1) > 2rho^2 - 1,
      with w*(6)=7, w*(7)=w*(8)=5, w*(j>=9)=4.
  W4 (corollary): wedge columns tau_j(w) finite for all w when j in {4,5},
      restricted to w <= w*(j) when j >= 6.

All computations are exact (integers / Fractions). Standard library only.
"""
import json, sys, time
from fractions import Fraction
from math import comb

def C(n, k):
    if k < 0 or k > n or n < 0:
        return 0
    return comb(n, k)

def Fgen(j, k, t, w):
    """F^{(j)}(k) for the q-point / fixed-width caps board (K8185, regression-checked)."""
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1) - 2 * (t - 1) * C(N - 3, k - 1))

def D(j, t, w):
    """D_j(t, w) = F^{(j)}(t) - (j+7)."""
    return Fgen(j, t, t, w) - (j + 7)

def glev(j, t, w):
    """Normalized level g_j(t) = F^{(j)}(t) / C(N-3, t-1), exact Fraction."""
    N = t * (w - 1)
    return Fraction(Fgen(j, t, t, w), C(N - 3, t - 1))

def Acoef(w, j):
    """A(w,j) = rho^(j-3) + rho^(-2) - 2, exact Fraction."""
    rho = Fraction(w - 2, w - 1)
    return rho ** (j - 3) + rho ** (-2) - 2

def sgn(x):
    return (x > 0) - (x < 0)

def b_of(w):
    """K8186 conjecture N5 boundary for j=5: b(w) = w^2 - 3w + 7 + [w>=8]."""
    return w * w - 3 * w + 7 + (1 if w >= 8 else 0)

def main():
    t0 = time.time()
    checks = 0
    failures = []
    results = {"W1": [], "W2": [], "W3": {}, "W4": {}, "meta": {}}

    def ok(name, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((name, detail))

    # ---------------- W1: sign(D_j(3000,w)) == sign(A(w,j)), j=4..12 x w=4..15
    for j in range(4, 13):
        for w in range(4, 16):
            d = D(j, 3000, w)
            a = Acoef(w, j)
            ok("W1", sgn(d) == sgn(a), f"j={j},w={w}: sign(D)={sgn(d)} sign(A)={sgn(a)}")
            results["W1"].append({"j": j, "w": w, "signD3000": sgn(d), "signA": sgn(a)})

    # ---------------- W2: R(t) = g_j(t) - A*t converges (O(1))
    for j in range(4, 13):
        for w in (4, 8, 12):
            A = Acoef(w, j)
            Rs = {}
            for t in (500, 1000, 2000):
                R = glev(j, t, w) - A * t
                Rs[t] = float(R)
            d21 = abs(Rs[2000] - Rs[1000])
            d10 = abs(Rs[1000] - Rs[500])
            ok("W2a", abs(Rs[2000]) < 100, f"j={j},w={w}: |R(2000)|={abs(Rs[2000]):.4f} >= 100")
            ok("W2b", d21 < 0.05, f"j={j},w={w}: |R(2000)-R(1000)|={d21:.6f} >= 0.05")
            ok("W2c", d21 <= d10 + 0.002, f"j={j},w={w}: decay violated d21={d21:.6f} d10={d10:.6f}")
            results["W2"].append({"j": j, "w": w, "R500": Rs[500], "R1000": Rs[1000],
                                 "R2000": Rs[2000], "d21": d21, "d10": d10})

    # ---------------- W3: algebraic sign table (exact)
    # (i) j=4: A>0 for all w>=4  (equivalent: rho^3 - 2rho^2 + 1 > 0)
    for w in range(4, 61):
        rho = Fraction(w - 2, w - 1)
        ok("W3i", Acoef(w, 4) > 0, f"w={w}")
        ok("W3i-alg", rho ** 3 - 2 * rho * rho + 1 > 0, f"w={w}")
    # (ii) j=5: A = (rho - 1/rho)^2 > 0 for all w>=4
    for w in range(4, 61):
        rho = Fraction(w - 2, w - 1)
        ok("W3ii", Acoef(w, 5) > 0, f"w={w}")
        ok("W3ii-alg", Acoef(w, 5) == (rho - 1 / rho) ** 2, f"w={w}")
    # (iii) w=4: A>0 for all j>=4  (rho=2/3)
    for j in range(4, 41):
        ok("W3iii", Acoef(4, j) > 0, f"j={j}")
    # (iv) j>=6: A>0 <=> rho^(j-1) > 2rho^2 - 1 ; threshold table w*(j)
    for j in range(6, 31):
        for w in range(4, 61):
            rho = Fraction(w - 2, w - 1)
            lhs = rho ** (j - 1)
            rhs = 2 * rho * rho - 1
            ok("W3iv-equiv", (Acoef(w, j) > 0) == (lhs > rhs), f"j={j},w={w}")
        wstar = max([w for w in range(4, 61) if Acoef(w, j) > 0] + [0])
        expected = {6: 7, 7: 5, 8: 5}.get(j, 4)
        ok("W3iv-table", wstar == expected, f"j={j}: w*={wstar} expected {expected}")
        results["W3"][str(j)] = wstar

    # ---------------- W4: tau sweeps (exact integer D_j)
    # j=4: tau_4(w) = w+1 for w=4..12 (K8185 T4A regression)
    for w in range(4, 13):
        tau = None
        for t in range(4, 61):
            if D(4, t, w) >= 0:
                tau = t
                break
        ok("W4-j4", tau == w + 1, f"w={w}: tau4={tau} expected {w+1}")
        results["W4"].setdefault("4", {})[str(w)] = tau
    # j=5: tau_5(w) = b(w)+1 for w=4..16 (K8186 conjecture N5 regression)
    for w in range(4, 17):
        tau = None
        for t in range(5, 351):
            if D(5, t, w) >= 0:
                tau = t
                break
        ok("W4-j5", tau == b_of(w) + 1, f"w={w}: tau5={tau} expected {b_of(w)+1}")
        results["W4"].setdefault("5", {})[str(w)] = tau
    # j=6..10: known tau values; None (all-negative) for w > w*(j) up to scan limit
    known = {6: {4: 20, 5: 43, 6: 104, 7: 393},
             7: {4: 30, 5: 117},
             8: {4: 42, 5: 876},
             9: {4: 54},
             10: {4: 67}}
    for j in range(6, 11):
        for w in range(4, 13):
            limit = 1000 if (j, w) == (8, 5) else 800
            tau = None
            for t in range(j, limit + 1):
                if D(j, t, w) >= 0:
                    tau = t
                    break
            if w in known[j]:
                ok("W4-tau", tau == known[j][w], f"j={j},w={w}: tau={tau} expected {known[j][w]}")
            else:
                ok("W4-none", tau is None, f"j={j},w={w}: island at t={tau} below {limit} (w>w*)")
            results["W4"].setdefault(str(j), {})[str(w)] = tau

    # ---------------- summary
    dt = time.time() - t0
    results["meta"] = {"checks": checks, "failures": len(failures),
                       "seconds": round(dt, 1), "verifier": "verify_wedge_end.py",
                       "exact": "all computations integer/Fraction, stdlib only"}
    print(f"checks={checks} failures={len(failures)} time={dt:.1f}s")
    for name, detail in failures[:20]:
        print(f"FAIL {name}: {detail}")
    with open("output/output_wedge_end.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=1, ensure_ascii=False)
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
