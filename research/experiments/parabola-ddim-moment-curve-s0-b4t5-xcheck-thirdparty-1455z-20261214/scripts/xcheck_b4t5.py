#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Third-party INDEPENDENT xcheck of the five B4T template universal
proof kits published 2026-12-14 (fast lane, s0 parabola moment curve):

    K2334  parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214
    K2335  parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214
    K2336  parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214
    K2337  parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214
    K2338  parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214

INDEPENDENCE.  The census protocol (W(m) = ((0, m-1), (m+1, 4m)),
block-exchange push (i,j): x = w[i][0] -> x-1 paired with y =
w[j][1] -> y+1, skip x == y or x == y+2, adjacent-block merge,
per-step inc = 2(y-x)+2, cap = 20m, norm = sum of squares of the
block elements) is re-implemented HERE from the published kit
README propositions; nothing is imported from the 0930z blobs, the
kit verifiers, or any published census code.  The published closed
forms (final state F, inc, cap algebra, immortality condition,
death_m, footprint) are transcribed from the five kit READMEs (the
published propositions) and checked against the independent replay
/ algebra / census.

CHECKS.

X0  transport: every MANIFEST-sha256 pin of the five kits
    re-verified against the fetched blobs (kit files + pinned
    dependency blobs).  One FINDING is re-detected and disclosed:
    the b4t30 kit's dependency pin for pair_push_family.py has a
    1-hex-char typo (pin ...e47c6c... vs actual ...e47d6c...;
    63/64 chars match) -- a doc-level defect, harmless to the
    verifier runs (the verifier imports the blob by PATH, not by
    pin), repaired in a separate repin commit.

X1  independent replay grid.  For every parameter pair in the
    census domain (m0 <= 110) and m in {m0, m0+1, m0+2, m0+3,
    140, 200} (m >= m0 only): the grammar completes (no skipped
    push), the final state == published F(b,d,m), the total inc
    == published inc closed form, norm(F) - norm(W(m)) == total
    (independent norm), and every per-step inc >= 4.

X2  independent census biconditional.  Own BFS from W(m) at
    cap 20m for m in {12, 17, 23, 30, 45, 65, 90, 110}: every
    BFS state's recorded cumulative inc == norm(state)-norm(W)
    (the state-function property, checked on the whole census
    set); and for every template x every census-domain pair x
    every sampled m >= m0: grammar state in census(20m) <=>
    inc <= 20m, and BFS inc == grammar total.

X3  algebra.  (a) inc closed form == norm(F) - norm(W) as an
    exact multivariate POLYNOMIAL IDENTITY in (b, d, m) (own
    dense polynomial ring over Fractions).  (b) 20m - inc ==
    published cap form (identity).  (c) immortality: published
    condition <=> the independent linear criterion (inc <= 20m
    for all m >= m0), for every census-domain pair; immortal
    pairs additionally direct-checked on m in [m0, m0+40].
    (d) death law: for every census-domain windowed pair, the
    published death_m formula == the first m with inc > 20m
    (independent bounded search from m = 1), and the one-point
    windows (singletons visible at exactly m0) are exactly the
    published ones.

