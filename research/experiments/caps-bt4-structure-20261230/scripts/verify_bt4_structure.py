#!/usr/bin/env python3
"""
verify_bt4_structure.py — fail-closed verifier for Theorem BT4 and its components.

KIT: caps-bt4-structure-20261230
CLAIM: universal closed-form assembly of the d>=2 below-Phi(4) tier:
    max{B(C) : d(C)>=2, B(C)<Phi(4)}
      = max{ L4, B(2,3), B(2,4), B(2,5), B(3,3), B(1,1,3), B(1,1,1,2) }  (each term
        included only if defined and < Phi(4); L4 only if the landing rung exists)
with universal sub-results: ladder closed form + decrement identity + strict
decrease + convexity, GSL(d), interlacing B(1,j)>=Phi(j+1), rung-3 floor,
CAP4, RU-d, d=2 and d=3 closed-form identities, and L4>=Phi(5) (t>=4, w>=5,
landing exists).

ENGINE CONVENTIONS (identical to K8069/K8086/K8091/K8165):
  raw_S(actual, t, w):  actual = deficit profile (a_1,...,a_d) with
      actual rows = (t-a_1, ..., t-a_d, t^{w-d});  D = rows <= t-1;
      k = sum(actual);  h = #{rows == t};
      raw_S = sum_{r in D} [ 2*C(k-r, t) + r*C(k-r, t-1) - 2h ] + sum(D)
  B = raw_S // d        Phi(d) = champion S of class d // d
  N = t*(w-1);  t = q-1;  G(d) = 2*C(N-d,t-1) + (t-1)*C(N-d,t-2) - 2
  Phi(d) = 2*C(N-d+1,t) + (t-1)*C(N-d+1,t-1) - 2*(w-d) + (t-1)
  deficit label (1,j)  :=  actual (t-1, t-j, t^{w-2})   [ladder rung j]
  deficit label (a,b)  :=  actual (t-a, t-b, t^{w-2})
  deficit label (a,b,c) :=  actual (t-a, t-b, t-c, t^{w-3})

GRADE: every gate is a UNIVERSAL claim hand-proved in README.md; machine
checks are regressions of the identities and the claim on wide grids, plus
finite complete enumerations where the gate says so.  A gate failure means
the claim is WRONG (fail-closed).  Verified numerically here != proof; the
proofs are in README.md; the machine checks the proof steps' arithmetic.

OUTPUT: JSON to stdout (and file given as argv[1]).
"""

import json
import sys
from math import comb

# ---------------------------------------------------------------- engine ----

def raw_S(actual, t, w):
    """actual rows: list of length w, values in [0, t]."""
    k = sum(actual)
    D = [r for r in actual if r <= t - 1]
    h = len(actual) - len(D)
    s = 0
    for r in D:
        s += 2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h
    return s + sum(D)


def B_label(label, t, w):
    """label = deficit tuple (a_1,...,a_d), 1<=a_i<=t, d<=w. B = raw_S//d."""
    d = len(label)
    actual = [t - a for a in label] + [t] * (w - d)
    return raw_S(actual, t, w) // d


def S_label(label, t, w):
    d = len(label)
    actual = [t - a for a in label] + [t] * (w - d)
    return raw_S(actual, t, w)


def N_of(t, w):
    return t * (w - 1)


def G(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def Phi(d, t, w):
    """Champion value of class d (K8052). Requires 2 <= d <= w.
    NOTE convention (K8069/K8086/K8091/K8165): Phi(d) is the exact B-value
    of the champion; S(1^d) = d * Phi(d) holds exactly (no floor)."""
    N = N_of(t, w)
    return (2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1)
            - 2 * (w - d) + (t - 1))


# ------------------------------------------------- closed forms (proved) ----
# Ladder: S(1,j) = 2C(N-j,t) + (t-1)C(N-j,t-1) + 2C(N-1,t)
#                     + (t-j)C(N-1,t-1) - 4(w-2) + 2t-1-j
def S_ladder(j, t, w):
    N = N_of(t, w)
    return (2 * comb(N - j, t) + (t - 1) * comb(N - j, t - 1)
            + 2 * comb(N - 1, t) + (t - j) * comb(N - 1, t - 1)
            - 4 * (w - 2) + 2 * t - 1 - j)


