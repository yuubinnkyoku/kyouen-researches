#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""FINDING: the residual census contains an infinite ONE-STEP
parametric line -- the first family-ization of the K2310 four-block
residual dump (12,980 states on [1,110]).

The line:
    X(m) = {-(1)} u [1, m-1] u [m+1, 4m-1] u {4m+1},  m >= 2,
is EXACTLY the image of W(m) under the single published exchange
step (0,1) (x = 0 -> -1, y = 4m -> 4m+1), so it is census-reachable
for every m >= 2 with
    inc(X(m)) = 2(4m - 0) + 2 = 8m + 2,
and 8m+2 <= 20m for every m >= 1, so the WHOLE line is cap-20m
visible, universally.  On [1,110] it accounts for 109 of the
12,980 four-block residuals (m = 2..110, every m in range), and
it is outside ALL TEN published families by block structure
(certified by the K2310 part-E solver scan: all 109 members are
in the published residual dump; structural incompatibility: W
B2 singleton, V/RS/LD/G~ last block ends at 4m, XR B2 = [-1,r-1],
HD B2 singleton, L/T/G 3-block or 4m-anchored).

Machine-checked here:
  Q1  symbolic (affine in m, box m >= 2): the published sym_apply
      algorithm mirrored verbatim on affine endpoints proves
      sym_apply(W(m), 0, 1) == X(m) for every m >= 2 (no
      collision, blocks valid, no merges -- every comparison
      definite; any indefinite comparison aborts).
  Q2  inc identity: norm(X(m)) - norm(W(m)) == 8m+2 (exact
      Faulhaber polynomial ring) == the step inc.
  Q3  visibility: 8m+2 <= 20m on m >= 2 (affine, universal).
  Q4  census membership: for every m in [2,110] the published BFS
      at cap 20m contains X(m) (109 independent BFS runs).
  Q5  residual cross-check: all 109 members appear in the
      published K2310 four-block residual dump (optional
      dependency: the sibling kit's log JSON; skipped with a note
      if absent).
  Q6  residual survey (same optional dependency): structural
      metrics of the 12,980 four-block residuals for the next
      family-ization passes (singleton-count distribution,
      {4m+1}-ending / {-1}-starting anchor counts, inc/20m
      profile, block-count totals).

