#!/usr/bin/env python3
"""Symbolic derivation of the anchored AG(2,3)-embedding system.

Anchors: a=(1,0,0), b=(0,1,0), d=(0,0,1) (non-collinear).
c = (1,g,0)  on line(a,b)   [g = gamma, g != 0 since c != a]
g_ = (1,0,d) on line(a,d)   [d = delta, d != 0]
e = (1+t, g_, t*d) = 1*c + t*g_   on line(c,g_), t != 0 (t=0 -> c); t=inf -> g_
f = line(b,g_) x line(d,e)
h = line(a,f) x line(b,e)
i = line(a,e) x line(b,d)

Collinearity conditions (the 3 triples not automatic by construction):
  E1 = det(g_, h, i)  for triple {g,h,i}
  E2 = det(c, f, i)   for triple {c,f,i}
  E3 = det(c, d, h)   for triple {c,d,h}
All polynomial in (gamma, delta, t) with integer coefficients.

STS(9) labeling check (Z/3^2, a=(0,0), b=(1,0), d=(0,1)):
 rows:    {a,b,c},{d,e,f},{g,h,i}
 columns: {a,d,g},{b,e,h},{c,f,i}
 diag+:   {a,e,i},{b,f,g},{c,d,h}
 wait recheck: line(b,g_): {(1,0),(2,1)?...} -> see runtime combinatorial check below.
"""
from fractions import Fraction

# ---------- exact multivariate polynomials over Q in vars (G=gamma, D=delta, T=t) ----------
VNAMES = ("G", "D", "T")
VIDX = {v: i for i, v in enumerate(VNAMES)}
ZERO = ()


def const(c):
    return {(0, 0, 0): c} if c != 0 else {}


def is_const(p):
    return len(p) <= 1 and (not p or () in p and len(p) == 1)


def padd(p, q):
    r = dict(p)
    for m, c in q.items():
        s = r.get(m, 0) + c
        if s:
            r[m] = s
        else:
            r.pop(m, None)
    return r


def pneg(p):
    return {m: -c for m, c in p.items()}


def pmul(p, q):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            s = r.get(m, 0) + c1 * c2
            if s:
                r[m] = s
            else:
                r.pop(m, None)
    return r


def pscale(p, k):
    if k == 0:
        return {}
    return {m: c * k for m, c in p.items()}


def peq(p, q):
    return p == q


def ptotal_deg(p):
    return max([sum(m) for m in p], default=-1)


# ---------- projective algebra over the polynomial ring ----------
def vcross(P, Q):
    """P x Q as line coefficients (l0,l1,l2) with l0*x+l1*y+l2*z=0."""
    return [
        padd(pmul(P[1], Q[2]), pneg(pmul(P[2], Q[1]))),
        padd(pmul(P[2], Q[0]), pneg(pmul(P[0], Q[2]))),
        padd(pmul(P[0], Q[1]), pneg(pmul(P[1], Q[0]))),
    ]


def lcross(L, M):
    """intersection point of two lines."""
    return vcross(L, M)


def pdet(P, Q, R):
    """scalar determinant."""
    t = {}
    for i in range(3):
        for j in range(3):
            if j == i:
                continue
            k = 3 - i - j
            sgn = 1 if (i, j, k) in [(0, 1, 2), (1, 2, 0), (2, 0, 1)] else -1
            t = padd(t, pmul(pmul(P[i], Q[j]), R[k]) if sgn == 1 else
                     pneg(pmul(pmul(P[i], Q[j]), R[k])))
    return t


def pstr(p):
    if not p:
        return "0"
    terms = []
    for m in sorted(p, reverse=True):
        c = p[m]
        if m == (0, 0, 0):
            terms.append(str(c))
            continue
        v = "*".join(VNAMES[k] + ("^%d" % m[k] if m[k] > 1 else "")
                     for k in range(3) if m[k] > 0)
        coef = "" if abs(c) == 1 else str(abs(c))
        sign = "-" if c < 0 else ""
        terms.append(sign + (coef + "*" + v if coef else v))
    return " + ".join(terms)


# ---------- the anchored construction ----------
G = (const(1), (1, 0, 0) in () and 0 or {(1, 0, 0): 1}, {})  # gamma symbol
def sym(i):
    return {(0 if j != i else 1, 0 if j != i else 0, 0): 1 for j in [i]}  # not used


GAM = {(1, 0, 0): 1}          # gamma
DEL = {(0, 1, 0): 1}          # delta
TT = {(0, 0, 1): 1}           # t

a = (const(1), const(0), const(0))
b = (const(0), const(1), const(0))
d = (const(0), const(0), const(1))
c = (const(1), GAM, const(0))
g_ = (const(1), const(0), DEL)
e = (padd(const(1), TT), GAM, pmul(TT, DEL))

f = lcross(vcross(b, g_), vcross(d, e))
h = lcross(vcross(a, f), vcross(b, e))
i_pt = lcross(vcross(a, e), vcross(b, d))

E1 = pdet(g_, h, i_pt)
E2 = pdet(c, f, i_pt)
E3 = pdet(c, d, h)

if __name__ == "__main__":
    print("f =", [pstr(x) for x in f])
    print("h =", [pstr(x) for x in h])
    print("i =", [pstr(x) for x in i_pt])
    print()
    print("E1 (det(g,h,i)) =", pstr(E1))
    print()
    print("E2 (det(c,f,i)) =", pstr(E2))
    print()
    print("E3 (det(c,d,h)) =", pstr(E3))
