#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Theorem LD-s groundwork kit (grammar replay + inc identity +
census closure + window accounting).

The published Theorem LD (K2305) family

    LD(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m],
    domain a > c >= 2, s in {0,1}, t >= 0,
    relations  s=0: m = a+c+7+3t   /   s=1: m = a+2c+9+3t

is generalized to the FULL natural domain s >= 0:

    LD-s(a,c,s,t)(m) = {-(a+1)} u [-c,-c+s] u [s,s+t] u [4+s+t,4m],
    domain a > c >= 2, s >= 0, t >= 0,
    relation  m = a + (s+1)c + 2s + 3t + 7
              (s=0: a+c+7+3t, s=1: a+2c+9+3t -- EXACTLY the two
              published relations, so LD-s contains LD),

    grammar (uniform template, the published s=1 block repeated
    s times -- structure confirmed by BFS path extraction at the
    s=2 census instance):

      (0,0), (0,1)^a, (1,1), (1,2)^c, (2,2), (2,3),
      [(2,3)^(c-1), (2,2), (2,3)]^s, [(3,3), (3,4)]^t.

MOTIVATION (the census): classifying every member state of the
25 published no-V chains against the four published families
(RS/LD/XR/HD shapes, classify25.py), exactly ONE member state
in the whole census solves NO family: chain idx 20 at m=20,

    [[-4,-4], [-2,0], [2,2], [6,80]]  =  LD-s(3,2,2,0)(20),

which needs s=2, one step outside the published s in {0,1}.
Chain 20 is the line (a,s) = (7,0)@16, (5,1)@18, (3,2)@20
(a+2s = 7, c = 2, t = 0); its first two members are published
LD instances, the third is the unique census outlier.  LD-s
closes it: after this kit, EVERY member state of all 25
published chains solves at least one published family form.

inc closed form (Part X, PROVED as an exact 4-variable
polynomial identity; two equivalent shapes):

    inc = m^2 + (a+1)^2 + sum_{i=0}^{s} (c-i)^2
          - (s+t+1)^2 - (s+t+2)^2 - (s+t+3)^2 - F(s-1),

    inc = m^2 + (a+1)^2 + sum_{i=0}^{s} (c-i)^2
          - 3t^2 - (12+6s) t - (2s^3+15s^2+73s+84)/6,

with F(n) = n^3/3 + n^2/2 + n/6 (Faulhaber; F(-1) = 0), m =
a+(s+1)c+2s+3t+7.  The s=0 and s=1 specializations are
EXACTLY the two published K2305 inc forms (m^2+(a+1)^2+c^2
-3t^2-12t-14 and m^2+(a+1)^2+c^2+(c-1)^2-3t^2-18t-29).

Parts:
  G  Grammar replay, byte-exact, on the box s in [0,6] x
     c in [2,8] x t in [0,4] x a in [c+1,c+8] plus 6 far
     spots: state == LD-s form byte-exact, path inc ==
     norm inc == closed form.
  X  inc closed form: coefficient-exact 4-variable
     polynomial identity (Faulhaber over the state form),
     both shapes above, plus the s=0 / s=1 specializations
     against the published K2305 forms, plus a numeric
     grid replay.
  B  Census reconciliation (nov-chains.json): chain 20 all
     3 members byte-exact as LD-s (the m=20 member closes
     the LAST unclassified census state); chains 15/17/18
     byte-exact as LD-s lines (15: a=c+1, 17: c=2 a-walk,
     18: a=c+2, all s=t=0); full 25-chain re-classification:
     with the four published families exactly 1 member slot
     solves none (chain 20 m=20), with LD-s exactly 0;
     overlap LD-s|_{s<=1} == published LD byte-exact; the
     new member solves NO published family (all four solvers
     return None on it).
  E  Window accounting m in [3,22], BFS cap 20m: 88 domain
     predictions (85 published s<=1 + 3 new s>=2: (3,2,2,0)@20,
     (4,2,2,0)@21, (5,2,2,0)@22); reachable EXACTLY the inc
     sublevel (31 states: 29 published + 2 new, the m=21 one
     sitting exactly ON the cap); no reachable LD-s-shape
     state violates the relation; none outside the
     prediction list.  Visibility = the inc sublevel set is
     the generic Addendum-10 argument (BFS caps the
     cumulative PATH inc, inc is path-independent).
  C  Census visibility of the new window states: (3,2,2,0)@20
     is chain 20's m=20 member; (4,2,2,0)@21 is NOT in any
     published chain (an honest singleton beyond the census).