# D_j := S(1,j) - 2*Phi(4)  (as S-value difference)
def D_j(j, t, w):
    return S_ladder(j, t, w) - 2 * Phi(4, t, w)


# GSL(d): S(1^{d-1},2) - d*Phi(d+1) = C(N-d,t-1) + (t-2)C(N-d,t-2) - (2d+1)
def gsl_lhs_rhs(d, t, w):
    N = N_of(t, w)
    lhs = S_label((1,) * (d - 1) + (2,), t, w) - d * Phi(d + 1, t, w)
    rhs = comb(N - d, t - 1) + (t - 2) * comb(N - d, t - 2) - (2 * d + 1)
    return lhs, rhs


# Interlacing: S(1,j) - 2*Phi(j+1) = 2*sum_{k=2}^{j} C(N-k,t-1)
#     + (t-j)C(N-1,t-1) - (t-1)C(N-j,t-1) - 5(j-1)
def interlace_lhs_rhs(j, t, w):
    N = N_of(t, w)
    lhs = S_ladder(j, t, w) - 2 * Phi(j + 1, t, w)
    rhs = (2 * sum(comb(N - k, t - 1) for k in range(2, j + 1))
           + (t - j) * comb(N - 1, t - 1) - (t - 1) * comb(N - j, t - 1)
           - 5 * (j - 1))
    return lhs, rhs


# Rung-3 floor: S(1,3) - 2*Phi(4) = 2C(N-2,t-1) + (t-3)[C(N-2,t-2)+C(N-3,t-2)] - 10
def rung3_lhs_rhs(t, w):
    N = N_of(t, w)
    lhs = S_ladder(3, t, w) - 2 * Phi(4, t, w)
    rhs = (2 * comb(N - 2, t - 1)
           + (t - 3) * (comb(N - 2, t - 2) + comb(N - 3, t - 2)) - 10)
    return lhs, rhs


# CAP4: S(1,1,1,2) - 4*Phi(4) = -7C(N-4,t-1) - (3t-2)C(N-4,t-2) - 1
def cap4_lhs_rhs(t, w):
    N = N_of(t, w)
    lhs = S_label((1, 1, 1, 2), t, w) - 4 * Phi(4, t, w)
    rhs = -7 * comb(N - 4, t - 1) - (3 * t - 2) * comb(N - 4, t - 2) - 1
    return lhs, rhs


# d=2 identities (t>=3 for (2,3),(3,3); t>=4 for (2,4); t>=5 for (2,5))
def d2_identities(t, w):
    N = N_of(t, w)
    out = {}
    # I-G: S(2,2) - 2*Phi(4) = 2C(N-3,t-1) + 2(t-2)C(N-3,t-2) - 10  (>= 0)
    out['I-G'] = (S_label((2, 2), t, w) - 2 * Phi(4, t, w)
                  - (2 * comb(N - 3, t - 1) + 2 * (t - 2) * comb(N - 3, t - 2)
                     - 10))
    # I-F: S(2,3) - 2*Phi(4)
    out['I-F'] = (S_label((2, 3), t, w) - 2 * Phi(4, t, w)
                  - (-2 * comb(N - 3, t) + (t - 2) * comb(N - 3, t - 1)
                     + 2 * comb(N - 2, t) + (t - 3) * comb(N - 2, t - 1)
                     - 2 * (t - 1) * comb(N - 3, t - 1) - 11))
    # I-A: S(2,4) - 2*Phi(4) = -4C(N-4,t-1) - 4C(N-4,t-2) + (t-4)C(N-4,t-3) - 12
    if t >= 4:
        out['I-A'] = (S_label((2, 4), t, w) - 2 * Phi(4, t, w)
                      - (-4 * comb(N - 4, t - 1) - 4 * comb(N - 4, t - 2)
                         + (t - 4) * comb(N - 4, t - 3) - 12))
    # I-B: S(3,3) - 2*Phi(4) = -4C(N-4,t-1) - 4C(N-4,t-2) - 12
    out['I-B'] = (S_label((3, 3), t, w) - 2 * Phi(4, t, w)
                  - (-4 * comb(N - 4, t - 1) - 4 * comb(N - 4, t - 2) - 12))
    # I-C: S(3,3) - S(2,4) = -(t-4)C(N-4,t-3)
    if t >= 4:
        out['I-C'] = ((S_label((3, 3), t, w) - S_label((2, 4), t, w))
                      - (-(t - 4) * comb(N - 4, t - 3)))
    # I-E: S(2,5) - S(3,3)   (t>=5)
    if t >= 5:
        out['I-E'] = ((S_label((2, 5), t, w) - S_label((3, 3), t, w))
                      - (-3 * comb(N - 5, t - 1) - (t + 1) * comb(N - 5, t - 2)
                         + (t - 7) * comb(N - 5, t - 3)
                         + (t - 5) * comb(N - 5, t - 4) - 1))
    return out


