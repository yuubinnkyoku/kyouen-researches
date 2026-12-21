#!/usr/bin/env python3
# engine11.py - mechanical series expansion of T_hi and T_lo to O(j^-11).
# Eleventh-order extension of engine10.py (K2787 kit). Coefficients are
# multivariate polynomials in (sA, cA, sB, cB, r2, tau, b) over Decimal;
# series in x = 1/j up to x^11. Two builders:
#   T_hi(j,k) = cos(w-pi/4) + 2 sin((j+2)w/2+pi/4) sin(jw/2),  w = pi/(2k-2)
#   T_lo(j,k) = cos(2u-pi/4) + 2 sin((j+2)u+pi/4) sin((2j+1)u/2), u = pi/(4k-3)
# with k = alpha*j + c, b = b_w = (1-c)/alpha* (T_hi) / b = (3-4c)/(4alpha*)
# (T_lo), both satisfying w = (2tau/j)(1+b/j+b^2/j^2+b^3/j^3+b^4/j^4) resp.
# u = (tau/j)(1+b/j+...).
from decimal import Decimal, getcontext

getcontext().prec = 80
D = Decimal

SYMS = 7
ORD = 12  # series length: x^0..x^11


def mono(**kw):
    e = [0]*SYMS
    idx = {"sA":0, "cA":1, "sB":2, "cB":3, "r2":4, "tau":5, "B":6}
    for k, v in kw.items():
        e[idx[k]] = v
    return tuple(e)

SA, CA = {mono(sA=1): D(1)}, {mono(cA=1): D(1)}
SB, CB = {mono(sB=1): D(1)}, {mono(cB=1): D(1)}
R2, TAU = {mono(r2=1): D(1)}, {mono(tau=1): D(1)}
BSYM = {mono(B=1): D(1)}


def padd(p, q):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, D(0)) + v
        if r[k] == 0:
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(a+b for a, b in zip(k1, k2))
            r[k] = r.get(k, D(0)) + v1*v2
    return {k: v for k, v in r.items() if v != 0}


def pscale(p, s):
    return {k: v*s for k, v in p.items() if v*s != 0}


def psub(p, q):
    return padd(p, pscale(q, D(-1)))


def const(v):
    return {tuple([0]*SYMS): D(v)}


def s_const(p):
    return [dict(p) if p else {}] + [{}]*(ORD-1)


def sadd(s, t):
    return [padd(s[i], t[i]) for i in range(ORD)]


def ssub(s, t):
    return [psub(s[i], t[i]) if t[i] else dict(s[i]) for i in range(ORD)]


def smul(s, t):
    out = [{} for _ in range(ORD)]
    for i in range(ORD):
        if not s[i]:
            continue
        for j in range(ORD-i):
            if t[j]:
                out[i+j] = padd(out[i+j], pmul(s[i], t[j]))
    return out


def sscale(s, p):
    return [pmul(s[i], p) if s[i] else {} for i in range(ORD)]


def sin_cos_of_small(delta):
    """sin(delta), cos(delta) to x^11 for delta = O(x) (no constant term)."""
    d2 = smul(delta, delta)
    d3 = smul(d2, delta)
    d4 = smul(d2, d2)
    d5 = smul(d4, delta)
    d6 = smul(d5, delta)
    d7 = smul(d6, delta)
    d8 = smul(d4, d4)
    d9 = smul(d8, delta)
    d10 = smul(d9, delta)
    d11 = smul(d10, delta)
    # sin = d - d^3/6 + d^5/120 - d^7/5040 + d^9/362880 - d^11/39916800
    # (d^11 = O(x^11) is NEW at eleventh order, coefficient -1/39916800);
    # cos = 1 - d^2/2 + d^4/24 - d^6/720 + d^8/40320 - d^10/3628800
    # (d^10 = O(x^10) already in engine10; d^12 = O(x^12) is beyond x^11,
    # so cos is UNCHANGED from engine10 -- do not add +d^12/479001600 here)
    sin_d = sadd(sadd(delta, sscale(d3, const(D(-1)/D(6)))),
                 sadd(sscale(d5, const(D(1)/D(120))),
                      sadd(sscale(d7, const(D(-1)/D(5040))),
                           sadd(sscale(d9, const(D(1)/D(362880))),
                                sscale(d11, const(D(-1)/D(39916800)))))))
    cos_d = sadd(sadd(sadd(s_const(const(1)), sscale(d4, const(D(1)/D(24)))),
                      sscale(d2, const(D(-1)/D(2)))),
                 sscale(d6, const(D(-1)/D(720))))
    cos_d = sadd(cos_d, sscale(d8, const(D(1)/D(40320))))
    cos_d = sadd(cos_d, sscale(d10, const(D(-1)/D(3628800))))
    return sin_d, cos_d


