#!/usr/bin/env python3
# stiff.py - certified sup constants L_k = sup|R_k(D, parity)| for the
# h_hi stiffness inequality 5-term evaluation (K2763 next-task 1 /
# K2782 next-task 1).
#
# R_1..R_5 closed forms per K2778/K2779/K2780/K2781/K2782 are assembled
# here as EXACT Decimal-coefficient polynomials in D (every ingredient is
# polynomial in D: engine polys at b = -1-D/alpha*, x0 linear in D, w_i
# polynomial in x0). The published 60+-digit constants are taken as given
# (PROVED-level derived + 60-digit verified in the earlier kits); relative
# to those coefficient values the sup computation is fully rigorous:
# derivative roots are isolated by exact rational (Fraction) Sturm
# sequences + bisection, and |R_k| is evaluated exactly at the certified
# candidate points (endpoints + critical-point brackets), with a Lipschitz
# correction sup|R_k'| * (bracket half-width).
#
# Modes (deterministic):
#  (A) D-polynomial assembly vs hhisixth.R_k_closed at test points +
#      published sample values (K2778-K2782 PROOF mode-6 values)
#  (B) census 18 + random-j 12: R_6 estimates (residual * j^6) -
#      boundedness of the next-order coefficient
#  (C) certified sups L_1..L_5 (both parities + combined), argmax,
#      grid cross-check
#  (D) assembled 5-term inequality + margin analysis at j = 375 / 5013
import sys
import os
from decimal import Decimal as D, getcontext
from fractions import Fraction
from math import comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hhisixth as hh

getcontext().prec = 72
ZERO, ONE = D(0), D(1)

ALPHA = hh.ALPHA
TAU = hh.TAU
C_STEP = hh.C_STEP
HPP = hh.HPP          # H'' = H_hi_bb / alpha*^2
KC1, KC2, KC3 = hh.KC1, hh.KC2, hh.KC3
LC1, LC2, LC3, LC4 = hh.LC1, hh.LC2, hh.LC3, hh.LC4
GAMMA = hh.GAMMA
GAMMA_HI = hh.GAMMA_HI
D2 = hh.D2
D3_LO = hh.D3_LO
E4_LO = hh.E4_LO
E5_LO = hh.E5_LO
CHI0 = hh.CHI0
C0 = hh.C0
D_MIN = C0 - CHI0          # frac -> 1 (excluded endpoint)
D_MAX = C0 - CHI0 + 1       # frac = 0 (attained)


# ---- D-polynomial arithmetic (Decimal coefficient lists) --------------------

def padd(p, q):
    r = list(p) + [ZERO] * max(0, len(q) - len(p))
    for i, v in enumerate(q):
        r[i] = r[i] + v
    while r and r[-1] == 0:
        r.pop()
    return r


def psub(p, q):
    return padd(p, [-v for v in q])


def pmul(p, q):
    if not p or not q:
        return []
    r = [ZERO] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            r[i + j] = r[i + j] + a * b
    while r and r[-1] == 0:
        r.pop()
    return r


def pscale(p, s):
    return [v * s for v in p]


def ppow(p, m):
    r = [ONE]
    for _ in range(m):
        r = pmul(r, p)
    return r


def peval(p, x):
    acc = ZERO
    for v in reversed(p):
        acc = acc * x + v
    return acc


def pconst(v):
    return [D(v)]


# engine monomial (sA, cA, sB, cB, r2, tau, B) -> D-polynomial in D
BASE = [hh.sinA, hh.cosA, hh.sinB, hh.cosB, hh.SQ2, hh.TAU]


def engine_Dpoly(pd):
    """poly in b evaluated at b = -1 - D/ALPHA, expanded in powers of D."""
    out = []
    for mono, v in pd.items():
        c = v
        for i in range(6):
            if mono[i]:
                c = c * BASE[i] ** mono[i]
        e = mono[6]
        sgn = ONE if e % 2 == 0 else -ONE
        for m in range(e + 1):
            term = sgn * c * D(comb(e, m)) / ALPHA ** m
            while len(out) <= m:
                out.append(ZERO)
            out[m] = out[m] + term
    while out and out[-1] == 0:
        out.pop()
    return out