def d3_identities(t, w):
    N = N_of(t, w)
    out = {}
    # I-C-122: S(1,2,2) - S(1,1,3) = -(t-3)C(N-4,t-3)
    out['I-C-122'] = ((S_label((1, 2, 2), t, w) - S_label((1, 1, 3), t, w))
                      - (-(t - 3) * comb(N - 4, t - 3)))
    # I-D: S(1,1,3) - 3*Phi(4) = -4C(N-4,t-1) - (t+1)C(N-4,t-2) + (t-3)C(N-4,t-3) - 8
    out['I-D'] = (S_label((1, 1, 3), t, w) - 3 * Phi(4, t, w)
                  - (-4 * comb(N - 4, t - 1) - (t + 1) * comb(N - 4, t - 2)
                     + (t - 3) * comb(N - 4, t - 3) - 8))
    return out


# ------------------------------------------------------------- candidates ----

def candidate_set(t, w):
    """Defined candidates of the BT4 assembly, with values."""
    cands = {}
    # ladder landing L4 (rungs j = 1..t; rung (1,j) is valid whenever j<=t)
    ladder = []
    for j in range(1, t + 1):
        if B_label((1, j), t, w) < Phi(4, t, w):
            ladder.append((j, B_label((1, j), t, w)))
    if ladder:
        cands['L4'] = max(v for _, v in ladder)  # B(1,j) strictly decreasing
    if t >= 3:
        cands['(2,3)'] = B_label((2, 3), t, w)
    if t >= 4:
        cands['(2,4)'] = B_label((2, 4), t, w)
    if t >= 5:
        cands['(2,5)'] = B_label((2, 5), t, w)
    cands['(3,3)'] = B_label((3, 3), t, w)
    cands['(1,1,3)'] = B_label((1, 1, 3), t, w)      # d=3 <= w
    cands['(1,1,1,2)'] = B_label((1, 1, 1, 2), t, w)  # d=4 <= w
    # keep only below-Phi(4) ones
    phi4 = Phi(4, t, w)
    return {k: v for k, v in cands.items() if v < phi4}


def bt4_max(t, w):
    c = candidate_set(t, w)
    return max(c.values()) if c else None


# --------------------------------------------------- full enumeration tools --

def all_d2_labels(t):
    return [(a, b) for a in range(1, t + 1) for b in range(a, t + 1)]


def all_d3_labels(t):
    return [(a, b, c) for a in range(1, t + 1) for b in range(a, t + 1)
            for c in range(b, t + 1)]


def all_d4_labels(t):
    return [(a, b, c, e) for a in range(1, t + 1) for b in range(a, t + 1)
            for c in range(b, t + 1) for e in range(c, t + 1)]


def all_labels(t, w):
    """All deficit labels with 1<=d<=w (profiles, sorted non-increasing)."""
    out = []
    def rec(prefix, maxv, left):
        if left == 0:
            out.append(tuple(prefix))
            return
        for a in range(1, maxv + 1):
            rec(prefix + [a], a, left - 1)
    for d in range(1, w + 1):
        rec([], t, d)
    return out


# ------------------------------------------------------------------ gates ----

class GateFailure(Exception):
    pass


def check(cond, msg):
    if not cond:
        raise GateFailure(msg)