def sin_of(sin_a, cos_a, delta):
    sin_d, cos_d = sin_cos_of_small(delta)
    return sadd(sscale(cos_d, sin_a), sscale(sin_d, cos_a))


def _geom_series(tau_poly):
    """tau*(1 + Bx + ... + B^11x^11) as arg series."""
    s = [tau_poly] + [{} for _ in range(11)]
    s[1] = pmul(tau_poly, BSYM)
    s[2] = pmul(tau_poly, pmul(BSYM, BSYM))
    s[3] = pmul(tau_poly, pmul(BSYM, pmul(BSYM, BSYM)))
    s[4] = pmul(tau_poly, pmul(BSYM, pmul(BSYM, pmul(BSYM, BSYM))))
    s[5] = pmul(s[4], BSYM)
    s[6] = pmul(s[5], BSYM)
    s[7] = pmul(s[6], BSYM)
    s[8] = pmul(s[7], BSYM)
    s[9] = pmul(s[8], BSYM)
    s[10] = pmul(s[9], BSYM)
    s[11] = pmul(s[10], BSYM)
    return s


def build_T_hi():
    """T_hi series; returns list of 5 coefficient polys (T-1 has x^0 = 0)."""
    geom = _geom_series(TAU)          # tau*(1+Bx+B^2x^2+B^3x^3+B^4x^4+B^5x^5)
    # w = 2*tau*x*(1+Bx+B^2x^2+B^3x^3+B^4x^4+B^5x^5): shift geom, times 2
    w = [{} for _ in range(ORD)]
    for i in range(1, ORD):
        w[i] = pscale(geom[i-1], D(2))
    # arg1 = j*w/2 = geom (const tau)
    arg1 = [dict(geom[i]) for i in range(ORD)]
    # arg2 = (j+2)*w/2 = arg1 + w
    arg2 = sadd(arg1, w)
    delta1 = [{}, arg1[1], arg1[2], arg1[3], arg1[4], arg1[5], arg1[6], arg1[7],
              arg1[8], arg1[9], arg1[10], arg1[11]]
    delta2 = [{}, arg2[1], arg2[2], arg2[3], arg2[4], arg2[5], arg2[6], arg2[7],
              arg2[8], arg2[9], arg2[10], arg2[11]]
    sin1 = sin_of(SB, CB, delta1)     # sin(j w / 2)
    sin2 = sin_of(SA, CA, delta2)     # sin((j+2) w/2 + pi/4)
    w2 = smul(w, w)
    w3 = smul(w2, w)
    w4 = smul(w2, w2)
    w5 = smul(w4, w)
    w6 = smul(w5, w)
    w8 = smul(w4, w4)
    w9 = smul(w8, w)
    w10 = smul(w9, w)
    cosw = sadd(sadd(sadd(s_const(const(1)), sscale(w4, const(D(1)/D(24)))),
                     sscale(w2, const(D(-1)/D(2)))),
                sscale(w6, const(D(-1)/D(720))))
    cosw = sadd(cosw, sscale(w8, const(D(1)/D(40320))))
    cosw = sadd(cosw, sscale(w10, const(D(-1)/D(3628800))))
    w7 = smul(w6, w)
    w11 = smul(w10, w)
    sinw = sadd(sadd(ssub(w, sscale(w3, const(D(1)/D(6)))),
                     sscale(w5, const(D(1)/D(120)))),
                sadd(sscale(w7, const(D(-1)/D(5040))),
                     sadd(sscale(w9, const(D(1)/D(362880))),
                          sscale(w11, const(D(-1)/D(39916800))))))
    csw = sadd(cosw, sinw)
    cterm = sscale(csw, pscale(R2, D(1)/D(2)))
    prod = smul(sin2, sin1)
    T = sadd(cterm, sscale(prod, const(2)))
    return T