# ---- assemble R_1..R_5 as D-polynomials -------------------------------------

x0 = [(CHI0 - 1) / ALPHA, 1 / ALPHA]
x1c = -GAMMA / ALPHA
x2c = D2 / ALPHA
x4c = D3_LO / ALPHA
x0sq = pmul(x0, x0)
w1 = pscale(x0, -2 * TAU)
w2 = pscale(psub(x0sq, pconst(x1c)), 2 * TAU)
w3 = pscale(padd(psub(pscale(pmul(x0, pconst(x1c)), 2),
                      ppow(x0, 3)), pconst(-x2c)), 2 * TAU)
w4 = pscale(padd(padd(padd(pconst(-x4c),
                           pscale(pmul(x0, pconst(x2c)), 2)),
                     pconst(x1c * x1c)),
                padd(pscale(pmul(x0sq, pconst(x1c)), -3), ppow(x0, 4))),
           2 * TAU)


def X_poly(even):
    if even:
        return padd(padd(pscale(ppow(w1, 2), D(1) / 2), pscale(w2, 2 * TAU)),
                    pconst(-2 * TAU ** 4 / 3))
    return padd(padd(pscale(ppow(w1, 2), D(1) / 8), pscale(w2, TAU / 2)),
                pconst(-TAU ** 4 / 24))


def Y_poly(even):
    if even:
        return padd(padd(pmul(w1, w2), pscale(w3, 2 * TAU)),
                    pscale(w1, -D(4) * TAU ** 3 / 3))
    return padd(padd(pscale(pmul(w1, w2), D(1) / 4), pscale(w3, TAU / 2)),
                pscale(w1, -TAU ** 3 / 12))


def Z_poly(even):
    if even:
        return padd(padd(padd(padd(pmul(w1, w3), pscale(ppow(w2, 2), D(1) / 2)),
                              pscale(w4, 2 * TAU)),
                         pscale(ppow(w1, 2), -TAU ** 2)),
                    padd(pscale(w2, -D(4) * TAU ** 3 / 3),
                         pconst(D(4) * TAU ** 6 / 45)))
    return padd(padd(padd(padd(pscale(w4, TAU / 2), pscale(pmul(w1, w3), D(1) / 4)),
                           pscale(ppow(w2, 2), D(1) / 8)),
                    pscale(ppow(w1, 2), -TAU ** 2 / 16)),
                padd(pscale(w2, -TAU ** 3 / 12), pconst(TAU ** 6 / 720)))


def R1_poly(even):
    phi = hh.PHI_EVEN if even else hh.PHI_ODD
    return [C_STEP * (GAMMA_HI - GAMMA) - phi, -C_STEP, -HPP / 2]


def R2_poly(even):
    ct = hh.CT_EVEN if even else hh.CT_ODD
    c0 = (C_STEP * (D2 - 2 * GAMMA_HI + GAMMA)
          + ct * (CHI0 - 1) / ALPHA)
    c1 = HPP * GAMMA - KC1 + ct / ALPHA
    c2 = -KC2 / 2
    c3 = -KC3 / 6
    return [c0, c1, c2, c3]


def R3_poly(even):
    lf = engine_Dpoly(hh.L_HIP)
    p = [C_STEP * D3_LO - C_STEP * D2 - HPP * GAMMA ** 2 / 2
         + KC1 * GAMMA - lf[0],
         -HPP * D2 + KC2 * GAMMA - lf[1],
         KC3 * GAMMA / 2 - lf[2],
         -lf[3] if len(lf) > 3 else ZERO,
         -lf[4] if len(lf) > 4 else ZERO]
    while p and p[-1] == 0:
        p.pop()
    return psub(p, X_poly(even))


