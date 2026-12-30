#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8190-caps-j4-global verifier.

Theorem M4' (universal, hand-proved; machine-checked here in exact
integer/Fraction arithmetic, stdlib only):

  For all t >= 4, 1 <= k <= t, real w >= 4:
    g_4(k) is non-increasing in w; strictly decreasing for k >= 2;
    identically -1 for k = 1. Moreover g_4(k) >= -4/4... = -1 with
    equality iff k = 1.

Proof skeleton (u = w-1 >= 3, Nu = t*u):
  h4 := g_4(k) + 1 = (k-1) * M4(t,k,u) / Qr,
        Qr = (Nu-k)(Nu-3)(Nu-k-1) > 0 on the domain.
  (i)  k = 1: h4 == 0 identically  (g_4(1) == -1).
  (ii) k >= 2: M4 > 0 on the domain (four-region coefficient positivity),
       hence h4 > 0, i.e. g_4(k) > -1.
  (iii) d h4/du = -t(k-1) * H4(t,k,u) / Qr^2,
       H4 > 0 on the domain (four-region coefficient positivity),
       hence dh4/du < 0 for k >= 2: g_4(k) strictly decreasing in w.
       (Equivalent polynomial identity: P'Qr - P Qr' = -t(k-1) H4,
        P = (k-1) M4.)

  Four regions covering {t>=4, 2<=k<=t, u>=3} with m = t-k:
    R1: m >= 3       -> k=2+a,  t=5+a+mm,        u=3+x   (a,mm,x >= 0)
    R2: m in {0,1,2} -> k=k0+aa, t=k0+aa+m0,     u=3+x
        with (m0,k0) in {(0,4),(1,3),(2,0+2)}            (aa,x >= 0)
  (t >= 4 <=> k >= 4-m0 is folded into k0 = max(2, 4-m0).)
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

# M4 monomials: (coeff, k-exp, t-exp, u-exp)
MM4 = [(-24, 0, 0, 0), (6, 0, 1, 0), (23, 0, 1, 1), (-7, 0, 2, 1), (-3, 0, 2, 2),
       (1, 0, 3, 2), (-3, 1, 0, 0), (2, 1, 1, 0), (-4, 1, 1, 1), (1, 1, 2, 1),
       (3, 2, 0, 0), (-1, 2, 1, 0)]
# H4 monomials (H4 = -G4_mine; positive on domain)
HM4 = [(-72, 0, 0, 0), (18, 0, 1, 0), (192, 0, 1, 1), (-48, 0, 2, 1), (-155, 0, 2, 2),
       (43, 0, 3, 2), (46, 0, 3, 3), (-14, 0, 4, 3), (-3, 0, 4, 4), (1, 0, 5, 4),
       (-108, 1, 0, 0), (27, 1, 1, 0), (102, 1, 1, 1), (-34, 1, 2, 1), (-18, 1, 2, 2),
       (9, 1, 3, 2), (-8, 1, 3, 3), (2, 1, 4, 3), (21, 2, 0, 0), (-1, 2, 1, 0),
       (-30, 2, 1, 1), (6, 2, 2, 1), (20, 2, 2, 2), (-6, 2, 3, 2), (6, 3, 0, 0),
       (-2, 3, 1, 0), (-12, 3, 1, 1), (4, 3, 2, 1), (3, 4, 0, 0), (-1, 4, 1, 0)]

