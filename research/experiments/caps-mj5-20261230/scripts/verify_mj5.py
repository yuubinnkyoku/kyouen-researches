#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8189-caps-mj5 verifier.

Theorem M5 (universal, hand-proved; this script machine-checks every ingredient
in exact integer/Fraction arithmetic, stdlib only):

  For all t >= 5, 1 <= k <= t, w >= 4 (real w):
    g_5(k) is non-increasing in w; strictly decreasing for k >= 3;
    identically -4 for k in {1,2}. Moreover g_5(k) >= -4 with equality
    iff k <= 2.

Proof skeleton (u = w-1 >= 3, Nu = t*u):
  h := g_5(k) + 4 = k(k-1)(k-2) * M(t,k,u) / Qh,
       Qh = k(Nu-k)(Nu-4)(Nu-3)(Nu-k-1) > 0 on the domain.
  (i)  k in {1,2}: h == 0 identically.
  (ii) k >= 3: M > 0 on the domain  (four-region coefficient positivity),
       hence h > 0, i.e. g_5(k) > -4.
  (iii) d h/du = -t(k-1)(k-2) * G(t,k,u) / D,
       D = (Nu-k)^2 (Nu-4)^2 (Nu-3)^2 (Nu-k-1)^2 > 0,
       equivalently  Ph'Qh - PhQh' = -k^2 t (k-1)(k-2) G  with Ph = k(k-1)(k-2)M.
       G > 0 on the domain (four-region coefficient positivity),
       hence dh/du < 0 for k >= 3: g_5(k) strictly decreasing in w.

  Four regions covering {t>=5, 3<=k<=t, u>=3} with m = t-k:
    R1: m >= 3        -> k=3+a, t=6+a+mm, u=3+x        (a,mm,x >= 0)
    R2: m in {0,1,2}  -> k=3+a0+aa, t=3+a0+aa+m0, u=3+x
        with (m0,a0) in {(0,2),(1,1),(2,0)}            (aa,x >= 0)
  In each region, M and G expand with all coefficients >= 0 and a positive
  constant term (implemented here in pure integer arithmetic).
