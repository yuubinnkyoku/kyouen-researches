#!/usr/bin/env python3
# engine.py - mechanical series expansion of T_hi(j, alpha*j+c) to O(j^-3).
# Pure-Python symbolic engine: coefficients are multivariate polynomials in
#   (sA, cA, sB, cB, r2, tau, B)  over Decimal; series in x = 1/j up to x^3.
# Independent path for K_hi(b_w); G_hi/H_hi come out as byproducts and are
# cross-checked against hhi.py's closed forms (K2778).
from decimal import Decimal, getcontext

getcontext().prec = 80
D = Decimal

# monomial key: tuple of exponents for (sA, cA, sB, cB, r2, tau, B)
SYMS = 7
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

def const(v):
    return {tuple([0]*SYMS): D(v)}

def psub(p, q):
    return padd(p, pscale(q, D(-1)))

# series: list of 4 polys (coeffs of x^0..x^3)
def s_const(p):
    return [dict(p) if p else {}, {}, {}, {}]

def s_shift(s, n):
    # multiply by x^n
    out = [{}, {}, {}, {}]
    for i in range(4):
        if i+n < 4:
            out[i+n] = padd(out[i+n], s[i])
    return out

def sadd(s, t):
    return [padd(s[i], t[i]) for i in range(4)]

def ssub(s, t):
    return [psub(s[i], t[i]) if t[i] else dict(s[i]) for i in range(4)]

def smul(s, t):
    out = [{}, {}, {}, {}]
    for i in range(4):
        if not s[i]:
            continue
        for j in range(4-i):
            if t[j]:
                out[i+j] = padd(out[i+j], pmul(s[i], t[j]))
    return out

def sscale(s, p):
    return [pmul(s[i], p) if s[i] else {} for i in range(4)]

def sin_cos_of_small(delta):
    """sin(delta), cos(delta) for delta = O(x) series (no constant term)."""
    d2 = smul(delta, delta)          # x^2..x^3
    d3 = smul(d2, delta)             # x^3
    # sin = delta - d3/6 ; cos = 1 - d2/2
    sin_d = sadd(delta, sscale(d3, const(D(-1)/D(6))))
    # d3 has only x^3 term (x^3 * x^0? no: d2 has x^2,x^3; times delta x^1 -> x^3 only)
    cos_d = ssub(s_const(const(1)), sscale(d2, const(D(1)/D(2))))
    return sin_d, cos_d

def sin_of(sin_a, cos_a, delta):
    """sin(a + delta) = sin a cos delta + cos a sin delta, delta=O(x)."""
    sin_d, cos_d = sin_cos_of_small(delta)
    return sadd(sscale(cos_d, sin_a), sscale(sin_d, cos_a))

def build_T_hi():
    """Return series of T_hi(j, alpha*j+c) with b_w = B."""
    two = const(2)
    tau = TAU
    # w = 2*tau*x + 2*tau*B*x^2 + 2*tau*B^2*x^3
    w = [{}, pscale(tau, D(2)),
             pmul(pscale(tau, D(2)), BSYM),
             pmul(pscale(tau, D(2)), pmul(BSYM, BSYM))]
    # arg1 = j*w/2 = tau*(1 + B x + B^2 x^2 + B^3 x^3)
    arg1 = [tau,
            pmul(tau, BSYM),
            pmul(tau, pmul(BSYM, BSYM)),
            pmul(tau, pmul(BSYM, pmul(BSYM, BSYM)))]
    # arg2 = (j+2)*w/2 = arg1 + w
    arg2 = sadd(arg1, w)
    # delta1 = arg1 - tau ; delta2 = arg2 - tau
    delta1 = [{}, arg1[1], arg1[2], arg1[3]]
    delta2 = [{}, arg2[1], arg2[2], arg2[3]]
    sin1 = sin_of(SB, CB, delta1)     # sin(j w / 2)
    sin2 = sin_of(SA, CA, delta2)     # sin((j+2) w/2 + pi/4)
    # cos(w - pi/4) = (r2/2)(cos w + sin w)
    sin_w, cos_w = [None, None], [None, None]
    # cos w = 1 - w^2/2 ; sin w = w - w^3/6
    w2 = smul(w, w)                   # x^2, x^3
    w3 = smul(w2, w)                  # x^3
    cosw = ssub(s_const(const(1)), sscale(w2, const(D(1)/D(2))))
    sinw = ssub(w, sscale(w3, const(D(1)/D(6))))
    csw = sadd(cosw, sinw)
    half_r2 = pscale(R2, D(1)/D(2))
    cterm = sscale(csw, half_r2)      # cos(w - pi/4)
    # T = cterm + 2 * sin2 * sin1
    prod = smul(sin2, sin1)
    T = sadd(cterm, sscale(prod, const(2)))
    return T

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

if __name__ == "__main__":
    T = build_T_hi()
    print("T_hi - 1 = G/j + H/j^2 + K/j^3 + O(j^-4)")
    for i in (1, 2, 3):
        print(f"coef x^{i}: {poly_str(T[i])[:1500]}")
        print()