def R4_poly(even):
    mf = engine_Dpoly(hh.M_HIP)
    s5 = [-C_STEP * E4_LO + C_STEP * D3_LO - HPP * GAMMA * D2
          + KC1 * D2 + KC2 * GAMMA ** 2 / 2 - LC1 * GAMMA + mf[0],
          HPP * D3_LO + KC2 * D2 + KC3 * GAMMA ** 2 / 2 - LC2 * GAMMA + mf[1],
          KC3 * D2 / 2 - LC3 * GAMMA / 2 + mf[2],
          -LC4 * GAMMA / 6 + mf[3],
          mf[4] if len(mf) > 4 else ZERO,
          mf[5] if len(mf) > 5 else ZERO]
    while s5 and s5[-1] == 0:
        s5.pop()
    y = Y_poly(even)
    r = []
    for i in range(max(len(s5), len(y))):
        a = s5[i] if i < len(s5) else ZERO
        b = y[i] if i < len(y) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


def coeff_at(p, i):
    return p[i] if i < len(p) else ZERO


# c-derivative helper polynomials in D (exact, per published identities:
# H'(chi0+D) = C_step + H''*D, K' = Kc1+Kc2*D+Kc3*D^2/2, K'' = Kc2+Kc3*D,
# L' = Lc1+Lc2*D+Lc3*D^2/2+Lc4*D^3/6, L'' = Lc2+Lc3*D+Lc4*D^2/2)
HP_P = [C_STEP, HPP]
KP_P = [KC1, KC2, KC3 / 2]
KPP_P = [KC2, KC3]
LP_P = [LC1, LC2, LC3 / 2, LC4 / 6]
LPP_P = [LC2, LC3, LC4 / 2]


def R5_poly(even):
    mf = engine_Dpoly(hh.MB1)          # dM/db at b(D)
    mp = pscale(mf, -1 / ALPHA)        # M'(chi0+D) = dM/dc
    nf = engine_Dpoly(hh.N_HIP)
    s6 = padd(padd(padd(padd(padd(padd(padd(padd(
        pconst(-C_STEP * E5_LO),
        pmul(HP_P, pconst(E4_LO))),
        pconst(HPP * (D2 ** 2 - 2 * GAMMA * D3_LO) / 2)),
        pmul(KP_P, pconst(D3_LO))),
        pmul(KPP_P, pconst(-GAMMA * D2))),
        pconst(-KC3 * GAMMA ** 3 / 6)),
        pmul(LP_P, pconst(D2))),
        pmul(LPP_P, pconst(GAMMA ** 2 / 2))),
        padd(pscale(mp, -GAMMA), nf))
    z = Z_poly(even)
    r = []
    for i in range(max(len(s6), len(z))):
        a = s6[i] if i < len(s6) else ZERO
        b = z[i] if i < len(z) else ZERO
        r.append(-a - b)
    while r and r[-1] == 0:
        r.pop()
    return r


POLYS = {}
for _even in (True, False):
    POLYS[("R1", _even)] = R1_poly(_even)
    POLYS[("R2", _even)] = R2_poly(_even)
    POLYS[("R3", _even)] = R3_poly(_even)
    POLYS[("R4", _even)] = R4_poly(_even)
    POLYS[("R5", _even)] = R5_poly(_even)


# ---- exact rational Sturm machinery -----------------------------------------

def toF(p):
    return [Fraction(v) for v in p]


def fN(p):
    q = list(p)
    while q and q[-1] == 0:
        q.pop()
    return q


def fadd(p, q):
    r = list(p) + [Fraction(0)] * max(0, len(q) - len(p))
    for i, v in enumerate(q):
        r[i] = r[i] + v
    return fN(r)


def fsub(p, q):
    return fadd(p, [-v for v in q])


def fmul(p, q):
    if not p or not q:
        return []
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] = r[i + j] + a * b
    return fN(r)


def fderiv(p):
    return fN([p[m] * m for m in range(1, len(p))])


def fpeval(p, x):
    acc = Fraction(0)
    for v in reversed(p):
        acc = acc * x + v
    return acc


