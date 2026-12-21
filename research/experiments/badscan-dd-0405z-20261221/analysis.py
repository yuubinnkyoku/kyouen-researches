#!/usr/bin/env python3
# analysis.py - Diophantine structure of BAD_c/BAD_s fires (inhomogeneous approximation).
# Constants (K2756 追補2, closed forms):
#   t*   = (pi/4 + asin(1-sqrt2))/2        ~= 0.179159789
#   a*   = pi/(4t*)                          ~= 4.383785949
#   c0   = a* + 3/4 + a* sin(pi/4+t*) cos t* / (2 sin(pi/4+2t*))  ~= 7.081159000
#   chi0 = a* + 1  (EXACT trig identity)
#   real gap = c0 - chi0 = a* sin(pi/4+t*)cos t*/(2 sin(pi/4+2t*)) - 1/4  ~= 1.697
# First-order crossing: x_lo(j) = a* j + c0 + O(1/j)  (K_lo' = floor of true crossing),
# eta/s1 ~ frac(x_lo); fire needs 1 - frac(x_lo) < window/s1 = O(1/j):
#   c-side window 1-cos(7u/4) <= 49u^2/32, s-side 1-cos(3u/4) <= 9u^2/32,
#   s1 ~ |dT_lo/dk| ~ F'(t*) t*/k = O(1/j)  => threshold ~ const/j.
# Fires are inhomogeneous-approximation events: ||a* j + c0 - nearest integer|| < O(1/j)
# with the fractional part just below 1. This script:
#   mode 0: 60-digit constants + CF(a*) + fire table (needs verified K_lo'/eta from stdin args)
#   mode 1: double candidate scan j<=J: 1-frac(a*j+c0) < C/j, exact-ish BAD recheck
from decimal import Decimal, getcontext
import math

getcontext().prec = 70
D = Decimal


def d_sqrt2():
    x = D(1)
    for _ in range(200):
        x = (x + 2 / x) / 2
    return x


def d_asin(x):
    # asin(x) = atan(x/sqrt(1-x^2))
    s = d_sqrt(1 - x * x)
    return atan_pade(x / s)


def d_sqrt(x):
    x = +x
    g = D(str(math.sqrt(float(x))))
    for _ in range(60):
        g = (g + x / g) / 2
    return g


ZERO = D(0)


def atan_pade(x):
    # robust: atan via repeated halving then Taylor, then double back with
    # atan(2y) = 2 atan(y) / (1 - y^2)  is wrong; use atan(2y)=atan(y)+atan(y/(1+y^2... )
    # simpler: use identity atan(x) = 2*atan(x/(1+sqrt(1+x^2))) applied in reverse via
    # atan(2y) = 2*atan(y) - atan(y^2*2y/(1+...)) -> too messy. Instead:
    # direct Taylor with reduction to |x|<0.5 using atan(x)=2atan(x/(1+sqrt(1+x^2)))
    y = +x
    red = 0
    while abs(y) > D("0.01"):
        y = y / (1 + d_sqrt(1 + y * y))
        red += 1
    term = y
    s = ZERO
    n = 0
    while True:
        n += 1
        s = s + term if n % 2 == 1 else s - term
        nxt = term * y * y * (2 * n - 1) / (2 * n + 1)
        if abs(nxt) < D(10) ** -69:
            break
        term = nxt
    # undo reduction: atan(y) -> atan(2y/(1-y^2))... correct inverse of
    # y' = y/(1+sqrt(1+y^2)) is: tan(2a) = 2t/(1-t^2) where t=tan(a).
    return s * (2 ** red)


def compute_constants():
    sqrt2 = d_sqrt2()
    # Machin: pi/4 = 4 atan(1/5) - atan(1/239)
    pi4 = 4 * atan_pade(D(1) / 5) - atan_pade(D(1) / 239)
    pi = 4 * pi4
    asin_arg = 1 - sqrt2  # ~ -0.4142
    asin_v = d_asin(asin_arg)
    tstar = (pi4 + asin_v) / 2
    astar = pi / (4 * tstar)
    s1_ = d_sqrt(D(1) / 2)  # sin(pi/4) - not needed directly
    sin_qt = d_sin(pi4 + tstar)
    cos_t = d_cos(tstar)
    sin_q2t = d_sin(pi4 + 2 * tstar)
    c0 = astar + D(3) / 4 + astar * sin_qt * cos_t / (2 * sin_q2t)
    chi0 = astar + 1
    gap = c0 - chi0
    return pi, tstar, astar, c0, chi0, gap