Epistemic status: grammar finite-verified ONLY (large box,
Part G -- the universal symbolic sufficiency proof is the
declared next task, design sketch in the kit README); inc
PROVED (polynomial identity, Part X); census closure
byte-exact (Part B); necessity direction window-computed
only (Part E).  NOT claimed: universal sufficiency, nor
necessity beyond the window.

Output: LDSS_GROUNDWORK_OK on success; ldss-groundwork-log.json
(all proof decisions logged individually; routine checks
counted and summarized; byte-identical across runs).
"""
import json
import sys
from fractions import Fraction

sys.path.insert(0, ".")

LOG = []
CHECKS = [0]


def ok(cond, msg, log=True):
    CHECKS[0] += 1
    if log:
        LOG.append(msg)
    if not cond:
        LOG.append("FAIL: " + msg)
        raise AssertionError(msg)


# ----------------------------------------------------------------------
# The LD-s family: form, relation, grammar, inc.
# ----------------------------------------------------------------------

def ldss_state(a, c, s, t, m):
    """LD-s(a,c,s,t)(m) as a 4-block state (sorted, canonical)."""
    return ((-(a + 1), -(a + 1)), (-c, -c + s), (s, s + t),
            (4 + s + t, 4 * m))


def ldss_m(a, c, s, t):
    return a + (s + 1) * c + 2 * s + 3 * t + 7


def grammar(a, c, s, t):
    blk = [(2, 3)] * (c - 1) + [(2, 2), (2, 3)]
    return ([(0, 0)] + [(0, 1)] * a + [(1, 1)] + [(1, 2)] * c
            + [(2, 2), (2, 3)] + blk * s + [(3, 3), (3, 4)] * t)


def F(n):
    """Faulhaber F(n) = 1^2+...+n^2 (integer or Fraction input)."""
    return (Fraction(n) ** 3 / 3 + Fraction(n) ** 2 / 2
            + Fraction(n) / 6)


def inc_closed(a, c, s, t, m):
    """inc closed form (second shape), exact in rationals."""
    sig = sum((c - i) ** 2 for i in range(s + 1))
    big = (2 * s ** 3 + 15 * s ** 2 + 73 * s + 84)
    ok(big % 6 == 0, f"X: C(s) not integral at s={s}", log=False)
    return (m * m + (a + 1) ** 2 + sig
            - 3 * t * t - (12 + 6 * s) * t - big // 6)


def ssum(st):
    return sum(b * b for (lo, hi) in st for b in range(lo, hi + 1))


# ----------------------------------------------------------------------
# Part G: grammar replay, byte-exact, box + far spots.
# ----------------------------------------------------------------------

def replay(a, c, s, t):
    from q20_extract import W_blocks, sym_apply
    m = ldss_m(a, c, s, t)
    st = W_blocks(m)
    inc = 0
    for (i, j) in grammar(a, c, s, t):
        x, y = st[i][0], st[j][1]
        inc += 2 * (y - x) + 2
        st = sym_apply(st, i, j)
        ok(st is not None,
           f"replay ({a},{c},{s},{t}): sym_apply None", log=False)
    norm = ssum(st) - ssum(W_blocks(m))
    ok(inc == norm, f"replay ({a},{c},{s},{t}): path {inc} != "
       f"norm {norm}", log=False)
    return tuple(st), inc, norm, m


def run_grammar():
    pts = [(a, c, s, t) for s in range(0, 7) for c in range(2, 9)
           for t in range(0, 5) for a in range(c + 1, c + 9)]
    pts += [(50, 2, 0, 0), (30, 7, 3, 1), (20, 2, 6, 2),
            (100, 2, 0, 3), (12, 2, 10, 0), (9, 2, 3, 4)]
    for (a, c, s, t) in pts:
        st, inc, norm, m = replay(a, c, s, t)
        want = ldss_state(a, c, s, t, m)
        ok(st == want, f"G: ({a},{c},{s},{t}) replay {st} vs "
           f"{want}", log=False)
        ok(inc == inc_closed(a, c, s, t, m),
           f"G: ({a},{c},{s},{t}) inc {inc} vs closed", log=False)
    LOG.append(f"G: box s in [0,6] x c in [2,8] x t in [0,4] x "
               f"a in [c+1,c+8] + 6 far spots: {len(pts)} "
               "replays byte-exact, path inc == norm inc == "
               "closed form")
    print(f"LDSS_GRAMMAR {len(pts)} replays OK")


# ----------------------------------------------------------------------
# Part X: inc closed form as an exact 4-variable polynomial
# identity (variables a, c, s, t in that order).
# ----------------------------------------------------------------------

class Poly:
    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @staticmethod
    def var(which):
        i = {"a": 0, "c": 1, "s": 2, "t": 3}[which]
        return Poly({tuple(1 if j == i else 0 for j in range(4)):
                     Fraction(1)})

    @staticmethod
    def const(k):
        return Poly({(0, 0, 0, 0): Fraction(k)}) if k else Poly()

    def __add__(self, o):
        o = poly(o)
        d = dict(self.d)
        for k, v in o.d.items():
            d[k] = d.get(k, Fraction(0)) + v
        return Poly(d)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-poly(o))

    def __mul__(self, o):
        o = poly(o)
        d = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(x + y for x, y in zip(k1, k2))
                d[k] = d.get(k, Fraction(0)) + v1 * v2
        return Poly(d)

    __rmul__ = __mul__

    def __pow__(self, k):
        r = Poly.const(1)
        for _ in range(k):
            r = r * self
        return r

    def __eq__(self, o):
        return self.d == poly(o).d

    def subst(self, which, val):
        """Substitute one variable by an integer constant."""
        i = {"a": 0, "c": 1, "s": 2, "t": 3}[which]
        d = {}
        for k, v in self.d.items():
            nk = list(k)
            nv = v * Fraction(val) ** k[i]
            nk[i] = 0
            nk = tuple(nk)
            d[nk] = d.get(nk, Fraction(0)) + nv
        return Poly(d)


def poly(x):
    if isinstance(x, Poly):
        return x
    return Poly.const(x)


def Fp(n):
    """Faulhaber on a Poly argument."""
    return (Fraction(1, 3) * n ** 3 + Fraction(1, 2) * n ** 2
            + Fraction(1, 6) * n)


def sig_poly():
    """sum_{i=0}^{s} (c-i)^2 = (s+1)c^2 - s(s+1)c + F(s)."""
    c, s = Poly.var("c"), Poly.var("s")
    return ((s + 1) * c ** 2 - s * (s + 1) * c + Fp(s))


def m_poly():
    a, c, s, t = (Poly.var(x) for x in "acst")
    return a + (s + 1) * c + 2 * s + 3 * t + 7


def inc_faulhaber():
    """inc = sum(state) - sum(W(m)) by Faulhaber telescoping
    (valid for all integer block bounds, negative included)."""
    a, c, s, t = (Poly.var(x) for x in "acst")
    m = m_poly()
    #   {-(a+1)}                       [-c, -c+s]
    #   [s, s+t]                       [4+s+t, 4m]
    # sum(W(m)) = F(4m) - m^2  (the F(4m) terms cancel)
    return ((a + 1) ** 2
            + (Fp(-c + s) - Fp(-c - 1))
            + (Fp(s + t) - Fp(s - 1))
            - Fp(s + t + 3)
            + m ** 2)


def inc_shape1():
    """m^2 + (a+1)^2 + sig - (s+t+1)^2 - (s+t+2)^2 - (s+t+3)^2
    - F(s-1)."""
    a, s, t = Poly.var("a"), Poly.var("s"), Poly.var("t")
    q = s + t
    return (m_poly() ** 2 + (a + 1) ** 2 + sig_poly()
            - (q + 1) ** 2 - (q + 2) ** 2 - (q + 3) ** 2
            - Fp(s - 1))


def inc_shape2():
    """m^2 + (a+1)^2 + sig - 3t^2 - (12+6s)t - C(s)."""
    a, s, t = Poly.var("a"), Poly.var("s"), Poly.var("t")
    return (m_poly() ** 2 + (a + 1) ** 2 + sig_poly()
            - 3 * t ** 2 - (12 + 6 * s) * t
            - (Fraction(1, 3) * s ** 3 + Fraction(5, 2) * s ** 2
               + Fraction(73, 6) * s + 14))


def run_inc():
    a, c, s, t = (Poly.var(x) for x in "acst")
    got = inc_faulhaber()
    ok(Fp(-c + s) - Fp(-c - 1) == sig_poly(),
       "X: [-c,-c+s] block sum != sig polynomial", log=False)
    LOG.append("X: sum over [-c,-c+s] == (s+1)c^2 - s(s+1)c + "
               "F(s) == sum_{i=0}^{s}(c-i)^2 (coefficient-exact)")
    ok(got == inc_shape1(), "X: shape-1 identity FAILED",
       log=False)
    LOG.append("X: inc = m^2+(a+1)^2+sig-(s+t+1)^2-(s+t+2)^2-"
               "(s+t+3)^2-F(s-1) (coefficient-exact)")
    ok(got == inc_shape2(), "X: shape-2 identity FAILED",
       log=False)
    LOG.append("X: inc = m^2+(a+1)^2+sig-3t^2-(12+6s)t-"
               "(2s^3+15s^2+73s+84)/6 (coefficient-exact)")
    # s=0 specialization vs the published K2305 s=0 form
    m0 = a + c + 3 * t + 7
    pub0 = (m0 ** 2 + (a + 1) ** 2 + c ** 2
            - 3 * t ** 2 - 12 * t - 14)
    ok(got.subst("s", 0) == pub0,
       "X: s=0 specialization != published K2305 s=0 form",
       log=False)
    LOG.append("X: s=0 specialization == published "
               "m^2+(a+1)^2+c^2-3t^2-12t-14 with m=a+c+3t+7")
    # s=1 specialization vs the published K2305 s=1 form
    m1 = a + 2 * c + 3 * t + 9
    pub1 = (m1 ** 2 + (a + 1) ** 2 + c ** 2 + (c - 1) ** 2
            - 3 * t ** 2 - 18 * t - 29)
    ok(got.subst("s", 1) == pub1,
       "X: s=1 specialization != published K2305 s=1 form",
       log=False)
    LOG.append("X: s=1 specialization == published "
               "m^2+(a+1)^2+c^2+(c-1)^2-3t^2-18t-29 with "
               "m=a+2c+3t+9")
    # numeric grid replay
    n = 0
    for S in range(0, 6):
        for C in range(2, 8):
            for T in range(0, 4):
                for A in range(C + 1, C + 8):
                    M = ldss_m(A, C, S, T)
                    st = ldss_state(A, C, S, T, M)
                    norm = ssum(st) - ssum(
                        ((1, M - 1), (M + 1, 4 * M)))
                    ok(norm == inc_closed(A, C, S, T, M),
                       f"X: grid ({A},{C},{S},{T}) norm {norm} "
                       f"vs closed", log=False)
                    n += 1
    LOG.append(f"X: numeric grid s in [0,5] x c in [2,7] x "
               f"t in [0,3] x a in [c+1,c+7]: {n} points, norm "
               "inc == closed form, zero failures")
    print("LDSS_INC polynomial identity + specializations OK")


# ----------------------------------------------------------------------
# Family shape solvers (relation NOT imposed), for Part B.
# ----------------------------------------------------------------------

def solve_rs(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b4[1] != 4 * m + 1:
        return None
    f = 4 * m + 2 - b4[0]
    if f < 1:
        return None
    if b3[1] != 4 * m - f:
        return None
    w = b2[0]
    if w < 0:
        return None
    e = b2[1] - w - f + 1
    if b3[0] != w + e + f + 2:
        return None
    g = -b1[0] - 1
    if g < 1:
        return None
    if w == 0:
        if b1[1] != b1[0]:
            return None
    else:
        if b1[1] != -g + w - 1:
            return None
    if e != (m - 2 - g - w * (g + 2) - f) / 2:
        return None
    if e != int(e) or e < max(1 - f, -1):
        return None
    if e == -1 and (w != 0 or f < 2):
        return None
    return (g, w, f)


def solve_ld(st, m):
    """Published LD shape solve (s in {0,1} only)."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1]:
        return None
    a = -b1[0] - 1
    if a <= 2:
        return None
    c = -b2[0]
    if c < 2 or a <= c:
        return None
    s = b3[0]
    if s not in (0, 1):
        return None
    if b2[1] != -c + s:
        return None
    t = b3[1] - s
    if t < 0:
        return None
    if b4[0] != 4 + s + t or b4[1] != 4 * m:
        return None
    return (a, c, s, t)