def build_T_lo():
    """T_lo series; b = (3-4c)/(4*alpha*)."""
    geom = _geom_series(TAU)          # u*j = tau*(1+...+B^5x^5)
    # 2u = 2*tau*x*(1+Bx+...): same as T_hi's w
    w = [{} for _ in range(ORD)]
    for i in range(1, ORD):
        w[i] = pscale(geom[i-1], D(2))
    # argA = (j+2)*u = geom + 2u = geom + 2*tau*x*(1+Bx+...)
    u = [{} for _ in range(ORD)]
    for i in range(1, ORD):
        u[i] = pscale(geom[i-1], D(1))
    argA = sadd(geom, sscale(u, const(2)))
    # argB = (2j+1)*u/2 = u*j + u/2 = geom + (tau/2)*x*(1+Bx+...)
    half_u = [{} for _ in range(ORD)]
    for i in range(1, ORD):
        half_u[i] = pscale(geom[i-1], D(1)/D(2))
    argB = sadd(geom, half_u)
    deltaA = [{}, argA[1], argA[2], argA[3], argA[4], argA[5], argA[6], argA[7],
              argA[8], argA[9], argA[10], argA[11]]
    deltaB = [{}, argB[1], argB[2], argB[3], argB[4], argB[5], argB[6], argB[7],
              argB[8], argB[9], argB[10], argB[11]]
    sinA = sin_of(SA, CA, deltaA)     # sin((j+2)u + pi/4)
    sinB = sin_of(SB, CB, deltaB)     # sin((2j+1)u/2)
    w2 = smul(w, w)
    w3 = smul(w2, w)
    w4 = smul(w2, w2)
    w5 = smul(w4, w)
    w6 = smul(w5, w)
    w8 = smul(w4, w4)
    w9 = smul(w8, w)
    w10 = smul(w9, w)
    cosw = sadd(sadd(sadd(s_const(const(1)), sscale(w4, const(D(1)/D(24)))),
                     sscale(w2, const(D(-1)/D(2)))),
                sscale(w6, const(D(-1)/D(720))))
    cosw = sadd(cosw, sscale(w8, const(D(1)/D(40320))))
    cosw = sadd(cosw, sscale(w10, const(D(-1)/D(3628800))))
    w7 = smul(w6, w)
    w11 = smul(w10, w)
    sinw = sadd(sadd(ssub(w, sscale(w3, const(D(1)/D(6)))),
                     sscale(w5, const(D(1)/D(120)))),
                sadd(sscale(w7, const(D(-1)/D(5040))),
                     sadd(sscale(w9, const(D(1)/D(362880))),
                          sscale(w11, const(D(-1)/D(39916800))))))
    csw = sadd(cosw, sinw)
    cterm = sscale(csw, pscale(R2, D(1)/D(2)))
    prod = smul(sinA, sinB)
    T = sadd(cterm, sscale(prod, const(2)))
    return T


def pdiff_B(poly):
    out = {}
    for k, v in poly.items():
        if k[6] >= 1:
            nk = k[:6] + (k[6] - 1,)
            out[nk] = out.get(nk, D(0)) + v * k[6]
    return out


def poly_deg_B(poly):
    return max((k[6] for k in poly), default=0)


def poly_str(p):
    items = sorted(p.items(), key=lambda kv: (sum(kv[0]), kv[0]))
    parts = []
    names = ["sA", "cA", "sB", "cB", "r2", "tau", "B"]
    for k, v in items:
        if v == 0:
            continue
        mon = "*".join(f"{names[i]}^{k[i]}" for i in range(SYMS) if k[i]) or "1"
        parts.append(f"({v})*{mon}")
    return " + ".join(parts) if parts else "0"