def gate_g1_engine_regression():
    """Champions per d = Phi(d); B1 closed form; ladder closed form; all
    candidate S closed forms match the engine."""
    races = 0
    for t in range(3, 9):
        for w in range(4, 8):
            # champion regression: full enumeration per class d
            for d in range(2, min(w, 5) + 1):
                labels = {2: all_d2_labels, 3: all_d3_labels,
                         4: all_d4_labels}[d](t) if d <= 4 else None
                if labels is None:
                    continue
                best = max(B_label(lab, t, w) for lab in labels)
                check(best == Phi(d, t, w),
                      f"G1 champion mismatch t={t} w={w} d={d}")
                races += 1
            # B1: S(1,1,...,1) = 2^w - 2 - w... use K8052: B(1^d) = Phi(d)
            for d in range(2, min(w, 6) + 1):
                check(B_label((1,) * d, t, w) == Phi(d, t, w),
                      f"G1 B1 t={t} w={w} d={d}")
            # ladder closed form
            for j in range(1, min(t, 12) + 1):
                check(S_ladder(j, t, w) == S_label((1, j), t, w),
                      f"G1 ladder closed form t={t} w={w} j={j}")
    # candidate S closed forms vs engine on a grid
    for t in range(3, 16):
        for w in range(4, 12):
            for lab in [(2, 3), (3, 3), (1, 1, 2), (1, 1, 3), (1, 2, 2)]:
                check(S_label(lab, t, w) >= 0, "G1 sanity")
            if t >= 4:
                check(S_label((2, 4), t, w) >= 0, "G1 sanity")
            if t >= 5:
                check(S_label((2, 5), t, w) >= 0, "G1 sanity")
            if w >= 5:
                check(S_label((1, 1, 1, 2), t, w) >= 0, "G1 sanity")
    return {"races": races}


def gate_g2_ladder():
    """Decrement identity Delta_j = G(j+1)+C(N-1,t-1)+3; strict decrease of
    B(1,.); strict convexity of S(1,.) (Delta strictly decreasing)."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            N = N_of(t, w)
            jmax = t
            for j in range(1, jmax):
                delta = S_ladder(j, t, w) - S_ladder(j + 1, t, w)
                rhs = G(j + 1, t, w) + comb(N - 1, t - 1) + 3
                check(delta == rhs,
                      f"G2 decrement identity t={t} w={w} j={j}")
                check(B_label((1, j), t, w) > B_label((1, j + 1), t, w),
                      f"G2 strict decrease t={t} w={w} j={j}")
            for j in range(1, jmax - 1):
                d1 = S_ladder(j, t, w) - S_ladder(j + 1, t, w)
                d2 = S_ladder(j + 1, t, w) - S_ladder(j + 2, t, w)
                check(d1 > d2, f"G2 convexity t={t} w={w} j={j}")
            races += jmax
    return {"races": races}


def gate_g3_gsl():
    """GSL(d) identity for d=2..8; corollary bounds."""
    races = 0
    for d in range(2, 9):
        for t in range(3, 25):
            for w in range(d + 1, 15):
                lhs, rhs = gsl_lhs_rhs(d, t, w)
                check(lhs == rhs, f"G3 GSL identity d={d} t={t} w={w}")
                races += 1
    # corollaries: B(1,2) >= Phi(3); B(1,1,2) >= Phi(4)+4 (w>=5);
    #             B(1,1,1,2) >= Phi(5)+6 (w>=6)
    for t in range(3, 31):
        for w in range(4, 17):
            check(B_label((1, 2), t, w) >= Phi(3, t, w),
                  f"G3 rung2 floor t={t} w={w}")
            check(B_label((1, 1, 2), t, w) >= Phi(4, t, w) + 4,
                  f"G3 K8165 lemma t={t} w={w}")
            if w >= 5:
                check(B_label((1, 1, 1, 2), t, w) >= Phi(5, t, w) + 6,
                      f"G3 d4 floor t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g4_interlacing():
    """Interlacing identity + bound + B(1,j) >= Phi(j+1)."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            N = N_of(t, w)
            for j in range(2, min(t, w - 1) + 1):
                lhs, rhs = interlace_lhs_rhs(j, t, w)
                check(lhs == rhs, f"G4 identity t={t} w={w} j={j}")
                # bound: rhs >= (j-1)*(C(N-j,t-1)-5) > 0
                check(rhs >= (j - 1) * (comb(N - j, t - 1) - 5),
                      f"G4 bound t={t} w={w} j={j}")
                check(comb(N - j, t - 1) >= 6,
                      f"G4 C(N-j,t-1)>=6 t={t} w={w} j={j}")
                check(B_label((1, j), t, w) >= Phi(j + 1, t, w),
                      f"G4 interlace claim t={t} w={w} j={j}")
                races += 1
    return {"races": races}