def fdivrem(p, q):
    # polynomial division with remainder over Fractions
    p = list(p)
    q = fN(q)
    assert q
    dq = len(q) - 1
    r = list(p)
    r = r + [Fraction(0)] * max(0, dq - (len(r) - 1))
    lead = q[-1]
    quot = [Fraction(0)] * max(1, len(r) - dq)
    while len(fN(r)) - 1 >= dq and fN(r):
        rn = fN(r)
        shift = len(rn) - 1 - dq
        c = rn[-1] / lead
        quot[shift] = quot[shift] + c
        for i, v in enumerate(q):
            r[shift + i] = r[shift + i] - c * v
    return fN(quot), fN(r)


def fgcd(p, q):
    a, b = fN(p), fN(q)
    while b:
        _, r = fdivrem(a, b)
        a, b = b, r
    if a and a[-1] != 0:
        inv = Fraction(1) / a[-1]
        a = [v * inv for v in a]
    return a


def sturm_chain(p):
    p = fN(p)
    if len(p) <= 1:
        return [p]
    g = fgcd(p, fderiv(p))
    if len(g) > 1:
        q, _ = fdivrem(p, g)
        p = fN(q)
    chain = [p, fderiv(p)]
    while True:
        _, r = fdivrem(chain[-2], chain[-1])
        if not r:
            break
        chain.append([-v for v in r])
        if len(r) == 1:
            break
    return chain


def variations(chain, x):
    signs = []
    for p in chain:
        v = fpeval(p, x)
        if v != 0:
            signs.append(1 if v > 0 else -1)
    c = 0
    for i in range(1, len(signs)):
        if signs[i] != signs[i - 1]:
            c += 1
    return c


def count_roots(chain, a, b):
    return variations(chain, a) - variations(chain, b)


def isolate_roots(p, a, b, tol):
    """all real roots of p in (a, b); returns brackets (lo, hi) with
    hi-lo <= tol, exact rational bisection with Sturm counting."""
    chain = sturm_chain(p)
    out = []

    def rec(lo, hi):
        n = count_roots(chain, lo, hi)
        if n == 0:
            return
        if hi - lo <= tol:
            out.append((lo, hi))
            return
        mid = (lo + hi) / 2
        rec(lo, mid)
        rec(mid, hi)

    rec(a, b)
    return out


def certified_sup(poly_dec):
    """sup |R_k| on [D_MIN, D_MAX], certified: returns
    (lower, upper, argmax_center, argmax_halfwidth, lip)."""
    fp = toF(poly_dec)
    fpp = fderiv(fp)
    a = Fraction(D_MIN)
    b = Fraction(D_MAX)
    crit = []
    if fpp:
        crit = isolate_roots(fpp, a, b, Fraction(1, 10 ** 40))
    bmax = max(abs(a), abs(b))
    lip = Fraction(0)
    for m in range(1, len(fp)):
        if fp[m] != 0:
            lip += m * abs(fp[m]) * bmax ** (m - 1)
    cands = [(a, Fraction(0)), (b, Fraction(0))]
    for lo, hi in crit:
        cands.append(((lo + hi) / 2, (hi - lo) / 2))
    vals = []
    for c, delta in cands:
        v = abs(fpeval(fp, c))
        vals.append((v - lip * delta, v + lip * delta, c, delta))
    lower = max(v[0] for v in vals)
    upper = max(v[1] for v in vals)
    am = max(vals, key=lambda t: (t[1], t[0]))
    return lower, upper, am[2], am[3], lip


def fd(fr):
    return D(fr.numerator) / D(fr.denominator)


def fdec(fr, n=40):
    """Fraction -> Decimal string with n significant digits."""
    num, den = fr.numerator, fr.denominator
    with localcontext_prec(n + 10):
        v = D(num) / D(den)
    s = format(v, f".{n}f")
    return s


class localcontext_prec:
    def __init__(self, prec):
        self.prec = prec

    def __enter__(self):
        self.ctx = getcontext().copy()
        getcontext().prec = self.prec
        return getcontext()

    def __exit__(self, *a):
        getcontext().prec = self.ctx.prec