X4  footprint tie-in with the published b4-log.json (1145z kit,
    pinned): for each template, the groups whose collapsed push
    sequence equals the template's are exactly the published
    footprint (69 / 30 / 20 / 18 / 16 groups); every on-lattice
    group's mlo == m0 (census edge law), mhi == predicted
    (immortal -> 110, windowed -> death-1 capped at 110), ray
    inc coefficients == closed form, n == mhi-mlo+1 for rays,
    and every member state replay-verified against the group's
    published affine schema at every member m.  Off-lattice
    singleton groups (b4t12) replay-verified against their
    published schema and raw inc.  Cumulative counts recomputed:
    on-lattice rays 67+30+18+15+12 = 142 of the 226 clean rays,
    immortal 28+9+12+3+5 = 57 of the 83 immortal rays (K2331
    step 10's bookkeeping, independently reproduced).

Output: prints XCHECKB4T5_OK checks=<n>; writes xcheck-log.json.
Deterministic; run twice, byte-identical.
"""
import json
import os
import sys
from fractions import Fraction

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(KIT)
EXPROOT = os.path.dirname(ROOT)

MHI = 110
BFS_M = [12, 17, 23, 30, 45, 65, 90, 110]
CHECKS = [0]
BAD = [0]
LOG = {"findings": []}
CENS_CACHE = {}


def ok(cond, msg):
    CHECKS[0] += 1
    if not cond:
        BAD[0] += 1
        print("BAD: " + msg)


# ======================================================================
# Independent protocol implementation (from the published README
# propositions only; no import from any published code).
# ======================================================================

def W(m):
    return ((0, m - 1), (m + 1, 4 * m))


def push(state, i, j):
    """Block-exchange push (i, j): x = state[i][0] -> x-1 (leaves block i
    as (x+1, hi_i) if nonempty, creates singleton (x-1, x-1)); y =
    state[j][1] -> y+1 (leaves block j as (s_j, y-1) if nonempty,
    creates singleton (y+1, y+1)).  Returns None when the census
    would skip (x == y or x == y+2).  Adjacent/overlapping blocks
    merge; result sorted."""
    x = state[i][0]
    y = state[j][1]
    if x == y or x == y + 2:
        return None
    parts = []
    for h, (s, e) in enumerate(state):
        if h == i and h == j:
            if x + 1 <= y - 1:
                parts.append((x + 1, y - 1))
        elif h == i:
            if x + 1 <= e:
                parts.append((x + 1, e))
        elif h == j:
            if s <= y - 1:
                parts.append((s, y - 1))
        else:
            parts.append((s, e))
    parts.append((x - 1, x - 1))
    parts.append((y + 1, y + 1))
    parts.sort()
    merged = []
    for s, e in parts:
        if merged and s <= merged[-1][1] + 1:
            if e > merged[-1][1]:
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def fsq(n):
    """F(n) with F(n)-F(n-1) = n^2 for all integers n (exact)."""
    return n * (n + 1) * (2 * n + 1) // 6


def norm(state):
    t = 0
    for s, e in state:
        t += fsq(e) - fsq(s - 1)
    return t


def norm_W(m):
    return fsq(m - 1) - fsq(-1) + fsq(4 * m) - fsq(m)


def replay(grammar, m):
    """grammar: list of (i, j, count) run blocks.  Returns
    (completed, per_step_incs, total, state)."""
    st = W(m)
    incs = []
    for (i, j, cnt) in grammar:
        for _ in range(cnt):
            x, y = st[i][0], st[j][1]
            if x == y or x == y + 2:
                return False, incs, sum(incs), st
            incs.append(2 * (y - x) + 2)
            st = push(st, i, j)
            if st is None:
                return False, incs, sum(incs), st
    return True, incs, sum(incs), st


def census(m):
    """Independent BFS from W(m) at cap 20m.  Returns seen: state ->
    cumulative inc (a state function: norm(state)-norm(W))."""
    cap = 20 * m
    w = W(m)
    seen = {w: 0}
    frontier = [w]
    while frontier:
        nxt = []
        for st in frontier:
            base = seen[st]
            nb = len(st)
            for i in range(nb):
                for j in range(nb):
                    x, y = st[i][0], st[j][1]
                    if x == y or x == y + 2:
                        continue
                    inc = base + 2 * (y - x) + 2
                    if inc > cap:
                        continue
                    ns = push(st, i, j)
                    if ns is None or ns in seen:
                        continue
                    seen[ns] = inc
                    nxt.append(ns)
        frontier = nxt
    return seen


# ======================================================================
# Tiny exact dense multivariate polynomial ring (dict-keyed monomials,
# Fraction coefficients, operator overloading).
# ======================================================================

class Poly:
    def __init__(self, terms=None):
        self.t = dict(terms or {})

    @staticmethod
    def const(v):
        return Poly({(): Fraction(v)})

    @staticmethod
    def var(idx):
        return Poly({(idx,): Fraction(1)})

    def _add(self, o, sign):
        r = dict(self.t)
        if isinstance(o, int):
            o = Poly.const(o)
        if isinstance(o, Fraction):
            o = Poly({(): o})
        for k, v in o.t.items():
            r[k] = r.get(k, Fraction(0)) + sign * v
            if r[k] == 0:
                del r[k]
        return Poly(r)

    def __add__(self, o):
        return self._add(o, 1)

    __radd__ = __add__

    def __sub__(self, o):
        return self._add(o, -1)

    def __rsub__(self, o):
        if isinstance(o, int):
            o = Poly.const(o)
        return o._add(self, -1)

    def __mul__(self, o):
        if isinstance(o, int) or isinstance(o, Fraction):
            o = Poly({(): Fraction(o)})
        r = {}
        for ka, va in self.t.items():
            for kb, vb in o.t.items():
                k = tuple(sorted(ka + kb))
                r[k] = r.get(k, Fraction(0)) + va * vb
        return Poly({k: v for k, v in r.items() if v != 0})

    __rmul__ = __mul__

    def __neg__(self):
        return Poly({k: -v for k, v in self.t.items()})

    def __eq__(self, o):
        if isinstance(o, int):
            o = Poly.const(o)
        if not isinstance(o, Poly):
            return NotImplemented
        return self.t == o.t

    def __repr__(self):
        return "Poly(%r)" % (self.t,)


def poly_fsq6(p):
    """6 * F(p) = p(p+1)(2p+1) for a polynomial p.  The per-monomial
    division by 6 is not valid (only the value is divisible), so all
    symbolic norm identities are carried at 6x scale."""
    return p * (p + 1) * (2 * p + 1)


def poly_norm6(blocks):
    """blocks: tuple of (lo_poly, hi_poly).  6 * (sum of squares)."""
    t = Poly()
    for lo, hi in blocks:
        t = t + poly_fsq6(hi) - poly_fsq6(lo - 1)
    return t


# ======================================================================
# The five template specs, transcribed from the published kit READMEs.
# runs: list of ((i, j), count) with count an int or a param name.
# ======================================================================

def _mk(name, kitdir, runs, domain, m0, F, inc, capAB, immortal, death,
        footprint, onlattice):
    return {"name": name, "kit": kitdir, "runs": runs, "domain": domain,
            "m0": m0, "F": F, "inc": inc, "capAB": capAB,
            "immortal": immortal, "death": death, "footprint": footprint,
            "onlattice": onlattice}


SPECS = [
    # K2334: T(b,d) = (0,0),(0,1)^b,(1,1),(2,2)^d; b,d >= 1
    _mk(
        "b4t",
        "parabola-ddim-moment-curve-s0-l3-b4t-universal-1240z-20261214",
        [((0, 0), 1), ((0, 1), "b"), ((1, 1), 1), ((2, 2), "d")],
        lambda b, d: True,
        lambda b, d: b + 2 * d + 5,
        lambda b, d, m: ((-1 - b, -1 - b), (0, d),
                         (d + 2, m - 3 - b - d), (m - 1 - b - d, 4 * m)),
        lambda b, d, m: (4 + 2 * b + 2 * d) * m - 4 - 2 * b - 6 * d
                        - 2 * b * d - 2 * d * d,
        lambda b, d: (2 * (8 - b - d), 2 * (2 + b + 3 * d + b * d + d * d)),
        lambda b, d: b + d <= 8,
        lambda b, d: (2 + b + 3 * d + b * d + d * d, b + d - 8),
        {"groups": 69, "rays": 67, "singletons": 2},
        lambda cnts: cnts[0] == 1 and cnts[2] == 1,
    ),
    # K2335: T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(2,2)^d; b,d >= 1
    _mk(
        "b4t30",
        "parabola-ddim-moment-curve-s0-l3-b4t30-universal-1303z-20261214",
        [((0, 0), 1), ((0, 1), "b"), ((1, 1), 1), ((1, 2), "b"),
         ((1, 1), 1), ((2, 2), "d")],
        lambda b, d: True,
        lambda b, d: 2 * b + 2 * d + 7,
        lambda b, d, m: ((-1 - b, -b), (1, d + 1),
                         (d + 3, m - 2 * b - d - 4),
                         (m - 2 * b - d - 2, 4 * m)),
        lambda b, d, m: (6 + 4 * b + 2 * d) * m - 2 * b * b - 4 * b * d
                        - 2 * d * d - 10 * b - 10 * d - 12,
        lambda b, d: (2 * (7 - 2 * b - d), 2 * (b + d + 2) * (b + d + 3)),
        lambda b, d: 2 * b + d <= 7,
        lambda b, d: ((b + d + 2) * (b + d + 3), 2 * b + d - 7),
        {"groups": 30, "rays": 30, "singletons": 0},
        lambda cnts: cnts[0] == 1 and cnts[2] == 1 and cnts[3] == cnts[1]
        and cnts[4] == 1,
    ),
    # K2336: T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d; wedge b >= 2, 1 <= d <= b-1
    _mk(
        "b4t18",
        "parabola-ddim-moment-curve-s0-l3-b4t18-universal-1315z-20261214",
        [((0, 0), 1), ((0, 1), "b"), ((1, 1), 1), ((1, 2), "d")],
        lambda b, d: b >= 2 and 1 <= d <= b - 1,
        lambda b, d: b + d + 5,
        lambda b, d, m: ((-1 - b, -1 - b), (-d, -d),
                         (2, m - 3 - b - d), (m - 1 - b - d, 4 * m)),
        lambda b, d, m: (2 * b + 2 * d + 4) * m - 2 * b * d - 4 * d
                        - 2 * b - 4,
        lambda b, d: (2 * (8 - b - d), 2 * (b + 2) * (d + 1)),
        lambda b, d: b + d <= 8,
        lambda b, d: ((b + 2) * (d + 1), b + d - 8),
        {"groups": 20, "rays": 18, "singletons": 2},
        lambda cnts: cnts[0] == 1 and cnts[2] == 1,
    ),
    # K2337: T(b,e) = (0,0),(0,1)^b,(1,1),(1,2)^b,(1,1),(1,2)^b,(1,1),(2,2)^e
    # b,e >= 1; lattice relation c = d = b
    _mk(
        "b4t15",
        "parabola-ddim-moment-curve-s0-l3-b4t15-universal-1400z-20261214",
        [((0, 0), 1), ((0, 1), "b"), ((1, 1), 1), ((1, 2), "b"),
         ((1, 1), 1), ((1, 2), "b"), ((1, 1), 1), ((2, 2), "e")],
        lambda b, e: True,
        lambda b, e: 3 * b + 2 * e + 9,
        lambda b, e, m: ((-1 - b, 1 - b), (2, 2 + e),
                         (4 + e, m - 5 - 3 * b - e),
                         (m - 3 - 3 * b - e, 4 * m)),
        lambda b, e, m: (8 + 6 * b + 2 * e) * m - 6 * b * b - 6 * b * e
                        - 2 * e * e - 24 * b - 14 * e - 24,
        lambda b, e: (2 * (6 - 3 * b - e),
                      2 * (3 * b * b + 3 * b * e + e * e + 12 * b
                           + 7 * e + 12)),
        lambda b, e: 3 * b + e <= 6,
        lambda b, e: (3 * b * b + 3 * b * e + e * e + 12 * b + 7 * e + 12,
                      3 * b + e - 6),
        {"groups": 18, "rays": 15, "singletons": 3},
        lambda cnts: cnts[0] == 1 and cnts[2] == 1 and cnts[3] == cnts[1]
        and cnts[4] == 1 and cnts[5] == cnts[1] and cnts[6] == 1,
    ),
    # K2338: T(b,d) = (0,0),(0,1)^b,(1,1),(1,2)^d,(2,2),(2,3)^d
    # wedge b >= d+1 >= 2; lattice relation c = f (the two run counts equal)
    _mk(
        "b4t12",
        "parabola-ddim-moment-curve-s0-l3-b4t12-universal-1430z-20261214",
        [((0, 0), 1), ((0, 1), "b"), ((1, 1), 1), ((1, 2), "d"),
         ((2, 2), 1), ((2, 3), "d")],
        lambda b, d: b >= d + 1 and d >= 1,
        lambda b, d: b + 2 * d + 7,
        lambda b, d, m: ((-1 - b, -1 - b), (-d, 1 - d),
                         (3, m - b - 2 * d - 4),
                         (m - b - 2 * d - 2, 4 * m)),
        lambda b, d, m: (6 + 2 * b + 4 * d) * m
                        - (d + 1) * (4 * b + 2 * d + 12),
        lambda b, d: (2 * (7 - b - 2 * d),
                      2 * (d + 1) * (2 * b + d + 6)),
        lambda b, d: b + 2 * d <= 7,
        lambda b, d: ((d + 1) * (2 * b + d + 6), b + 2 * d - 7),
        {"groups": 16, "rays": 12, "singletons": 4},
        lambda cnts: cnts[0] == 1 and cnts[2] == 1 and cnts[4] == 1
        and cnts[3] == cnts[5],
    ),
]


def grammar_of(spec, params):
    b = params[0]
    d = params[1]
    vals = {"b": b, "d": d, "e": d}
    out = []
    for (ij, cnt) in spec["runs"]:
        c = cnt if isinstance(cnt, int) else vals[cnt]
        out.append((ij[0], ij[1], c))
    return out


def param_domain_pairs(spec):
    """Census-domain parameter pairs (m0 <= 110)."""
    out = []
    for b in range(1, MHI + 1):
        for d in range(1, MHI + 1):
            if spec["domain"](b, d) and spec["m0"](b, d) <= MHI:
                out.append((b, d))
    return out


# ======================================================================
# X0: transport (MANIFEST re-verification).
# ======================================================================

def part_X0():
    print("=== X0: transport (MANIFEST-sha256 pins of the five kits) ===")
    import hashlib
    npins = 0
    for spec in SPECS:
        man = os.path.join(EXPROOT, spec["kit"], "MANIFEST-sha256")
        with open(man) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                toks = line.split()
                if len(toks[0]) == 64 and len(toks) >= 2:
                    h, p = toks[0], " ".join(toks[1:])
                else:
                    p, h = toks[0], toks[-1]
                path = os.path.join(EXPROOT, spec["kit"], p)
                try:
                    with open(path, "rb") as f2:
                        calc = hashlib.sha256(f2.read()).hexdigest()
                except OSError:
                    calc = None
                ok(calc == h, "X0: pin mismatch %s/%s: pin %s got %s"
                   % (spec["name"], p, h, calc))
                npins += 1
                if calc != h:
                    LOG["findings"].append(
                        {"kit": spec["kit"], "path": p, "pin": h,
                         "actual": calc,
                         "note": "1-hex-char pin typo (63/64 match), "
                                 "doc-level; repaired by repin commit"})
    print("X0: %d pins re-verified across the five kits" % npins)


# ======================================================================
# X1: independent replay grid.
# ======================================================================

def part_X1():
    print("=== X1: independent replay grid ===")
    total_pts = 0
    for spec in SPECS:
        pts = 0
        mininc = None
        for params in param_domain_pairs(spec):
            b, d = params
            m0 = spec["m0"](b, d)
            for m in [m0, m0 + 1, m0 + 2, m0 + 3, 140, 200]:
                if m < m0:
                    continue
                g = grammar_of(spec, params)
                comp, incs, tot, st = replay(g, m)
                ok(comp, "X1 %s %s m=%d: grammar skipped a push"
                   % (spec["name"], params, m))
                F = spec["F"](b, d, m)
                ok(st == F, "X1 %s %s m=%d: state != F: %s vs %s"
                   % (spec["name"], params, m, st, F))
                incf = spec["inc"](b, d, m)
                ok(tot == incf, "X1 %s %s m=%d: total %d != inc form %d"
                   % (spec["name"], params, m, tot, incf))
                ok(norm(st) - norm_W(m) == tot,
                   "X1 %s %s m=%d: norm identity failed"
                   % (spec["name"], params, m))
                for s in incs:
                    ok(s >= 4, "X1 %s %s m=%d: per-step inc %d < 4"
                       % (spec["name"], params, m, s))
                    if mininc is None or s < mininc:
                        mininc = s
                pts += 1
        print("X1 %s: %d replay points, min per-step inc %s"
              % (spec["name"], pts, mininc))
        total_pts += pts
    print("X1 total points: %d" % total_pts)


# ======================================================================
# X2: independent census biconditional.
# ======================================================================

def part_X2():
    print("=== X2: independent census biconditional (own BFS) ===")
    cens = {}
    for m in BFS_M:
        seen = census(m)
        nw = norm_W(m)
        for st, inc in seen.items():
            ok(norm(st) - nw == inc,
               "X2 m=%d: BFS inc %d != norm diff %d for %s"
               % (m, inc, norm(st) - nw, st))
        cens[m] = seen
        print("X2 m=%d: %d census states, state-function property OK"
              % (m, len(seen)))
    CENS_CACHE.update(cens)
    for spec in SPECS:
        pts = 0
        for params in param_domain_pairs(spec):
            b, d = params
            m0 = spec["m0"](b, d)
            for m in BFS_M:
                if m < m0:
                    continue
                g = grammar_of(spec, params)
                comp, incs, tot, st = replay(g, m)
                ok(comp, "X2 %s %s m=%d: skip" % (spec["name"], params, m))
                vis = st in cens[m]
                want = spec["inc"](b, d, m) <= 20 * m
                ok(vis == want,
                   "X2 %s %s m=%d: biconditional failed (in=%s, inc<=cap=%s)"
                   % (spec["name"], params, m, vis, want))
                if vis:
                    ok(cens[m][st] == tot,
                       "X2 %s %s m=%d: BFS inc %d != grammar total %d"
                       % (spec["name"], params, m, cens[m][st], tot))
                pts += 1
        print("X2 %s: %d biconditional points OK" % (spec["name"], pts))


# ======================================================================
# X3: algebra (polynomial identities, immortality, death law).
# ======================================================================

def part_X3():
    print("=== X3: algebra ===")
    for spec in SPECS:
        b = Poly.var(0)
        d = Poly.var(1)
        m = Poly.var(2)
        # (a) inc == norm(F) - norm(W) as a polynomial identity
        #     (carried at 6x scale: 6*inc == 6*norm(F) - 6*norm(W))
        Fb = spec["F"](b, d, m)
        normF6 = poly_norm6(Fb)
        normW6 = poly_fsq6(m - 1) + poly_fsq6(4 * m) - poly_fsq6(m)
        inc_poly = spec["inc"](b, d, m)
        ok(6 * inc_poly == normF6 - normW6,
           "X3 %s: 6*inc != 6*(norm(F)-norm(W)) as a polynomial identity"
           % spec["name"])
        # (b) 20m - inc == published cap form (identity)
        A, B = spec["capAB"](b, d)
        ok(20 * m - inc_poly == A * m + B,
           "X3 %s: cap algebra identity failed" % spec["name"])
        print("X3 %s: inc/norm and cap-algebra polynomial identities OK"
              % spec["name"])
        # (c) immortality + (d) death law on the census domain
        n_imm = 0
        n_win = 0
        singletons = []
        for params in param_domain_pairs(spec):
            bb, dd = params
            m0 = spec["m0"](bb, dd)
            Ai, Bi = spec["capAB"](bb, dd)  # 20m - inc = Ai*m + Bi
            if Ai > 0:
                crit = Ai * m0 + Bi >= 0
            elif Ai == 0:
                crit = Bi >= 0
            else:
                crit = False
            ok(crit == spec["immortal"](bb, dd),
               "X3 %s %s: immortality classification mismatch "
               "(criterion %s, published %s)"
               % (spec["name"], params, crit, spec["immortal"](bb, dd)))
            if crit:
                n_imm += 1
                for mm in range(m0, m0 + 41):
                    ok(spec["inc"](bb, dd, mm) <= 20 * mm,
                       "X3 %s %s: immortal pair exceeded cap at m=%d"
                       % (spec["name"], params, mm))
            else:
                n_win += 1
                num, den = spec["death"](bb, dd)
                death = num // den + 1
                # independent search for the first m (from m = 1)
                # with inc > 20m
                mm = 1
                while spec["inc"](bb, dd, mm) <= 20 * mm:
                    mm += 1
                    if mm > 400000:
                        ok(False, "X3 %s %s: death search unbounded"
                           % (spec["name"], params))
                        break
                ok(mm == death,
                   "X3 %s %s: first-invisible m %d != death formula %d"
                   % (spec["name"], params, mm, death))
                if death == m0 + 1:
                    singletons.append((params, m0))
                    ok(spec["inc"](bb, dd, m0) <= 20 * m0,
                       "X3 %s %s: one-point window not visible at m0"
                       % (spec["name"], params))
        print("X3 %s: immortal %d, windowed %d, one-point windows %s"
              % (spec["name"], n_imm, n_win, singletons))
        LOG.setdefault("singletons", {})[spec["name"]] = singletons
        LOG.setdefault("immortal_counts", {})[spec["name"]] = n_imm
        LOG.setdefault("windowed_counts", {})[spec["name"]] = n_win


# ======================================================================
# X4: footprint tie-in with the published b4-log.json.
# ======================================================================

def collapse(pairs):
    out = []
    for p in pairs:
        p = tuple(p)
        if out and out[-1][0] == p:
            out[-1][1] += 1
        else:
            out.append([p, 1])
    return out


def part_X4():
    print("=== X4: footprint tie-in with b4-log.json ===")
    logpath = os.path.join(
        EXPROOT, "parabola-ddim-moment-curve-s0-b4-residual-"
        "1145z-20261214", "output", "b4-log.json")
    with open(logpath) as f:
        data = json.load(f)
    ok(data["checks"] == 273, "X4: b4-log checks != 273")
    tot_rays = 0
    tot_imm = 0
    for spec in SPECS:
        target = tuple(ij for ij, _c in spec["runs"])
        mem = [g for g in data["groups"]
               if tuple(p for p, _c in collapse(g["canon"])) == target]
        ok(len(mem) == spec["footprint"]["groups"],
           "X4 %s: footprint %d != published %d"
           % (spec["name"], len(mem), spec["footprint"]["groups"]))
        onlat = []
        offlat = []
        for g in mem:
            cnts = [c for _p, c in collapse(g["canon"])]
            if spec["onlattice"](cnts):
                onlat.append((g, cnts))
            else:
                offlat.append((g, cnts))
        n_ray = 0
        n_single = 0
        n_imm = 0
        for g, cnts in onlat:
            b = cnts[1]
            second = cnts[-1]
            params = (b, second)
            ok(spec["domain"](*params),
               "X4 %s: on-lattice counts %s outside domain"
               % (spec["name"], cnts))
            m0 = spec["m0"](*params)
            ok(g["mlo"] == m0,
               "X4 %s %s: mlo %d != m0 %d"
               % (spec["name"], params, g["mlo"], m0))
            if spec["immortal"](*params):
                want_hi = MHI
                n_imm += 1
            else:
                num, den = spec["death"](*params)
                want_hi = min(num // den, MHI)
                ok(want_hi >= m0,
                   "X4 %s %s: windowed group in log but death-1 < m0"
                   % (spec["name"], params))
            ok(g["mhi"] == want_hi,
               "X4 %s %s: mhi %d != predicted %d"
               % (spec["name"], params, g["mhi"], want_hi))
            # ray inc coefficients == closed form (affine in m)
            if g["kind"] != "singleton":
                incf = spec["inc"]
                slope = incf(*params, 1) - incf(*params, 0)
                inter = incf(*params, 0)
                ok(g["inc"] == [slope, inter],
                   "X4 %s %s: ray inc coeffs %s != closed form [%d, %d]"
                   % (spec["name"], params, g["inc"], slope, inter))
                ok(g["n"] == g["mhi"] - g["mlo"] + 1,
                   "X4 %s %s: ray not contiguous" % (spec["name"], params))
                n_ray += 1
            else:
                n_single += 1
                ok(g["n"] == 1 and g["mlo"] == g["mhi"],
                   "X4 %s %s: singleton not 1-point"
                   % (spec["name"], params))
                ok(g["inc"] == spec["inc"](*params, g["mlo"]),
                   "X4 %s %s: singleton inc %s != closed form %d"
                   % (spec["name"], params, g["inc"],
                      spec["inc"](*params, g["mlo"])))
            # member replay against the published affine schema
            # (rays/quasi carry "schema"; singleton groups carry the
            # raw inc only -- for those, membership in the independent
            # census at the single m is checked instead)
            holes = set(g.get("holes", []))
            for mm in range(g["mlo"], g["mhi"] + 1):
                if mm in holes:
                    continue
                gmr = grammar_of(spec, params)
                comp, incs, tot, st = replay(gmr, mm)
                ok(comp, "X4 %s %s m=%d: member replay skip"
                   % (spec["name"], params, mm))
                if "schema" in g:
                    schema = g["schema"]
                    want_state = tuple(
                        (lo[0] * mm + lo[1], hi[0] * mm + hi[1])
                        for lo, hi in schema)
                    ok(st == want_state,
                       "X4 %s %s m=%d: member state != schema: %s vs %s"
                       % (spec["name"], params, mm, st, want_state))
                else:
                    if mm not in CENS_CACHE:
                        CENS_CACHE[mm] = census(mm)
                    ok(st in CENS_CACHE[mm],
                       "X4 %s %s m=%d: singleton state not in the "
                       "independent census: %s"
                       % (spec["name"], params, mm, st))
                ok(tot == spec["inc"](*params, mm),
                   "X4 %s %s m=%d: member inc %d != closed form"
                   % (spec["name"], params, mm, tot))
        ok(n_ray == spec["footprint"]["rays"],
           "X4 %s: on-lattice rays %d != %d"
           % (spec["name"], n_ray, spec["footprint"]["rays"]))
        ok(n_single + len(offlat) == spec["footprint"]["singletons"],
           "X4 %s: singletons %d + off-lattice %d != %d"
           % (spec["name"], n_single, len(offlat),
              spec["footprint"]["singletons"]))
        # off-lattice groups (b4t12): replay at their single m and
        # check state == published schema (when carried) and
        # inc == published raw value; membership in the independent
        # census at that m is checked in all cases
        for g, cnts in offlat:
            ok(g["kind"] == "singleton",
               "X4 %s: off-lattice group not singleton: %s"
               % (spec["name"], g))
            ok(g["n"] == 1, "X4 %s: off-lattice group n != 1"
               % spec["name"])
            mm = g["mlo"]
            runs = []
            for (ij, _c), c in zip(spec["runs"], cnts):
                runs.append((ij[0], ij[1], c))
            comp, incs, tot, st = replay(runs, mm)
            ok(comp, "X4 %s off-lattice %s m=%d: replay skip"
               % (spec["name"], cnts, mm))
            if "schema" in g:
                schema = g["schema"]
                want_state = tuple(
                    (lo[0] * mm + lo[1], hi[0] * mm + hi[1])
                    for lo, hi in schema)
                ok(st == want_state,
                   "X4 %s off-lattice %s m=%d: state != schema: %s vs %s"
                   % (spec["name"], cnts, mm, st, want_state))
            if mm not in CENS_CACHE:
                CENS_CACHE[mm] = census(mm)
            ok(st in CENS_CACHE[mm],
               "X4 %s off-lattice %s m=%d: state not in the "
               "independent census: %s" % (spec["name"], cnts, mm, st))
            ok(tot == g["inc"],
               "X4 %s off-lattice %s m=%d: inc %d != published %s"
               % (spec["name"], cnts, mm, tot, g["inc"]))
        tot_rays += n_ray
        tot_imm += n_imm
        print("X4 %s: groups %d (rays %d + singletons %d + off-lattice "
              "%d), immortal %d -- OK"
              % (spec["name"], len(mem), n_ray, n_single, len(offlat),
                 n_imm))
    ok(tot_rays == 142, "X4: cumulative on-lattice rays %d != 142"
       % tot_rays)
    ok(tot_imm == 57, "X4: cumulative immortal rays %d != 57" % tot_imm)
    print("X4 cumulative: 142/226 clean rays, 57/83 immortal (K2331 "
          "step 10 bookkeeping independently reproduced)")


def main():
    print("=== Third-party independent xcheck: B4T template kits "
          "K2334-K2338 ===")
    part_X0()
    part_X1()
    part_X2()
    part_X3()
    part_X4()
    LOG["checks"] = CHECKS[0]
    LOG["bad"] = BAD[0]
    outpath = os.path.join(ROOT, "output", "xcheck-log.json")
    os.makedirs(os.path.dirname(outpath), exist_ok=True)
    with open(outpath, "w") as f:
        json.dump(LOG, f, indent=1, sort_keys=True)
    print("checks: %d" % CHECKS[0])
    if BAD[0] == 0:
        print("XCHECKB4T5_OK")
    else:
        print("XCHECKB4T5_BAD=%d" % BAD[0])
        sys.exit(1)


if __name__ == "__main__":
    main()