def peval(mons, k, t, u):
    return sum(c * k**ek * t**et * u**eu for c, ek, et, eu in mons)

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
    res = {"H1": {}, "H2": {}, "H3": {}, "H4": {}, "H5": {}, "H6": {}, "meta": {}}

    def ok(gate, cond, detail=""):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append((gate, detail))

    # ---------------- H2/H3 proof core: four-region coefficient positivity
    kf1 = {(0, 0, 0): 2, (1, 0, 0): 1}
    tf1 = {(0, 0, 0): 5, (1, 0, 0): 1, (0, 1, 0): 1}
    uf1 = {(0, 0, 0): 3, (0, 0, 1): 1}
    regions = [("R1", kf1, tf1, uf1)]
    for m0, k0 in [(0, 4), (1, 3), (2, 2)]:
        kf = {(0, 0): k0, (1, 0): 1}
        tf = {(0, 0): k0 + m0, (1, 0): 1}
        uf = {(0, 0): 3, (0, 1): 1}
        regions.append((f"R2m{m0}", kf, tf, uf))
    for name, kf, tf, uf in regions:
        for label, mons, gate in [("M4", MM4, "H2"), ("H4", HM4, "H3")]:
            exp = expand_region(mons, kf, tf, uf)
            for m, c in exp.items():
                ok(gate, c >= 0, f"{name} {label} negative coeff {c} at {m}")
            ok(gate, exp.get((0,) * len(next(iter(exp))), 0) > 0,
               f"{name} {label} constant term not positive")
            res.setdefault(gate, {})[f"{name}_{label}"] = len(exp)

    # ---------------- H1: rational identity h4 = (k-1)M4/Qr on grid
    npts = 0
    for t in range(4, 26):
        for k in range(1, t + 1):
            for w in (4, 6, 9, 12):
                u = w - 1
                Nu = t * u
                Qr = (Nu - k) * (Nu - 3) * (Nu - k - 1)
                ok("H1", Qr > 0, f"Qr<=0 t={t},k={k},w={w}")
                Ph = (k - 1) * peval(MM4, k, t, u)
                gexact = Fraction(Fgen(4, k, t, w), C(t * (w - 1) - 3, k - 1))
                ok("H1", Fraction(Ph, Qr) == gexact + 1,
                   f"identity fail t={t},k={k},w={w}")
                npts += 1
    res["H1"]["grid_points"] = npts

    # ---------------- H3: derivative identity P'Qr - P Qr' = -t(k-1) H4
    for t in range(4, 16):
        for k in range(2, t + 1):
            for u in (3, 5, 8):
                Nu = t * u
                # M4 as quadratic in u: M4 = A u^2 + B u + Cc
                A = t**3 - 3 * t**2
                B = k * t**2 - 4 * k * t - 7 * t**2 + 23 * t
                Cc = (-k**2 * t + 3 * k**2 + 2 * k * t - 3 * k + 6 * t - 24)
                dM = 2 * A * u + B
                P = (k - 1) * (A * u * u + B * u + Cc)
                dP = (k - 1) * dM
                cs = [k, 3, k + 1]
                Qr = 1
                dQr = 0
                for i, ci in enumerate(cs):
                    prod_others = 1
                    for j, cj in enumerate(cs):
                        if j != i:
                            prod_others *= (Nu - cj)
                    dQr += t * prod_others
                    Qr *= (Nu - ci)
                Hv = peval(HM4, k, t, u)
                ok("H3", dP * Qr - P * dQr == -t * (k - 1) * Hv,
                   f"deriv identity fail t={t},k={k},u={u}")

    # ---------------- H4: derivative sign via closed form
    for t in range(4, 21):
        for k in range(1, t + 1):
            for u in (3, 4, 7, 15):
                Nu = t * u
                Qr = (Nu - k) * (Nu - 3) * (Nu - k - 1)
                Hv = peval(HM4, k, t, u)
                dh = Fraction(-t * (k - 1) * Hv, Qr * Qr)
                if k == 1:
                    ok("H4", dh == 0, f"dh!=0 k=1")
                else:
                    ok("H4", dh < 0, f"dh>=0 t={t},k={k},u={u}")

    # ---------------- H5: monotonicity regression (exact Fractions)
    ncmp = 0
    for t in range(4, 31):
        for k in range(1, t + 1):
            for w in range(4, 15):
                g1 = Fraction(Fgen(4, k, t, w), C(t * (w - 1) - 3, k - 1))
                g2 = Fraction(Fgen(4, k, t, w + 1), C(t * w - 3, k - 1))
                ok("H5", g2 <= g1, f"monotonicity fail t={t},k={k},w={w}")
                if k >= 2:
                    ok("H5", g2 < g1, f"strictness fail t={t},k={k},w={w}")
                ncmp += 1
    res["H5"]["comparisons"] = ncmp
    for (t, k, w) in [(40, 20, 20), (60, 7, 25), (80, 79, 12), (35, 35, 30)]:
        g1 = Fraction(Fgen(4, k, t, w), C(t * (w - 1) - 3, k - 1))
        g2 = Fraction(Fgen(4, k, t, w + 1), C(t * w - 3, k - 1))
        ok("H5", g2 < g1, f"spot fail t={t},k={k},w={w}")

    # ---------------- H6: h4 >= 0, equality iff k = 1
    for t in range(4, 26):
        for k in range(1, t + 1):
            for w in (4, 8):
                g = Fraction(Fgen(4, k, t, w), C(t * (w - 1) - 3, k - 1))
                h = g + 1
                if k == 1:
                    ok("H6", h == 0, f"h!=0 t={t},k=1,w={w}")
                else:
                    ok("H6", h > 0, f"h<=0 t={t},k={k},w={w}")

    dt = time.time() - t0
    res["meta"] = {"checks": checks, "failures": len(failures), "seconds": round(dt, 1),
                   "verifier": "verify_j4_global.py",
                   "exact": "all integer/Fraction arithmetic, stdlib only"}
    print(f"checks={checks} failures={len(failures)} time={dt:.1f}s")
    for name, detail in failures[:20]:
        print(f"FAIL {name}: {detail}")
    with open("output/output_j4_global.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1, ensure_ascii=False)
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