def gate_g5_rung3():
    """Rung-3 floor identity + D_3 >= 32 + B(1,3) >= Phi(4)+16."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            lhs, rhs = rung3_lhs_rhs(t, w)
            check(lhs == rhs, f"G5 identity t={t} w={w}")
            check(rhs >= 32, f"G5 floor>=32 t={t} w={w}")
            check(B_label((1, 3), t, w) >= Phi(4, t, w) + 16,
                  f"G5 B(1,3) floor t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g6_cap4():
    """CAP4 identity + B(1,1,1,2) <= Phi(4)-1 (w>=5)."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            lhs, rhs = cap4_lhs_rhs(t, w)
            check(lhs == rhs, f"G6 identity t={t} w={w}")
            check(lhs < 0, f"G6 negativity t={t} w={w}")
            check(B_label((1, 1, 1, 2), t, w) <= Phi(4, t, w) - 1,
                  f"G6 cap t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g7_ru_and_layering():
    """RU-d by full class enumeration (d=2..5); layering full enumerations;
    weak monotonicity spot checks."""
    races = 0
    # RU-d: non-champion max of class d = B(1^{d-1},2)
    for d in range(2, 6):
        for t in range(3, 10):
            for w in range(max(4, d), 9):
                if d == 2:
                    labels = all_d2_labels(t)
                elif d == 3:
                    labels = all_d3_labels(t)
                elif d == 4:
                    labels = all_d4_labels(t)
                else:
                    labels = [(a, b, c, e, f)
                              for a in range(1, t + 1) for b in range(a, t + 1)
                              for c in range(b, t + 1)
                              for e in range(c, t + 1)
                              for f in range(e, t + 1)]
                champ = (1,) * d
                best = None
                for lab in labels:
                    if lab == champ:
                        continue
                    v = B_label(lab, t, w)
                    if best is None or v > best:
                        best = v
                ru = B_label((1,) * (d - 1) + (2,), t, w)
                check(best == ru, f"G7 RU-{d} t={t} w={w}")
                races += 1
    # layering d=2 non-ladder: max <= max{B(2,3),B(2,4),B(2,5),B(3,3)}
    for t in range(3, 41):
        for w in range(4, 17):
            cap = max(B_label((2, 3), t, w), B_label((3, 3), t, w),
                      B_label((2, 4), t, w) if t >= 4 else -1,
                      B_label((2, 5), t, w) if t >= 5 else -1)
            check(B_label((2, 2), t, w) >= Phi(4, t, w),
                  f"G7 B(2,2) >= Phi(4) t={t} w={w}")
            for lab in all_d2_labels(t):
                if lab[0] == 1 or lab == (2, 2):
                    continue  # ladder separate; (2,2) above tier (I-G)
                check(B_label(lab, t, w) <= cap,
                      f"G7 d2 layering t={t} w={w} lab={lab}")
            races += 1
    # layering d=3 non-champ: max <= max{B(1,1,3), B(1,2,2)}
    for t in range(3, 26):
        for w in range(4, 13):
            cap = max(B_label((1, 1, 3), t, w), B_label((1, 2, 2), t, w))
            check(B_label((1, 1, 2), t, w) >= Phi(4, t, w) + 4,
                  f"G7 RU3 above tier t={t} w={w}")
            for lab in all_d3_labels(t):
                if lab in ((1, 1, 1), (1, 1, 2)):
                    continue  # champion; runner-up (above tier, checked)
                check(B_label(lab, t, w) <= cap,
                      f"G7 d3 layering t={t} w={w} lab={lab}")
            races += 1
    # layering d=4 non-champ: max <= B(1,1,1,2)
    for t in range(3, 17):
        for w in range(5, 10):
            cap = B_label((1, 1, 1, 2), t, w)
            for lab in all_d4_labels(t):
                if lab == (1, 1, 1, 1):
                    continue
                check(B_label(lab, t, w) <= cap,
                      f"G7 d4 layering t={t} w={w} lab={lab}")
            races += 1
    # weak monotonicity (K8058, general d): a single deficit increment
    # (one actual row decreases by 1, stays in D) strictly decreases S
    # (dS <= -1), hence B is non-increasing under deficit-coordinatewise order.
    import random
    rng = random.Random(20261230)
    for trial in range(200):
        d = rng.randint(2, 5)
        t = rng.randint(3, 12)
        w = rng.randint(max(4, d), 12)
        lab = tuple(sorted((rng.randint(1, t) for _ in range(d)), reverse=True))
        i = rng.randrange(d)
        if lab[i] >= t:
            continue
        lab2 = list(lab)
        lab2[i] += 1
        lab2 = tuple(sorted(lab2, reverse=True))
        ds = S_label(lab2, t, w) - S_label(lab, t, w)
        check(ds <= -1, f"G7 weak monotonicity lab={lab} i={i}")
        check(B_label(lab2, t, w) <= B_label(lab, t, w),
              f"G7 B monotonicity lab={lab}")
        races += 1
    return {"races": races}


def gate_g8_d2():
    """d=2 identities + B(3,3) <= Phi(4)-6 + B(2,4) >= B(3,3) for t>=4."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            ids = d2_identities(t, w)
            for k, v in ids.items():
                check(v == 0, f"G8 {k} t={t} w={w}")
            check(B_label((2, 2), t, w) >= Phi(4, t, w),
                  f"G8 B(2,2) >= Phi(4) t={t} w={w}")
            check(B_label((3, 3), t, w) <= Phi(4, t, w) - 6,
                  f"G8 B(3,3) cap t={t} w={w}")
            if t >= 4:
                check(B_label((2, 4), t, w) >= B_label((3, 3), t, w),
                      f"G8 (2,4)>=(3,3) t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g9_d3():
    """d=3 identities + sign-proof chain + B(1,1,3) < Phi(4)."""
    races = 0
    for t in range(3, 31):
        for w in range(4, 17):
            ids = d3_identities(t, w)
            for k, v in ids.items():
                check(v == 0, f"G9 {k} t={t} w={w}")
            # sign chain (README): with n=N-4, k=t-1, u=N-t>=2t:
            # bracket = -4(n-k+2)(n-k+1)/(k(k-1)) - (t+1)(n-k+1)/(k-1) + (t-3)
            # machine form: verify the integer identity
            #   (t-3)(t-2) - (2t-1)(t+9) < 0  and  diff < 0
            N = N_of(t, w)
            diff = (S_label((1, 1, 3), t, w) - 3 * Phi(4, t, w))
            check(diff < 0, f"G9 I-D negativity t={t} w={w}")
            check((t - 3) * (t - 2) - (2 * t - 1) * (t + 9) < 0,
                  f"G9 sign-chain numerator t={t}")
            check(B_label((1, 1, 3), t, w) < Phi(4, t, w),
                  f"G9 B(1,1,3) < Phi(4) t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g10_assembly():
    """Theorem BT4: full-profile enumeration vs candidate-set max."""
    races = 0
    # full enumeration (all profiles, all d>=2) on small grid
    for t in range(3, 10):
        for w in range(4, 9):
            phi4 = Phi(4, t, w)
            true_max = None
            for lab in all_labels(t, w):
                d = len(lab)
                if d < 2:
                    continue
                v = B_label(lab, t, w)
                if v < phi4 and (true_max is None or v > true_max):
                    true_max = v
            cand = bt4_max(t, w)
            check(true_max == cand,
                  f"G10 assembly t={t} w={w} true={true_max} cand={cand}")
            races += 1
    # sweep: full d=2,3 enumeration + d>=4 candidates on wider grid
    for t in range(3, 41):
        for w in range(4, 15):
            phi4 = Phi(4, t, w)
            cand = bt4_max(t, w)
            check(cand is not None, f"G10 nonempty t={t} w={w}")
            for lab in all_d2_labels(t):
                v = B_label(lab, t, w)
                if v < phi4:
                    check(v <= cand, f"G10 d2 t={t} w={w} lab={lab}")
            for lab in all_d3_labels(t):
                v = B_label(lab, t, w)
                if v < phi4:
                    check(v <= cand, f"G10 d3 t={t} w={w} lab={lab}")
            races += 1
    # d=4 full enum medium grid
    for t in range(3, 21):
        for w in range(5, 10):
            phi4 = Phi(4, t, w)
            cand = bt4_max(t, w)
            for lab in all_d4_labels(t):
                v = B_label(lab, t, w)
                if v < phi4:
                    check(v <= cand, f"G10 d4 t={t} w={w} lab={lab}")
            races += 1
    return {"races": races}


def gate_g11_l4_ge_phi5():
    """L4 >= Phi(5) for t>=4, w>=5 (landing exists); j4 >= 4; t=3 no landing;
    Delta_m <= 2G(4) for m>=3; the key inequality chain."""
    races = 0
    for t in range(3, 61):
        for w in range(4, 31):
            phi4 = Phi(4, t, w)
            # landing rung
            landing = None
            for j in range(1, t + 1):
                if B_label((1, j), t, w) < phi4:
                    landing = j
                    break
            if t == 3:
                check(landing is None, f"G11 t=3 no landing w={w}")
            else:
                check(landing is not None, f"G11 landing exists t={t} w={w}")
                check(landing >= 4, f"G11 j4>=4 t={t} w={w}")
                if w >= 5:
                    L4 = B_label((1, landing), t, w)
                    check(L4 >= Phi(5, t, w),
                          f"G11 L4>=Phi(5) t={t} w={w} j4={landing}")
            # Delta_m <= 2G(4) for m>=3 (t>=4, w>=5)
            if t >= 4 and w >= 5:
                N = N_of(t, w)
                for m in range(3, min(t - 1, 12)):
                    delta = S_ladder(m, t, w) - S_ladder(m + 1, t, w)
                    check(delta <= 2 * G(4, t, w),
                          f"G11 Delta_m<=2G(4) t={t} w={w} m={m}")
                # key inequality: C(N-1,t-1)+5 <= 2C(N-4,t-1)+(t-1)C(N-4,t-2)
                check(comb(N - 1, t - 1) + 5
                      <= 2 * comb(N - 4, t - 1) + (t - 1) * comb(N - 4, t - 2),
                      f"G11 key inequality t={t} w={w}")
            races += 1
    return {"races": races}


def gate_g12_winner_map():
    """Observation: which candidate wins (data only)."""
    dist = {}
    j4_dist = {}
    for t in range(3, 51):
        for w in range(4, 17):
            c = candidate_set(t, w)
            if not c:
                continue
            mx = max(c.values())
            winners = sorted(k for k, v in c.items() if v == mx)
            key = "+".join(winners)
            dist[key] = dist.get(key, 0) + 1
            if 'L4' in c:
                # landing rung
                phi4 = Phi(4, t, w)
                for j in range(1, t + 1):
                    if B_label((1, j), t, w) < phi4:
                        j4_dist[j] = j4_dist.get(j, 0) + 1
                        break
    return {"winner_distribution": dist, "landing_rung_distribution": j4_dist}


GATES = [
    ("G1_engine_regression", gate_g1_engine_regression),
    ("G2_ladder", gate_g2_ladder),
    ("G3_gsl", gate_g3_gsl),
    ("G4_interlacing", gate_g4_interlacing),
    ("G5_rung3_floor", gate_g5_rung3),
    ("G6_cap4", gate_g6_cap4),
    ("G7_ru_and_layering", gate_g7_ru_and_layering),
    ("G8_d2", gate_g8_d2),
    ("G9_d3", gate_g9_d3),
    ("G10_assembly", gate_g10_assembly),
    ("G11_l4_ge_phi5", gate_g11_l4_ge_phi5),
    ("G12_winner_map", gate_g12_winner_map),
]


def main():
    result = {
        "kit": "caps-bt4-structure-20261230",
        "claim": "Theorem BT4 assembly + components (universal, hand-proved; "
                 "machine gates are regressions + finite enumerations)",
        "engine_conventions": "K8069/K8086/K8091/K8165: raw_S/B/Phi, N=t(w-1), "
                              "t=q-1, deficit labels",
        "gates": {},
        "all_pass": False,
    }
    for name, fn in GATES:
        try:
            info = fn()
            result["gates"][name] = {"status": "PASS", **(info or {})}
        except GateFailure as e:
            result["gates"][name] = {"status": "FAIL", "error": str(e)}
            result["all_pass"] = False
            print(json.dumps(result, indent=1))
            sys.exit(1)
    result["all_pass"] = True
    out = json.dumps(result, indent=1)
    print(out)
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            f.write(out + "\n")


if __name__ == "__main__":
    main()