def d_sin(x):
    x = +x
    t = x
    s = ZERO
    n = 0
    xx = x * x
    while True:
        s += t
        n += 1
        t = -t * xx / (D(2 * n) * D(2 * n + 1))
        if abs(t) < D(10) ** -69 and n > 3:
            break
    return s


def d_cos(x):
    x = +x
    t = D(1)
    s = ZERO
    n = 0
    xx = x * x
    while True:
        s += t
        n += 1
        t = -t * xx / (D(2 * n - 1) * D(2 * n))
        if abs(t) < D(10) ** -69 and n > 3:
            break
    return s


def cf(x, nterms):
    # continued fraction of positive Decimal, returns [a0, a1, ...]
    vals = []
    r = +x
    for _ in range(nterms):
        a = int(r)
        vals.append(a)
        r = 1 / (r - a)
    return vals


def convergents(cfvals, n):
    pairs = []
    h0, h1, k0, k1 = 0, 1, 1, 0
    for a in cfvals[:n]:
        h0, h1 = h1, a * h1 + h0
        k0, k1 = k1, a * k1 + k0
        pairs.append((h1, k1))
    return pairs


def mode0():
    pi, tstar, astar, c0, chi0, gap = compute_constants()
    print(f"pi      = {str(pi)[:55]}")
    print(f"t*      = {str(tstar)[:55]}")
    print(f"alpha*  = {str(astar)[:55]}")
    print(f"c0      = {str(c0)[:55]}")
    print(f"chi0    = {str(chi0)[:55]}  (= alpha*+1 EXACT)")
    print(f"c0-chi0 = {str(gap)[:55]}  (real gap)")
    cfv = cf(astar, 40)
    print(f"CF(alpha*) = {cfv}")
    convs = convergents(cfv, 40)
    print("convergents (p/q):")
    line = []
    for p, q in convs:
        line.append(f"{p}/{q}")
    print("  " + " ".join(line))
    # fire table: j, K_lo', eta/s1 (given), first-order frac
    fires = [
        (375, 1650, "0.9983934972", "BAD_c FIRE"),
        (5013, 21982, "0.9999320645", "BAD_c FIRE"),
        (52404, 229734, "0.9999932842", "BAD_c FIRE"),
        (2781506, 12193533, "0.9999999882", "BAD_s FIRE (NEW)"),
        (1156027, 5067781, "0.9999997720", "s-graze non-fire"),
        (17216060, 75471528, "0.9999998175", "c near-miss non-fire"),
        (12404542, 54378863, "0.9999999477", "s near-miss non-fire"),
        (4406985, 19319285, "0.9999998539", "s near-miss non-fire"),
        (9218503, 40411950, "0.9999998139", "c near-miss non-fire"),
        (19181152, 84086071, "0.6973730255", "birth-cover min (gap=1)"),
    ]
    print("\nfire/near-miss table (first-order):")
    print("j          K_lo'     x_lo=a*j+c0      x_lo-K_lo'   eta/s1        1-eta/s1     j*(1-frac)")
    for j, klo, eta, tag in fires:
        xlo = astar * j + c0
        frac = xlo - klo
        eta_d = D(eta)
        print(f"{j:<11}{klo:<10}{str(xlo)[:16]:<16}{str(frac)[:12]:<13}{eta:<14}{str(1 - eta_d)[:12]:<13}{str(j * (1 - frac))[:10]:<12}{tag}")
    # inhomogeneous approximation quality: ||a*j + c0 - round|| * j
    print("\ninhomogeneous quality j*dist(a*j+c0, Z) (Minkowski-type, smaller=better):")
    for j, klo, eta, tag in fires:
        x = astar * j + c0
        d = abs(x - (x).to_integral_value(rounding="ROUND_HALF_UP"))
        print(f"  j={j:<11} j*dist = {str(j * d)[:14]:<16} {tag}")
    # CF denominator structure of fire j's
    print("\nfire j vs CF denominators:")
    for j, klo, eta, tag in fires:
        rel = []
        for p, q in convs:
            if q <= 2e7:
                rel.append(f"q={q}: j mod q={j % q}, j/q={j / q:.3f}")
        print(f"  j={j} ({tag}): " + "; ".join(rel[-4:]))


