#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Poly: multivariate polynomials with Fraction coefficients over
NAMED variables, used by the master-walk symbolic executor.

Variables and domain (master cross-walk family V(p,k,a,l)):
    h >= 0   (descent steps; run-split into h==0, h==1, h>=2)
    q >= 1   (q = p - a, the gap trick)
    a >= 1   (last level-1 run length; a <= p-1 automatic since q>=1)
    k >= 1   (level-1 rounds)
    l >= 0   (level-2 rounds; run-split into l==0, l>=1)
    S >= 1   (COMPOSITE: S = (k-1)(p+1) + a, the level-1 shift total)
    T >= 0   (COMPOSITE: T = l(a+1), the level-2 shift total)
    i >= 1   (round index, bounded above per phase)
    r >= 0   (COMPOSITE: round shift, r = (i-1)(p+1) in level-1
              rounds and r = (i-1)(a+1) in level-2 rounds; bounded
              above per phase by an affine bound in S/T)
    u >= 0   (loop index, bounded above per loop by an affine bound)
    p = q + a,  m = 2h + M0,
    M0 = p + 5 + S + k + T + l
      (= p + 5 + (k-1)(p+1) + a + k + l(a+2) after instantiation).

The composites S, T, r keep every state form AFFINE (degree <= 1 per
variable), which the decision procedure requires.  Decisions are
proven over the box {i in [1,imax]} x {r in [0, rmax]} x ... which
CONTAINS the true curve r = (i-1)(p+1), so box decisions are sound;
polynomial identities are proved in composite coordinates and then
instantiated (S, T, r substituted by their definitions) before
comparison against full-coordinate claims.
"""
from fractions import Fraction

VARS = ("h", "q", "a", "k", "l", "S", "T", "i", "r", "u")
POS = {v: idx for idx, v in enumerate(VARS)}

# Domain minima (h, l, T, i, r are overridden per run).
DOM_MIN = {"h": 0, "q": 1, "a": 1, "k": 1, "l": 0,
           "S": 1, "T": 0, "i": 1, "r": 0, "u": 0}


def _mkmon(d):
    return tuple(sorted((v, e) for v, e in d.items() if e >= 1))


def _norm(d):
    return {m: Fraction(v) for m, v in d.items() if Fraction(v) != 0}


class P:
    __slots__ = ("d",)

    def __init__(self, d=None):
        self.d = _norm(d) if d else {}

    @staticmethod
    def const(c):
        return P({(): Fraction(c)})

    @staticmethod
    def var(name):
        return P({_mkmon({name: 1}): Fraction(1)})

    def __add__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) + v
        return P(d)

    def __sub__(self, o):
        d = dict(self.d)
        for m, v in o.d.items():
            d[m] = d.get(m, Fraction(0)) - v
        return P(_norm(d))

    def __mul__(self, o):
        d = {}
        for m1, v1 in self.d.items():
            for m2, v2 in o.d.items():
                dd = dict(m1)
                for (nm, e) in m2:
                    dd[nm] = dd.get(nm, 0) + e
                m = _mkmon(dd)
                d[m] = d.get(m, Fraction(0)) + v1 * v2
        return P(d)

    def __neg__(self):
        return P({m: -v for m, v in self.d.items()})

    def smul(self, c):
        return P({m: v * Fraction(c) for m, v in self.d.items()})

    def is_const(self):
        return not self.d or (len(self.d) == 1 and () in self.d)

    def const_value(self):
        assert self.is_const()
        return self.d.get((), Fraction(0))

    def is_affine(self):
        return all(sum(e for (_, e) in m) <= 1 for m in self.d)

    def lin(self):
        """Decompose affine form into dict var->coeff plus 'c'."""
        assert self.is_affine()
        out = {"c": Fraction(0)}
        for v in VARS:
            out[v] = Fraction(0)
        for m, v in self.d.items():
            if m == ():
                out["c"] += v
            else:
                assert len(m) == 1
                out[m[0][0]] += v
        return out

    def subst(self, name, val):
        """Substitute var = P form val (or int/Fraction)."""
        if isinstance(val, (int, Fraction)):
            val = P.const(val)
        d = {}
        for m, v in self.d.items():
            e = 0
            rest = []
            for (nm, ee) in m:
                if nm == name:
                    e = ee
                else:
                    rest.append((nm, ee))
            base = P({(_mkmon(dict(rest)) if rest else ()): v})
            term = base * (val ** e if e else P.const(1))
            for mm, vv in term.d.items():
                d[mm] = d.get(mm, Fraction(0)) + vv
        return P(d)

    def __pow__(self, e):
        assert isinstance(e, int) and e >= 0
        r = P.const(1)
        for _ in range(e):
            r = r * self
        return r

    def __eq__(self, o):
        return isinstance(o, P) and self.d == o.d

    def __hash__(self):
        return hash(tuple(sorted(self.d.items())))

    def __repr__(self):
        return "P" + str(sorted(self.d.items()))


H = P.var("h")
Q = P.var("q")
A = P.var("a")
K = P.var("k")
L = P.var("l")
SV = P.var("S")
TV = P.var("T")
I = P.var("i")
RV = P.var("r")
U = P.var("u")


def const(c):
    return P.const(c)


def affine_min(f, hmin=0, lmin=0, tmin=0):
    """Min of affine f over h >= hmin, q >= 1, a >= 1, k >= 1,
    l >= lmin, S >= 1, T >= tmin.  The i, r, u slots must already be
    eliminated (caller substitutes).  Negative coefficients on
    unbounded variables raise (loud)."""
    Lf = f.lin()
    for name in ("i", "r", "u"):
        assert Lf[name] == 0, f"i/r/u not eliminated: {f.d}"
    val = Lf["c"]
    for name in ("h", "q", "a", "k", "l", "S", "T"):
        c = Lf[name]
        if c == 0:
            continue
        if c > 0:
            val += c * (hmin if name == "h" else
                        lmin if name == "l" else
                        tmin if name == "T" else DOM_MIN[name])
        else:
            raise AssertionError(
                f"negative coeff on unbounded var {name}: {f.d}")
    return val