"""
import json, sys, time
from fractions import Fraction
from math import comb

def C(n, k):
    return comb(n, k) if 0 <= k <= n else 0

def Fgen(j, k, t, w):
    N = t * (w - 1)
    return (2 * C(N - j, k) + (t - 1) * C(N - j, k - 1) + 2 * C(N - 1, k)
            - 4 * C(N - 3, k) + (t - j) * C(N - 1, k - 1) - 2 * (t - 1) * C(N - 3, k - 1))

# M(t,k,u) monomials: (coeff, k-exp, t-exp, u-exp)
MM = [(1, 2, 1, 0), (-3, 2, 0, 0), (-4, 1, 2, 1), (14, 1, 1, 1), (9, 1, 1, 0),
      (-35, 1, 0, 0), (4, 0, 3, 2), (-16, 0, 2, 2), (-16, 0, 2, 1), (70, 0, 1, 1),
      (12, 0, 1, 0), (-60, 0, 0, 0)]
# G(t,k,u) monomials
GM = [(720, 0, 0, 0), (-144, 0, 1, 0), (-2280, 0, 1, 1), (456, 0, 2, 1), (2578, 0, 2, 2),
      (-544, 0, 3, 2), (-1360, 0, 3, 3), (304, 0, 4, 3), (338, 0, 4, 4), (-80, 0, 5, 4),
      (-32, 0, 5, 5), (8, 0, 6, 5), (1440, 1, 0, 0), (-288, 1, 1, 0), (-2746, 1, 1, 1),
      (606, 1, 2, 1), (2020, 1, 2, 2), (-480, 1, 3, 2), (-644, 1, 3, 3), (164, 1, 4, 3),
      (74, 1, 4, 4), (-20, 1, 5, 4), (533, 2, 0, 0), (-135, 2, 1, 0), (-900, 2, 1, 1),
      (236, 2, 2, 1), (450, 2, 2, 2), (-126, 2, 3, 2), (-68, 2, 3, 3), (20, 2, 4, 3),
      (170, 3, 0, 0), (-46, 3, 1, 0), (-160, 3, 1, 1), (48, 3, 2, 1), (32, 3, 2, 2),
      (-10, 3, 3, 2), (21, 4, 0, 0), (-7, 4, 1, 0), (-6, 4, 1, 1), (2, 4, 2, 1)]

def peval(mons, k, t, u):
    return sum(c * k**ek * t**et * u**eu for c, ek, et, eu in mons)

# ---------- tiny exact multivariate polynomial engine ----------
def padd(p, q):
    r = dict(p)
    for m, c in q.items():
        r[m] = r.get(m, 0) + c
    return r

def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            r[m] = r.get(m, 0) + c1 * c2
    return r

def ppow(p, n):
    nv = len(next(iter(p)))
    r = {(0,) * nv: 1}
    for _ in range(n):
        r = pmul(r, p)
    return r

def expand_region(mons, kf, tf, uf):
    acc = {}
    for c, ek, et, eu in mons:
        term = ppow(kf, ek)
        term = pmul(term, ppow(tf, et))
        term = pmul(term, ppow(uf, eu))
        acc = padd(acc, {m: c * v for m, v in term.items()})
    return acc

def main():
    t0 = time.time()
    checks = 0
    failures = []
    res = {"J1": {}, "J2": {}, "J3": {}, "J4": {}, "J5": {}, "J6": {}, "meta": {}}

    def ok(gate, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((gate, detail))

    # ---------------- J2/J3 proof core: four-region coefficient positivity
    kf1 = {(0, 0, 0): 3, (1, 0, 0): 1}
    tf1 = {(0, 0, 0): 6, (1, 0, 0): 1, (0, 1, 0): 1}
    uf1 = {(0, 0, 0): 3, (0, 0, 1): 1}
    regions = [("R1", kf1, tf1, uf1)]
    for m0, a0 in [(0, 2), (1, 1), (2, 0)]:
        kf = {(0, 0): 3 + a0, (1, 0): 1}
        tf = {(0, 0): 3 + a0 + m0, (1, 0): 1}
        uf = {(0, 0): 3, (0, 1): 1}
        regions.append((f"R2m{m0}", kf, tf, uf))
    for name, kf, tf, uf in regions:
        for label, mons, gate in [("M", MM, "J2"), ("G", GM, "J3")]:
            exp = expand_region(mons, kf, tf, uf)
            for m, c in exp.items():
                ok(gate, c >= 0, f"{name} {label} negative coeff {c} at {m}")
            ok(gate, exp.get((0,) * len(next(iter(exp))), 0) > 0,
               f"{name} {label} constant term not positive")
            res.setdefault(gate, {})[f"{name}_{label}"] = len(exp)

    # ---------------- J1: rational identity h = k(k-1)(k-2)M/Qh on grid
    npts = 0
    for t in range(5, 26):
        for k in range(1, t + 1):
            for w in (4, 6, 9, 12):
                u = w - 1
                Nu = t * u
                Qh = k * (Nu - k) * (Nu - 4) * (Nu - 3) * (Nu - k - 1)
                ok("J1", Qh > 0, f"Qh<=0 t={t},k={k},w={w}")
                Ph = k * (k - 1) * (k - 2) * peval(MM, k, t, u)
                gexact = Fraction(Fgen(5, k, t, w), C(t * (w - 1) - 3, k - 1))
                ok("J1", Fraction(Ph, Qh) == gexact + 4,
                   f"identity fail t={t},k={k},w={w}")
                npts += 1
    res["J1"]["grid_points"] = npts

    # ---------------- J3: derivative identity Ph'Qh - PhQh' = -k^2 t (k-1)(k-2) G
    for t in range(5, 16):
        for k in range(3, t + 1):
            for u in (3, 5, 8):
                Nu = t * u
                A = 4 * t**3 - 16 * t**2
                B = -4 * k * t**2 + 14 * k * t - 16 * t**2 + 70 * t
                Cc = (k**2 * t - 3 * k**2 + 9 * k * t - 35 * k + 12 * t - 60)
                dM = 2 * A * u + B
                Ph = k * (k - 1) * (k - 2) * (A * u * u + B * u + Cc)
                dPh = k * (k - 1) * (k - 2) * dM
                cs = [k, 4, 3, k + 1]
                Qh = k
                dQh = 0
                for i, ci in enumerate(cs):
                    prod_others = 1
                    for j, cj in enumerate(cs):
                        if j != i:
                            prod_others *= (Nu - cj)
                    dQh += k * t * prod_others
                    Qh *= (Nu - ci)
                Gv = peval(GM, k, t, u)
                ok("J3", dPh * Qh - Ph * dQh == -k * k * t * (k - 1) * (k - 2) * Gv,
                   f"deriv identity fail t={t},k={k},u={u}")

    # ---------------- J4: derivative sign via closed form
    for t in range(5, 21):
        for k in range(1, t + 1):
            for u in (3, 4, 7, 15):
                Nu = t * u
                D = (Nu - k)**2 * (Nu - 4)**2 * (Nu - 3)**2 * (Nu - k - 1)**2
                Gv = peval(GM, k, t, u)
                dh = Fraction(-t * (k - 1) * (k - 2) * Gv, D)
                if k <= 2:
                    ok("J4", dh == 0, f"dh!=0 k={k}")
                else:
                    ok("J4", dh < 0, f"dh>=0 t={t},k={k},u={u}")

    # ---------------- J5: monotonicity regression (exact Fractions)
    ncmp = 0
    for t in range(5, 31):
        for k in range(1, t + 1):
            for w in range(4, 15):
                g1 = Fraction(Fgen(5, k, t, w), C(t * (w - 1) - 3, k - 1))
                g2 = Fraction(Fgen(5, k, t, w + 1), C(t * w - 3, k - 1))
                ok("J5", g2 <= g1, f"monotonicity fail t={t},k={k},w={w}")
                if k >= 3:
                    ok("J5", g2 < g1, f"strictness fail t={t},k={k},w={w}")
                ncmp += 1
    res["J5"]["comparisons"] = ncmp
    for (t, k, w) in [(40, 20, 20), (60, 7, 25), (80, 79, 12), (35, 35, 30)]:
        g1 = Fraction(Fgen(5, k, t, w), C(t * (w - 1) - 3, k - 1))
        g2 = Fraction(Fgen(5, k, t, w + 1), C(t * w - 3, k - 1))
        ok("J5", g2 < g1, f"spot fail t={t},k={k},w={w}")

    # ---------------- J6: h >= 0, equality iff k <= 2 (N3(i) regression)
    for t in range(5, 26):
        for k in range(1, t + 1):
            for w in (4, 8):
                g = Fraction(Fgen(5, k, t, w), C(t * (w - 1) - 3, k - 1))
                h = g + 4
                if k <= 2:
                    ok("J6", h == 0, f"h!=0 t={t},k={k},w={w}")
                else:
                    ok("J6", h > 0, f"h<=0 t={t},k={k},w={w}")

    dt = time.time() - t0
    res["meta"] = {"checks": checks, "failures": len(failures), "seconds": round(dt, 1),
                   "verifier": "verify_mj5.py",
                   "exact": "all integer/Fraction arithmetic, stdlib only"}
    print(f"checks={checks} failures={len(failures)} time={dt:.1f}s")
    for name, detail in failures[:20]:
        print(f"FAIL {name}: {detail}")
    with open("output/output_mj5.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