def mode1(J):
    pi, tstar, astar, c0, chi0, gap = compute_constants()
    a = float(astar)
    c = float(c0)
    # pure-python candidate scan (no numpy): eps_j = frac(a*j+c0), keep eps < 2/j
    cand = []
    for j in range(1, J + 1):
        eps = a * j + c
        eps -= int(eps)
        if eps < 2.0 / j:
            cand.append(j)
    frac = None
    # fires need x_lo just ABOVE an integer: frac(x_lo) in ((gamma-w)/j, gamma/j),
    # gamma ~= 0.94 (empirical 2nd-order correction), w_c = 0.66 / w_s = 0.12.
    # candidate net: frac < 2/j (covers the whole fire band with slack).
    print(f"J={J}: first-order candidates (frac(a*j+c0) < 2/j, above-integer side): {len(cand)}")
    # exact-ish BAD recheck in double for each candidate
    fires_c, fires_s, nearmiss = [], [], []
    for j in cand:
        # locate K_lo' by bisection (double)
        lo, hi = 2 * j + 5, int(5 * j + 100)
        while lo < hi:
            mid = (lo + hi) // 2
            if tLoD(j, mid) > 1:
                lo = mid + 1
            else:
                hi = mid
        klo = lo - 1
        k1 = klo + 1
        u1 = math.pi / (4 * k1 - 3)
        w1 = math.pi / (2 * k1 - 2)
        TL = tLoD(j, k1)
        TH = tHiD(j, k1)
        # d = T_lo - cos(thr): > 0 is the FIRE side (scan-dd.js convention)
        if klo % 2 == 0:
            d = TL - math.cos(7 * u1 / 4)
            mHi = math.cos(w1) - TH
            if d > 0 and mHi > 0:
                fires_c.append(j)
            elif -1e-9 < d <= 0:
                nearmiss.append((j, "c", d))
        else:
            d = TL - math.cos(3 * u1 / 4)
            mHi = math.cos(w1 / 2) - TH
            if d > 0 and mHi > 0:
                fires_s.append(j)
            elif -1e-9 < d <= 0:
                nearmiss.append((j, "s", d))
    print(f"double-recheck BAD_c fires: {fires_c}")
    print(f"double-recheck BAD_s fires: {fires_s}")
    print(f"near-misses (mLo > -1e-9, no fire): {nearmiss}")
    # candidate classification by eps*j (eps = frac(x_lo))
    pairs = sorted(((a * j + c - int(a * j + c)) * j, j) for j in cand)
    order = list(range(len(cand)))
    print("candidates sorted by eps*j (eps = frac(a*j+c0)); fire bands: c (0.28,0.94) even K_lo', s (0.82,0.94) odd K_lo':")
    for qq, j in pairs:
        # parity of K_lo' from double bisection
        lo, hi = 2 * j + 5, int(5 * j + 100)
        while lo < hi:
            mid = (lo + hi) // 2
            if tLoD(j, mid) > 1:
                lo = mid + 1
            else:
                hi = mid
        klo = lo - 1
        band = "c-band" if klo % 2 == 0 else "s-band"
        fired = j in fires_c or j in fires_s
        print(f"  j={j:<11} eps*j={qq:.4f}  K_lo' parity={'even' if klo%2==0 else 'odd '} {band:<8} {'FIRE' if fired else 'no-fire'}")


def tLoD(j, k):
    u = math.pi / (4 * k - 3)
    return math.cos(2 * u - math.pi / 4) + 2 * math.sin((j + 2) * u + math.pi / 4) * math.sin((2 * j + 1) * u / 2)


def tHiD(j, k):
    w = math.pi / (2 * k - 2)
    return math.cos(w - math.pi / 4) + 2 * math.sin((j + 2) * w / 2 + math.pi / 4) * math.sin(j * w / 2)


if __name__ == "__main__":
    import sys
    mode = sys.argv[1] if len(sys.argv) > 1 else "0"
    if mode == "0":
        mode0()
    else:
        mode1(int(mode))