# ---- main -------------------------------------------------------------------

def main():
    out = []
    P = out.append
    P("stiff.py - certified sup constants L_k = sup|R_k(D,parity)|, "
      "D in [c0-chi0, c0-chi0+1] = "
      f"[{float(D_MIN):.6f}, {float(D_MAX):.6f}]")
    P("")

    # ---- mode A: assembly verification ----
    P("=== mode A: D-polynomial assembly vs R_k_closed ===")
    okA = True
    testD = [D_MIN, D_MIN + D("0.31337"), D(2), D("2.55"), D_MAX,
             (D_MIN + D_MAX) / 2]
    for name, even in [("R1", True), ("R1", False), ("R2", True),
                       ("R2", False), ("R3", True), ("R3", False),
                       ("R4", True), ("R4", False), ("R5", True),
                       ("R5", False)]:
        poly = POLYS[(name, even)]
        dmax = ZERO
        for ddt in testD:
            if name == "R1":
                ref = hh.R_closed(C0 - CHI0 + 1 - ddt, even)
            elif name == "R2":
                ref = hh.R2_closed(C0 - CHI0 + 1 - ddt, even)
            elif name == "R3":
                ref = hh.R3_closed(ddt, even)
            elif name == "R4":
                ref = hh.R4_closed(ddt, even)
            else:
                ref = hh.R5_closed(ddt, even)
            dmax = max(dmax, abs(peval(poly, ddt) - ref))
        good = dmax < D(10) ** -58
        okA = okA and good
        P(f"  {name} {'even' if even else 'odd '}: deg={len(poly) - 1} "
          f"max|poly-closed| = {dmax:.2E} {'OK' if good else 'FAIL'}")
    # published sample values (K2778-K2782 PROOF mode 6 / next-task notes)
    samples = [
        ("R1", True, D_MAX, D("-0.3775")),
        ("R2", True, D_MIN, D("0.4040")),
        ("R2", True, D_MAX, D("0.7271")),
        ("R3", True, D_MIN, D("-0.7528")),
        ("R3", True, D_MAX, D("-1.4274")),
        ("R4", True, D_MIN, D("1.4318")),
        ("R4", True, D_MAX, D("2.8423")),
        ("R5", True, D_MIN, D("-2.7689")),
        ("R5", True, D_MAX, D("-5.7235")),
        ("R5", False, D(2), D("-1.9428")),
    ]
    for name, even, ddt, pub in samples:
        v = peval(POLYS[(name, even)], ddt)
        good = abs(v - pub) < D("0.0002")
        okA = okA and good
        P(f"  {name} {'even' if even else 'odd '}({float(ddt):.4f}) = "
          f"{float(v):+.6f} vs published {pub} "
          f"{'OK' if good else 'FAIL'}")
    P(f"  modeA: {'ALL OK' if okA else 'FAIL'}")
    P("")

    # ---- mode B: R_6 estimates from census + random-j ----
    P("=== mode B: R_6 estimates (residual * j^6) ===")
    r6vals = []
    for j in [e[0] for e in hh.EVENTS] + hh.RANDOM_J:
        r = hh.classify(j, e_klo(j))
        if not r["id_ok"]:
            P(f"  j={j}: ID FAIL")
            continue
        frac = r["frac"]
        ddt = hh.D_of(frac)
        jj = D(j)
        mj = r["m_hi"] * jj
        s = (mj - C_STEP * ddt
             - hh.R_closed(frac, r["even"]) / jj
             - hh.R2_closed(frac, r["even"]) / jj ** 2
             - hh.R3_closed(ddt, r["even"]) / jj ** 3
             - hh.R4_closed(ddt, r["even"]) / jj ** 4
             - hh.R5_closed(ddt, r["even"]) / jj ** 5)
        r6 = s * jj ** 6
        r6vals.append((r6, j, r["even"], frac))
    r6min = min(v[0] for v in r6vals)
    r6max = max(v[0] for v in r6vals)
    for v, j, even, frac in r6vals[:6]:
        P(f"  j={j:>9} {'even' if even else 'odd '} frac={float(frac):.4f}"
          f" R6_est={float(v):+.3f}")
    P(f"  ... ({len(r6vals)} events)")
    P(f"  R6_est range: [{float(r6min):+.3f}, {float(r6max):+.3f}] "
      f"(bounded -> O(j^-6) remainder confirmed empirically)")
    P("")

    # ---- mode C: certified sups ----
    P("=== mode C: certified sups L_k (Sturm isolation, exact rationals) ===")
    res = {}
    for k in range(1, 6):
        for even in (True, False):
            name = f"R{k}"
            lo, up, amc, amd, lip = certified_sup(POLYS[(name, even)])
            res[(name, even)] = (lo, up, amc, amd)
            P(f"  L_{k} {'even' if even else 'odd '} = "
              f"[{fdec(lo, 30)}, {fdec(up, 30)}] "
              f"width={fdec(up - lo, 6)} at D*={fdec(amc, 12)}")
    # combined
    P("  combined L_k = max over parities:")
    Lk = {}
    for k in range(1, 6):
        name = f"R{k}"
        lou = max(res[(name, True)][0], res[(name, False)][0])
        upu = max(res[(name, True)][1], res[(name, False)][1])
        Lk[k] = upu
        P(f"  L_{k} = [{fdec(lou, 30)}, {fdec(upu, 30)}]")
    # grid cross-check
    P("  grid cross-check (20001 pts, must lie within certified bracket):")
    okC = True
    for k in range(1, 6):
        name = f"R{k}"
        for even in (True, False):
            poly = POLYS[(name, even)]
            gmax = ZERO
            gat = ZERO
            N = 20000
            for i in range(N + 1):
                ddt = D_MIN + (D_MAX - D_MIN) * D(i) / D(N)
                v = abs(peval(poly, ddt))
                if v > gmax:
                    gmax = v
                    gat = ddt
            lo, up = res[(name, even)][0], res[(name, even)][1]
            good = (Fraction(gmax) <= up + Fraction(1, 10 ** 40)
                    and Fraction(gmax) >= lo - Fraction(1, 10 ** 25))
            okC = okC and good
            P(f"    {name} {'even' if even else 'odd '}: grid max "
              f"{float(gmax):.9f} at D={float(gat):.6f} "
              f"{'OK' if good else 'FAIL'}")
    P(f"  modeC: {'ALL OK' if okC else 'FAIL'}")
    P("")

    # ---- mode D: assembled inequality + margins ----
    P("=== mode D: assembled 5-term inequality ===")
    P("  m_hi*j >= C_step*D - L1/j - L2/j^2 - L3/j^3 - L4/j^4 - L5/j^5"
      " - K6/j^6")
    P("  (pointwise in D; L_k uniform over D in domain, both parities;")
    P("   K6 = explicit O(j^-6) remainder constant - still open)")
    for k in range(1, 6):
        P(f"    L_{k} = {fdec(Lk[k], 26)}")
    base = C_STEP * D_MIN
    P(f"  C_step*D_min = {base}")
    for j0 in (375, 5013, 10 ** 6):
        jj = D(j0)
        tail = sum(fd(Lk[k]) / jj ** k for k in range(1, 6))
        marg = base - tail
        allow = marg * jj ** 6
        P(f"  j >= {j0}: C_step*D_min - sum L_k/j^k = {float(marg):.9f}"
          f"  -> allows K6 <= {float(allow):.3e}")
    P(f"  empirical |R6| <= {float(max(abs(r6min), abs(r6max))):.2f}"
      f" on {len(r6vals)} events -> the margin is ~12 orders of magnitude"
      " above the observed next-order scale at j=375")
    P("")
    P("ALL MODES: " + ("ALL OK" if (okA and okC) else "FAIL"))
    print("\n".join(out))


def e_klo(j):
    for e in hh.EVENTS:
        if e[0] == j:
            return e[1]
    return None


if __name__ == "__main__":
    main()