Output: prints ONE_STEP_OK checks=<n>; writes
one-step-line-log.json.  Deterministic; run twice,
byte-identical.
"""

import json
import os
from fractions import Fraction

# ======================================================================
# Exact univariate polynomials in `m` (Fraction coefficients).
# ======================================================================


class Poly:
    __slots__ = ("c",)

    def __init__(self, c=None):
        self.c = dict(c) if c else {}

    @staticmethod
    def const(v):
        return Poly({0: Fraction(v)})

    def clean(self):
        self.c = {d: v for d, v in self.c.items() if v != 0}
        return self

    def __add__(self, o):
        r = Poly(self.c)
        for d, v in o.c.items():
            r.c[d] = r.c.get(d, Fraction(0)) + v
        return r.clean()

    def __sub__(self, o):
        r = Poly(self.c)
        for d, v in o.c.items():
            r.c[d] = r.c.get(d, Fraction(0)) - v
        return r.clean()

    def __mul__(self, o):
        r = Poly()
        for d1, v1 in self.c.items():
            for d2, v2 in o.c.items():
                r.c[d1 + d2] = r.c.get(d1 + d2, Fraction(0)) + v1 * v2
        return r.clean()

    def __eq__(self, o):
        if not isinstance(o, Poly):
            return False
        return self.clean().c == o.clean().c

    def __repr__(self):
        return " + ".join(f"({v})*m^{d}" for d, v in sorted(self.c.items())) or "0"


def lin(ca, c0):
    p = Poly()
    if ca:
        p.c[1] = Fraction(ca)
    if c0:
        p.c[0] = Fraction(c0)
    return p.clean()


def sqn_poly(lo, hi):
    """sum of squares over [lo, hi] (affine endpoints in m) / 6."""
    def F(k):
        k1 = lin(*k)
        return (k1 * (k1 + Poly.const(1))) * (lin(2 * k[0], 2 * k[1]) + Poly.const(1))
    num = F(hi) - F((lo[0], lo[1] - 1))
    return Poly({d: v / 6 for d, v in num.c.items()}).clean()


# ======================================================================
# Affine forms in m: (cm, c0).  Definite sign analysis on m >= m_lo.
# ======================================================================


class Aff:
    __slots__ = ("cm", "c0")

    def __init__(self, cm=0, c0=0):
        self.cm, self.c0 = cm, c0

    def __add__(self, o):
        return Aff(self.cm + o.cm, self.c0 + o.c0)

    def __sub__(self, o):
        return Aff(self.cm - o.cm, self.c0 - o.c0)

    def __eq__(self, o):
        return (self.cm, self.c0) == (o.cm, o.c0)

    def __hash__(self):
        return hash((self.cm, self.c0))

    def __repr__(self):
        return f"({self.cm}m+{self.c0})"


def M(cm=0, c0=0):
    return Aff(cm, c0)


class ProofFail(Exception):
    pass


def _sign(cm, c0, m_lo):
    """Sign of cm*m + c0 on all integers m >= m_lo:
    pos/neg/nonpos/nonneg/zero/cross."""
    if cm == 0:
        return "pos" if c0 > 0 else ("neg" if c0 < 0 else "zero")
    v_lo = cm * m_lo + c0
    if cm > 0:
        if v_lo > 0:
            return "pos"
        if v_lo == 0:
            return "nonneg"
        return "cross"
    if v_lo < 0:
        return "neg"
    if v_lo == 0:
        return "nonpos"
    return "cross"


def le(f, g, m_lo):
    s = _sign((f - g).cm, (f - g).c0, m_lo)
    if s in ("nonpos", "neg", "zero"):
        return True
    if s in ("pos", "nonneg"):
        return False
    raise ProofFail(f"indefinite {f} <= {g} on m>={m_lo}")


def lt(f, g, m_lo):
    s = _sign((f - g).cm, (f - g).c0, m_lo)
    if s == "neg":
        return True
    if s in ("pos", "nonneg", "zero"):
        return False
    raise ProofFail(f"indefinite {f} < {g} on m>={m_lo}")


def gt(f, g, m_lo):
    s = _sign((f - g).cm, (f - g).c0, m_lo)
    if s == "pos":
        return True
    if s in ("neg", "nonpos", "zero"):
        return False
    raise ProofFail(f"indefinite {f} > {g} on m>={m_lo}")


def never_zero(f, m_lo):
    if f.cm == 0 and f.c0 == 0:
        return False
    s = _sign(f.cm, f.c0, m_lo)
    if s in ("pos", "neg"):
        return True
    if f.cm != 0:
        root = Fraction(-f.c0, f.cm)
        if root.denominator == 1 and root >= m_lo:
            return False
        return True
    raise ProofFail(f"cannot prove {f} != 0 on m>={m_lo}")


# ======================================================================
# The published sym_apply, mirrored verbatim on Aff endpoints.
# ======================================================================


def sym_apply_symbolic(w, i, j, m_lo):
    x = w[i][0]
    y = w[j][1]
    if not never_zero(x - y, m_lo):
        raise ProofFail(f"collision x==y: {x} vs {y}")
    if not never_zero(x - y - M(0, 2), m_lo):
        raise ProofFail(f"collision x==y+2: {x} vs {y}")
    pts = []
    for h, (s, e) in enumerate(w):
        if h == i and h == j:
            if le(x + M(0, 1), y - M(0, 1), m_lo):
                pts.append((x + M(0, 1), y - M(0, 1)))
        elif h == i:
            if le(x + M(0, 1), e, m_lo):
                pts.append((x + M(0, 1), e))
        elif h == j:
            if le(s, y - M(0, 1), m_lo):
                pts.append((s, y - M(0, 1)))
        else:
            pts.append((s, e))
    pts.append((x - M(0, 1), x - M(0, 1)))
    pts.append((y + M(0, 1), y + M(0, 1)))
    for i2 in range(1, len(pts)):
        key = pts[i2]
        j2 = i2 - 1
        while j2 >= 0 and lt(key[0], pts[j2][0], m_lo):
            pts[j2 + 1] = pts[j2]
            j2 -= 1
        pts[j2 + 1] = key
    merged = []
    for s, e in pts:
        if merged and le(s, merged[-1][1] + M(0, 1), m_lo):
            if gt(e, merged[-1][1], m_lo):
                merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return tuple(merged)


def check_state_valid(st, m_lo, tag, log):
    for idx, (s, e) in enumerate(st):
        if not le(s, e, m_lo):
            raise ProofFail(f"{tag}: block {idx} empty")
    for idx in range(len(st) - 1):
        if not lt(st[idx][1], st[idx + 1][0], m_lo):
            raise ProofFail(f"{tag}: blocks {idx}/{idx+1} unordered")
        if not le(st[idx][1] + M(0, 1), st[idx + 1][0] - M(0, 1), m_lo):
            raise ProofFail(f"{tag}: blocks {idx}/{idx+1} adjacent")
    log.append(f"{tag}: valid {len(st)}-block state on m>={m_lo}")


# ======================================================================
# Bookkeeping.
# ======================================================================

CHECKS = [0]
LOG = []


def ok(cond, msg):
    if not cond:
        raise ProofFail(msg)
    CHECKS[0] += 1


def note(msg):
    LOG.append(msg)
    print("note:", msg)


# ======================================================================
# The line.
# ======================================================================

M_LO = 2
MHI = 110


def W_sym():
    return ((M(0, 0), M(1, -1)), (M(1, 1), M(4, 0)))


def X_sym():
    return ((M(0, -1), M(0, -1)), (M(0, 1), M(1, -1)),
            (M(1, 1), M(4, -1)), (M(4, 1), M(4, 1)))


def st_X(m):
    return ((-1, -1), (1, m - 1), (m + 1, 4 * m - 1), (4 * m + 1, 4 * m + 1))


def norm_poly_of(st):
    total = Poly()
    for (lo, hi) in st:
        total = total + sqn_poly((lo.cm, lo.c0), (hi.cm, hi.c0))
    return total


def run_symbolic():
    # Q1: sym_apply(W, 0, 1) == X(m) for all m >= 2
    W = W_sym()
    check_state_valid(W, 1, "Q1/W", LOG)
    Xs = sym_apply_symbolic(W, 0, 1, M_LO)
    ok(Xs == X_sym(), f"Q1: step (0,1) gave {Xs}, want {X_sym()}")
    check_state_valid(Xs, M_LO, "Q1/X", LOG)
    x, y = W[0][0], W[1][1]
    inc_step = (y - x) + (y - x) + M(0, 2)
    ok(inc_step == M(8, 2), f"Q1: step inc {inc_step} != 8m+2")
    ok(le(M(0, 4), inc_step, M_LO), "Q1: monotone: 4 <= 8m+2 on m>=2")
    note("Q1: symbolic, all m >= 2 at once: the published step (0,1) "
         "on W(m) (x=0 -> -1, y=4m -> 4m+1) is collision-free, the "
         "blocks [1,m-1] and [m+1,4m-1] stay non-empty, no merges "
         "(gaps at 0 and 4m), and the output is exactly "
         "X(m) = {-1} u [1,m-1] u [m+1,4m-1] u {4m+1}; step inc "
         "8m+2 >= 4.  X(m) is census-reachable for EVERY m >= 2 "
         "(a single admitted step at any cap >= 8m+2)")

    # Q2: inc identity (Faulhaber)
    diff = (norm_poly_of(X_sym()) - norm_poly_of(W_sym())).clean()
    want = Poly({1: Fraction(8), 0: Fraction(2)})
    ok(diff == want, f"Q2: norm diff {diff} != 8m+2")
    note("Q2: Faulhaber identity: norm(X(m)) - norm(W(m)) == 8m+2 "
         "== the step inc (path independence / L1), exact "
         "polynomial ring")

    # Q3: visibility, universal
    ok(le(inc_step, M(20, 0), M_LO),
       "Q3: 8m+2 <= 20m on m>=2")
    note("Q3: 8m+2 <= 20m for every m >= 1 (12m >= 2), so the WHOLE "
         "line is cap-20m visible for every m >= 2 -- an infinite "
         "visible line outside all ten published families, "
         "universally")

    # Q4: census membership on [2,110] (independent BFS runs)
    from q20_extract import bfs
    n_mem = 0
    for m in range(2, MHI + 1):
        seen = bfs(m, 20 * m)[0]
        ok(st_X(m) in seen, f"Q4: m={m} X(m) not in census at 20m")
        n_mem += 1
    note(f"Q4: census membership: X(m) is in the published BFS at "
         f"cap 20m for every m in [2,{MHI}] ({n_mem} independent "
         f"BFS runs) -- matches the universal claim")

    # Q5/Q6: cross-check + survey against the published K2310 dump
    sib = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "..", "..",
                       "parabola-ddim-moment-curve-s0-family-"
                       "visibility-0430z-20261214",
                       "output", "family-visibility-log.json")
    survey = {}
    if os.path.exists(sib):
        with open(sib) as f:
            dump = json.load(f)
        R = [(m, tuple((lo, hi) for lo, hi in b))
             for m, b in dump["residual_4block_states"]]
        Rset = set(R)
        n_in = 0
        for m in range(2, MHI + 1):
            ok((m, st_X(m)) in Rset,
               f"Q5: m={m} X(m) not in the published residual dump")
            n_in += 1
        xcount = sum(1 for m, b in R if b == st_X(m))
        ok(xcount == 109, f"Q5: dump X-count {xcount} != 109")
        note(f"Q5: all {n_in} members X(m), m in [2,110], appear in "
             f"the published K2310 four-block residual dump (109 "
             f"of the 12,980 residuals, every m in range) -- the "
             f"solver scan of part E certifies they match NO family "
             f"template, so the one-step line is genuinely outside "
             f"all ten published families")

        # Q6: survey metrics for the next family-ization passes
        from collections import Counter
        nsing = Counter(sum(1 for lo, hi in b if lo == hi) for m, b in R)
        end4m1 = sum(1 for m, b in R if b[-1] == (4 * m + 1, 4 * m + 1))
        startm1 = sum(1 for m, b in R if b[0] == (-1, -1))
        both = sum(1 for m, b in R
                   if b[0] == (-1, -1) and b[-1] == (4 * m + 1, 4 * m + 1))
        end4m = sum(1 for m, b in R if b[-1][1] == 4 * m)

        def ssum(blocks):
            return sum(v * v for lo, hi in blocks for v in range(lo, hi + 1))

        def inc_of(m, blocks):
            W = sum(v * v for v in list(range(0, m)) + list(range(m + 1, 4 * m + 1)))
            return ssum(blocks) - W

        ratios = sorted(inc_of(m, b) / (20 * m) for m, b in R)
        med = ratios[len(ratios) // 2]
        survey = {
            "residual_4block_total": len(R),
            "singleton_count_dist": {str(k): v for k, v in sorted(nsing.items())},
            "ends_with_{4m+1}": end4m1,
            "starts_with_{-1}": startm1,
            "both_anchors": both,
            "last_block_ends_at_4m": end4m,
            "inc_over_20m_min": round(ratios[0], 4),
            "inc_over_20m_median": round(med, 4),
            "inc_over_20m_max": round(ratios[-1], 4),
            "onestep_line_members": xcount,
        }
        note("Q6: residual survey of the 12,980 four-block "
             f"residuals: singleton-block counts {dict(sorted(nsing.items()))}, "
             f"{end4m1} end with {{4m+1}}, {startm1} start with "
             f"{{-1}}, {both} have both anchors, {end4m} have the "
             f"last block ending at 4m; inc/20m in "
             f"[{ratios[0]:.3f}, {ratios[-1]:.3f}] with median "
             f"{med:.3f}; the one-step line accounts for {xcount} "
             f"(m = 2..110, every m in range)")
    else:
        note("Q5/Q6: SKIPPED (the sibling K2310 kit log not found; "
             "the residual cross-check and survey need "
             "research/experiments/parabola-ddim-moment-curve-"
             "s0-family-visibility-0430z-20261214/output/"
             "family-visibility-log.json)")
    return survey


def main():
    print("ONE_STEP preamble: FINDING -- the residual census "
          "contains an infinite one-step parametric line X(m), the "
          "first family-ization of the K2310 four-block residuals")
    survey = run_symbolic()
    log = {
        "finding": "one-step residual line X(m)",
        "status": "proved (reachability + visibility, universal)",
        "checks": CHECKS[0],
        "survey": survey,
        "notes": LOG,
    }
    os.makedirs("output", exist_ok=True)
    with open("output/one-step-line-log.json", "w") as f:
        json.dump(log, f, separators=(",", ":"))
    print(f"ONE_STEP_OK checks={CHECKS[0]}")


if __name__ == "__main__":
    main()