def solve_xr(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b2[0] > b2[1]:
        return None
    p = -b1[0] - 1
    if p < 2:
        return None
    if b2[0] != -1:
        return None
    r = b2[1] + 1
    if r < 0:
        return None
    if b3[0] != r + 3 or b3[1] != 4 * m - 1:
        return None
    if b4 != (4 * m + 1, 4 * m + 1):
        return None
    return (p, r)


def solve_hd(st, m):
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1] or b2[0] != b2[1]:
        return None
    a = -b1[0] - 1
    k = 2 - b2[0]
    if a < 1 or k < 2 or a < k - 1:
        return None
    if b3 != (3, 4 * m - 1) or b4 != (4 * m + 1, 4 * m + 1):
        return None
    return (a, k)


def solve_ldss(st, m):
    """LD-s shape solve (s >= 0, relation NOT imposed)."""
    if len(st) != 4:
        return None
    b1, b2, b3, b4 = st
    if b1[0] != b1[1]:
        return None
    a = -b1[0] - 1
    if a <= 2:
        return None
    c = -b2[0]
    if c < 2 or a <= c:
        return None
    s = b3[0]
    if s < 0:
        return None
    if b2[1] != -c + s:
        return None
    t = b3[1] - s
    if t < 0:
        return None
    if b4[0] != 4 + s + t or b4[1] != 4 * m:
        return None
    return (a, c, s, t)


# ----------------------------------------------------------------------
# Part B: census reconciliation.
# ----------------------------------------------------------------------

def run_census():
    chains = json.load(open("nov-chains.json"))
    key_index = {}
    for ch in chains:
        for ms, st in ch["states"].items():
            key = ",".join("%d:%d" % tuple(b) for b in st)
            key_index.setdefault(key, []).append((ch["idx"],
                                                 int(ms)))

    # -- chain 20: the a+2s=7, c=2, t=0 line; the m=20 member
    #    is the LAST unclassified census state
    ok(chains[20]["ms"] == [16, 18, 20], "B: chain 20 ms", log=False)
    line = [(7, 2, 0, 0, 16), (5, 2, 1, 0, 18), (3, 2, 2, 0, 20)]
    for (a, c, s, t, m) in line:
        ok(ldss_m(a, c, s, t) == m,
           f"B: chain 20 relation at ({a},{c},{s},{t})", log=False)
        got = tuple(tuple(b) for b in
                    chains[20]["states"][str(m)])
        want = ldss_state(a, c, s, t, m)
        ok(got == want,
           f"B: chain 20 m={m}: {got} vs LD-s({a},{c},{s},{t}) "
           f"{want}", log=False)
        st, inc, norm, _ = replay(a, c, s, t)
        ok(inc == inc_closed(a, c, s, t, m),
           f"B: chain 20 m={m} inc {inc} vs closed", log=False)
        LOG.append(f"B: chain 20 m={m} = LD-s({a},{c},{s},{t}) "
                   f"byte-exact, inc={inc}")
    LOG.append("B: chain 20 = the LD-s line a+2s=7, c=2, t=0; "
               "the m=20 member (s=2) is the LAST census state "
               "solving no published family -- closed")

    # -- the m=20 member solves NO published family
    st20 = tuple(tuple(b) for b in chains[20]["states"]["20"])
    for name, fn in [("RS", solve_rs), ("LD", solve_ld),
                     ("XR", solve_xr), ("HD", solve_hd)]:
        ok(fn(st20, 20) is None,
           f"B: chain 20 m=20 unexpectedly solves {name}",
           log=False)
    ok(solve_ldss(st20, 20) == (3, 2, 2, 0),
       "B: chain 20 m=20 LD-s solve", log=False)
    LOG.append("B: chain 20 m=20 solves NONE of RS/LD/XR/HD "
               "and LD-s(3,2,2,0) -- the unique census outlier")

    # -- chains 15/17/18: LD-s lines (all s=t=0, published LD
    #    instances; recorded for the line structure)
    lines = {
        15: [(c + 1, c, 0, 0, 2 * c + 8) for c in (2, 3, 4)],
        17: [(a, 2, 0, 0, a + 9) for a in (3, 5, 7)],
        18: [(c + 2, c, 0, 0, 2 * c + 9) for c in (2, 3, 4)],
    }
    #    relation check: s=t=0 -> m = a + c + 7
    for idx, pts in lines.items():
        ok(chains[idx]["ms"] == [p[4] for p in pts],
           f"B: chain {idx} ms", log=False)
        for (a, c, s, t, m) in pts:
            ok(ldss_m(a, c, s, t) == m,
               f"B: chain {idx} relation at m={m}", log=False)
            got = tuple(tuple(b) for b in
                        chains[idx]["states"][str(m)])
            want = ldss_state(a, c, s, t, m)
            ok(got == want,
               f"B: chain {idx} m={m}: {got} vs {want}",
               log=False)
        LOG.append(f"B: chain {idx} = LD-s line byte-exact "
                   f"({pts[0][0]},{pts[0][1]},0,0).."
                   f"({pts[-1][0]},{pts[-1][1]},0,0)")
    LOG.append("B: chain 15 = a=c+1 line, chain 17 = c=2 a-walk "
               "line, chain 18 = a=c+2 line (all s=t=0)")

    # -- full-census classification: exactly 1 member slot
    #    solves none among the published four; 0 with LD-s
    pub_solvers = [("RS", solve_rs), ("LD", solve_ld),
                   ("XR", solve_xr), ("HD", solve_hd)]
    none_pub, none_ldss, slots = [], [], 0
    for ch in chains:
        for ms, st in ch["states"].items():
            m = int(ms)
            st = [tuple(b) for b in st]
            slots += 1
            hit_pub = any(fn(st, m) is not
                          None for _, fn in pub_solvers)
            hit_ldss = (hit_pub or
                        solve_ldss(st, m) is not None)
            if not hit_pub:
                none_pub.append((ch["idx"], m))
            if not hit_ldss:
                none_ldss.append((ch["idx"], m))
    ok(slots == 99, f"B: census member slots {slots} != 99", log=False)
    ok(none_pub == [(20, 20)],
       f"B: published-four none set {none_pub}", log=False)
    ok(none_ldss == [], f"B: LD-s none set {none_ldss}", log=False)
    LOG.append(f"B: full census {slots} member slots: with the "
               "four published families exactly 1 solves none "
               "(chain 20 m=20); with LD-s exactly 0 -- every "
               "census state of all 25 chains is now in at "
               "least one published family")

    # -- overlap: LD-s restricted to s in {0,1} IS published LD
    for (a, c, s, t) in [(5, 2, 0, 0), (5, 2, 0, 1), (5, 2, 1, 0),
                         (5, 2, 1, 2), (9, 4, 0, 3), (9, 4, 1, 1),
                         (30, 7, 0, 0), (30, 7, 1, 3)]:
        m = ldss_m(a, c, s, t)
        ok(solve_ld(ldss_state(a, c, s, t, m), m) == (a, c, s, t),
           f"B: overlap LD-s({a},{c},{s},{t}) not published LD",
           log=False)
    LOG.append("B: overlap LD-s|_{s<=1} == published LD "
               "byte-exact (8 sample points incl. far); LD-s is "
               "a strict generalization, new content s >= 2")
    print("LDSS_CENSUS reconciliation OK")


# ----------------------------------------------------------------------
# Part E: window accounting (necessity, window-computed).
# ----------------------------------------------------------------------

def run_window():
    from q20_extract import bfs, W_blocks
    LO, HI = 3, 22
    preds = {}
    for s in range(0, 8):
        for c in range(2, 12):
            for t in range(0, 8):
                for a in range(c + 1, 40):
                    m = ldss_m(a, c, s, t)
                    if LO <= m <= HI:
                        preds.setdefault(m, []).append(
                            (a, c, s, t))
    n_all = sum(len(v) for v in preds.values())
    n_pub = sum(1 for v in preds.values() for p in v
                if p[2] <= 1)
    n_new = n_all - n_pub
    ok(n_all == 88, f"E: prediction count {n_all} != 88",
       log=False)
    ok(n_pub == 85, f"E: published prediction count {n_pub}",
       log=False)
    ok(n_new == 3, f"E: new prediction count {n_new}", log=False)
    new_pts = sorted((p + (m,) for m, v in preds.items()
                      for p in v if p[2] >= 2))
    ok(new_pts == [(3, 2, 2, 0, 20), (4, 2, 2, 0, 21),
                   (5, 2, 2, 0, 22)],
       f"E: new predictions {new_pts}", log=False)
    LOG.append(f"E: window [{LO},{HI}] domain predictions: "
               f"{n_all} = {n_pub} published (s<=1) + 3 new "
               "(s=2): (3,2,2,0)@20, (4,2,2,0)@21, (5,2,2,0)@22")

    reachable = []
    for m in range(LO, HI + 1):
        seen, _ = bfs(m, 20 * m)
        pl = preds.get(m, [])
        for (a, c, s, t) in pl:
            want = ldss_state(a, c, s, t, m)
            vis = inc_closed(a, c, s, t, m) <= 20 * m
            ok(vis == (want in seen),
               f"E: m={m} ({a},{c},{s},{t}) inc-sublevel "
               f"{vis} vs BFS", log=False)
            if want in seen:
                norm = ssum(want) - ssum(W_blocks(m))
                ok(norm == inc_closed(a, c, s, t, m),
                   f"E: m={m} ({a},{c},{s},{t}) norm vs "
                   "closed", log=False)
                reachable.append((a, c, s, t, m))
        for st in seen:
            sol = solve_ldss(st, m)
            if sol is not None:
                (a, c, s, t) = sol
                ok(ldss_m(a, c, s, t) == m,
                   f"E: SHAPE-NO-RELATION m={m} {st} -> "
                   f"({a},{c},{s},{t})", log=False)
                ok((a, c, s, t) in pl,
                   f"E: EXTRA m={m} {st} -> ({a},{c},{s},{t})",
                   log=False)
                LOG.append(f"E: m={m} reachable LD-s-shape "
                           f"{st} -> ({a},{c},{s},{t}), relation "
                           "holds, in prediction list")
    ok(len(reachable) == 31,
       f"E: reachable count {len(reachable)} != 31", log=False)
    ok((3, 2, 2, 0, 20) in reachable
       and (4, 2, 2, 0, 21) in reachable
       and (5, 2, 2, 0, 22) not in reachable,
       "E: new-state reachability", log=False)
    LOG.append(f"E: reachable within cap-20m: {len(reachable)} "
               "= 29 published + 2 new; the m=21 state "
               "(4,2,2,0) sits EXACTLY ON the cap (inc 420 = "
               "20*21); (5,2,2,0)@22 is 34 beyond (474 > 440)")
    LOG.append("E: no reachable LD-s-shape state violates the "
               "relation; none outside the prediction list; "
               "reachable == inc sublevel on all 88 (the "
               "Addendum-10 argument: BFS caps the cumulative "
               "PATH inc, inc is path-independent)")
    print(f"LDSS_WINDOW accounting OK "
          f"(reachable={len(reachable)})")

    # -- census visibility of the two new reachable states
    chains = json.load(open("nov-chains.json"))
    key_index = {}
    for ch in chains:
        for ms, st in ch["states"].items():
            key = ",".join("%d:%d" % tuple(b) for b in st)
            key_index.setdefault(key, []).append(
                (ch["idx"], int(ms)))
    for (a, c, s, t, m) in [(3, 2, 2, 0, 20), (4, 2, 2, 0, 21)]:
        key = ",".join("%d:%d" % b for b in
                       ldss_state(a, c, s, t, m))
        mem = key_index.get(key, [])
        if m == 20:
            ok(mem == [(20, 20)],
               f"E: (3,2,2,0)@20 census membership {mem}",
               log=False)
        else:
            ok(mem == [],
               f"E: (4,2,2,0)@21 census membership {mem}",
               log=False)
    LOG.append("E: new window states: (3,2,2,0)@20 IS chain "
               "20's m=20 member; (4,2,2,0)@21 is in NO "
               "published chain (an honest singleton beyond "
               "the census, first LD-s-only visible state)")
    print("LDSS_CENSUS_VISIBILITY OK")


def main():
    print("LDSS_GROUNDWORK preamble: LD-s(a,c,s,t) domain "
          "a>c>=2, s>=0, t>=0, m=a+(s+1)c+2s+3t+7")
    run_grammar()
    run_inc()
    run_census()
    run_window()
    print(f"LDSS_GROUNDWORK_OK checks={CHECKS[0]}")
    LOG.append(f"LDSS_GROUNDWORK_OK checks={CHECKS[0]}")
    out = {"checks": CHECKS[0], "log": LOG}
    with open("ldss-groundwork-log.json", "w") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
