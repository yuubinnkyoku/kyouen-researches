#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
K8166 verifier: BT4-side (d>=2) closed forms for the below-Phi(4) tier (m=3).

Engine conventions identical to K8069/K8086/K8091/K8165 (caps row-profile model):
  raw_S(profile, t) = sum_{r in D} [2*C(k-r, t) + r*C(k-r, t-1) - 2*h] + sum(D)
      k = sum(profile), D = {rows <= t-1}, h = #{rows == t}
  B(profile) = raw_S // |D|          (None when D is empty, i.e. d=0)
  Phi(d) = 2*C(N-d+1, t) + (t-1)*C(N-d+1, t-1) - 2*(w-d) + (t-1),  N = t*(w-1), t = q-1
  step s = C(N, t-1) + 1,  B1(x) = Phi(1) - (t-1-x)*s   (d=1 chain, K8086/K8165)

Deficit notation: a low row r (<= t-1) has deficit j = t - r in [1, t].
A family is a deficit multiset (j_1..j_d); profile = (t-j_1,..,t-j_d, t^{w-d}).
E = sum of deficits, k = N + t - E, k - r_i = N + j_i - E.

RESULTS verified here (all universal identities unless marked observation):
  Lemma S   (universal): S(j_1..j_d) = sum_i [2*C(N+j_i-E, t) + (t-j_i)*C(N+j_i-E, t-1)]
                          - 2*d*(w-d) + d*t - E
  Lemma V   (universal): V := d*Phi(4) - S = 2d*C(N-3,t) + d*(t-1)*C(N-3,t-1)
                          - sum_i [2*C(N+j_i-E,t) + (t-j_i)*C(N+j_i-E,t-1)]
                          + 7d - 2*d^2 + E
  Prop delta (universal): B = Phi(4) - ceil(V/d);  family is below Phi(4) iff V >= 1.
  Corollary (3,3) (universal): V_(3,3) = 4*C(N-3,t-1) + 12  (always even),
                          delta_(3,3) = 2*C(N-3,t-1) + 6 exactly; always below Phi(4).
  Ladder family (universal, j-parameterized):
      V_L(j) = 4*C(N-3,t) + 2*(t-1)*C(N-3,t-1) - 2*C(N-1,t) - (t-j)*C(N-1,t-1)
               - 2*C(N-j,t) - (t-1)*C(N-j,t-1) + j + 7
  Clean forms (universal, mixed N-3/N-4 basis):
      V_(2,3)   = C(N-3,t-1) - (t-3)*C(N-3,t-2) + 11
      V_(2,4)   = 4*C(N-3,t-1) - (t-4)*C(N-4,t-3) + 12
      V_(1,1,3) = 4*C(N-3,t-1) + (t-3)*(C(N-4,t-2) - C(N-4,t-3)) + 8
      V_L(4)    = C(N-3,t-1) - (2t-6)*C(N-3,t-2) - (t-4)*C(N-3,t-3)
                  + (t-3)*C(N-4,t-2) + 11
  Normalized tables (universal): base-N-8 coefficient tables for the catalog
      {L(4..8), (2,3), (2,4), (2,5), (3,3), (1,1,3), (1,2,3), (1,1,4), (1,1,1,2)}
      (machine-derived by exact Pascal down-conversion; checked vs Lemma V).
  Cross-checks (observation support):
      H6a: full enumeration t=3..12, w=4..8  -> d>=2 side == closed-form candidate min
           (candidates = full ladder j=2..t + {(2,3),(2,4),(3,3),(1,1,3)} + spine Phi(5));
           d>=5 side == Phi(5) when w >= 5.
      H6b: d=2,3,4 full sweep + spine, t=10..28, w=4..10 -> same equality.
  Winner map (observation): H7 on t=3..60, w=4..30 via closed forms only,
      with the d=1 side from the K8165 I4-map machinery (rho4), tier winner,
      histograms; K8165 Theorem I4-map regression on the same grid.

Gates (all fail-closed):
  H1 engine + champion regression
  H2 Lemma S identity
  H3 Lemma V identity
  H4 ladder closed form + clean forms + normalized tables
  H5 delta = ceil(V/d), champ4 exactness, (3,3) parity
  H6 enumeration cross-checks (checkpointed)
  H7 winner map (observation; checkpointed)

Standard library only.  --max-seconds enables checkpoint/resume.
"""
import argparse
import json
import os
import sys
import time
from itertools import combinations_with_replacement
from math import comb

T0 = time.time()
MAX_SECONDS = None
CHECKPOINT = None


class TimeBudgetExceeded(Exception):
    pass


def tick():
    if MAX_SECONDS is not None and (time.time() - T0) > MAX_SECONDS:
        raise TimeBudgetExceeded()


def sc(n, k):
    """safe comb: 0 for k<0 or n<0 or k>n (standard convention)."""
    if k < 0 or n < 0 or k > n:
        return 0
    return comb(n, k)


# ----------------------------------------------------------------------------
# engine
# ----------------------------------------------------------------------------

def raw_S(profile, t):
    k = sum(profile)
    D = [r for r in profile if r <= t - 1]
    if not D:
        return None
    h = sum(1 for r in profile if r == t)
    total = 0
    for r in D:
        total += 2 * comb(k - r, t) + r * comb(k - r, t - 1) - 2 * h
    total += sum(D)
    return total


def B(profile, t):
    D = [r for r in profile if r <= t - 1]
    if not D:
        return None
    return raw_S(profile, t) // len(D)


def N_of(t, w):
    return t * (w - 1)


def Phi(d, t, w):
    N = N_of(t, w)
    return 2 * comb(N - d + 1, t) + (t - 1) * comb(N - d + 1, t - 1) \
        - 2 * (w - d) + (t - 1)


def step_s(t, w):
    return comb(N_of(t, w), t - 1) + 1


def B1_closed(x, t, w):
    N = N_of(t, w)
    return 2 * comb(N, t) + x * comb(N, t - 1) - 2 * (w - 1) + x


def G_of(d, t, w):
    """G(d) = Phi(d) - Phi(d+1) = 2*C(N-d,t-1) + (t-1)*C(N-d,t-2) - 2 (Pascal)."""
    N = N_of(t, w)
    return 2 * comb(N - d, t - 1) + (t - 1) * comb(N - d, t - 2) - 2


def profile_of(deficits, t, w):
    return tuple(t - j for j in deficits) + (t,) * (w - len(deficits))


# ----------------------------------------------------------------------------
# closed forms
# ----------------------------------------------------------------------------

def S_form(deficits, t, w):
    """Lemma S (universal)."""
    d = len(deficits)
    E = sum(deficits)
    N = N_of(t, w)
    total = 0
    for j in deficits:
        total += 2 * sc(N + j - E, t) + (t - j) * sc(N + j - E, t - 1)
    total -= 2 * d * (w - d)
    total += d * t - E
    return total


def V_general(deficits, t, w):
    """Lemma V (universal): d*Phi(4) - S."""
    d = len(deficits)
    E = sum(deficits)
    N = N_of(t, w)
    total = 2 * d * sc(N - 3, t) + d * (t - 1) * sc(N - 3, t - 1)
    for j in deficits:
        total -= 2 * sc(N + j - E, t) + (t - j) * sc(N + j - E, t - 1)
    total += 7 * d - 2 * d * d + E
    return total


def V_ladder(j, t, w):
    """Ladder family L(j) = deficits (j, 1), closed form (universal)."""
    N = N_of(t, w)
    return (4 * sc(N - 3, t) + 2 * (t - 1) * sc(N - 3, t - 1)
            - 2 * sc(N - 1, t) - (t - j) * sc(N - 1, t - 1)
            - 2 * sc(N - j, t) - (t - 1) * sc(N - j, t - 1) + j + 7)


def V_33(t, w):
    """Corollary: V_(3,3) = 4*C(N-3,t-1) + 12."""
    return 4 * sc(N_of(t, w) - 3, t - 1) + 12


def V_23(t, w):
    N = N_of(t, w)
    return sc(N - 3, t - 1) - (t - 3) * sc(N - 3, t - 2) + 11


def V_24(t, w):
    N = N_of(t, w)
    return 4 * sc(N - 3, t - 1) - (t - 4) * sc(N - 4, t - 3) + 12


def V_113(t, w):
    N = N_of(t, w)
    return 4 * sc(N - 3, t - 1) + (t - 3) * (sc(N - 4, t - 2) - sc(N - 4, t - 3)) + 8


def V_L4(t, w):
    N = N_of(t, w)
    return (sc(N - 3, t - 1) - (2 * t - 6) * sc(N - 3, t - 2)
            - (t - 4) * sc(N - 3, t - 3) + (t - 3) * sc(N - 4, t - 2) + 11)


# normalized base-N-8 tables: family -> (d, deficits, {koff: poly}, const)
TABLES = {
    "L(4)":     (2, [4, 1], {-8: [4, -1], -7: [26, -7], -6: [68, -19], -5: [93, -26], -4: [72, -19], -3: [32, -7], -2: [8, -1], -1: [1, 0]}, [11, 0]),
    "L(5)":     (2, [5, 1], {-8: [5, -1], -7: [33, -7], -6: [89, -19], -5: [127, -25], -4: [106, -16], -3: [56, -4], -2: [20, 0], -1: [4, 0]}, [12, 0]),
    "L(6)":     (2, [6, 1], {-8: [6, -1], -7: [40, -7], -6: [110, -19], -5: [162, -25], -4: [140, -15], -3: [77, -2], -2: [30, 1], -1: [7, 0]}, [13, 0]),
    "L(7)":     (2, [7, 1], {-8: [7, -1], -7: [47, -7], -6: [131, -19], -5: [197, -25], -4: [175, -15], -3: [97, -1], -2: [38, 2], -1: [10, 0]}, [14, 0]),
    "L(8)":     (2, [8, 1], {-8: [8, -1], -7: [54, -7], -6: [152, -19], -5: [232, -25], -4: [210, -15], -3: [118, -1], -2: [44, 3], -1: [13, 0]}, [15, 0]),
    "(2,3)":    (2, [2, 3], {-7: [3, -1], -6: [16, -5], -5: [35, -10], -4: [40, -10], -3: [25, -5], -2: [8, -1], -1: [1, 0]}, [11, 0]),
    "(2,4)":    (2, [2, 4], {-7: [4, -1], -6: [20, -4], -5: [44, -6], -4: [56, -4], -3: [44, -1], -2: [20, 0], -1: [4, 0]}, [12, 0]),
    "(2,5)":    (2, [2, 5], {-7: [5, -1], -6: [26, -4], -5: [57, -5], -4: [72, -1], -3: [59, 2], -2: [30, 1], -1: [7, 0]}, [13, 0]),
    "(3,3)":    (2, [3, 3], {-6: [4, 0], -5: [20, 0], -4: [40, 0], -3: [40, 0], -2: [20, 0], -1: [4, 0]}, [12, 0]),
    "(1,1,3)":  (3, [1, 1, 3], {-7: [3, -1], -6: [13, -3], -5: [26, -2], -4: [34, 2], -3: [31, 3], -2: [17, 1], -1: [4, 0]}, [8, 0]),
    "(1,2,3)":  (3, [1, 2, 3], {-6: [0, 2], -5: [6, 9], -4: [27, 15], -3: [45, 11], -2: [33, 3], -1: [9, 0]}, [9, 0]),
    "(1,1,4)":  (3, [1, 1, 4], {-7: [4, -1], -6: [19, -3], -5: [39, 0], -4: [52, 8], -3: [52, 9], -2: [33, 3], -1: [9, 0]}, [9, 0]),
    "(1,1,1,2)": (4, [1, 1, 1, 2], {-6: [-2, 3], -5: [-1, 12], -4: [16, 18], -3: [34, 12], -2: [26, 3], -1: [7, 0]}, [1, 0]),
}


def V_table(name, t, w):
    d, defi, terms, const = TABLES[name]
    N = N_of(t, w)
    total = sum(sum(c * t ** i for i, c in enumerate(poly)) * sc(N - 8, t + koff)
                for koff, poly in terms.items())
    total += sum(c * t ** i for i, c in enumerate(const))
    return total


def ceil_div(a, b):
    return -((-a) // b)


def delta_of(deficits, t, w):
    """delta = Phi(4) - B = ceil(V/d) (signed; below Phi(4) iff >= 1)."""
    return ceil_div(V_general(deficits, t, w), len(deficits))


# ----------------------------------------------------------------------------
# d=1 side (K8165 machinery)
# ----------------------------------------------------------------------------

def rho4(t, w):
    """d=1 side deficit when intruding, else None (K8165 NT4: no tie)."""
    s = step_s(t, w)
    G3 = Phi(1, t, w) - Phi(4, t, w)
    n4 = sum(1 for j in range(t) if j * s < G3)
    if n4 > t - 1:
        return None
    return n4 * s - G3


def i4_map_predict(t, w):
    """K8165 Theorem I4-map: d=1 intrusion below Phi(4), w >= 4."""
    if t >= 11:
        return True
    if t == 10:
        return w >= 5
    if t == 9:
        return w >= 6
    if t == 8:
        return w >= 8
    return False


# ----------------------------------------------------------------------------
# gate machinery
# ----------------------------------------------------------------------------

RESULTS = {"gates": {}, "env": {"python": sys.version.split()[0]}}


def gate(name):
    def deco(fn):
        def wrapper(*args, **kwargs):
            tick()
            t_start = time.time()
            out = fn(*args, **kwargs)
            out["elapsed_s"] = round(time.time() - t_start, 3)
            RESULTS["gates"][name] = out
            print("[PASS] %s (%.2fs) %s" % (name, out["elapsed_s"],
                                           out.get("summary", "")))
        return wrapper
    return deco


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def load_checkpoint():
    if CHECKPOINT and os.path.exists(CHECKPOINT):
        with open(CHECKPOINT) as f:
            return json.load(f)
    return {}


def save_checkpoint(data):
    if CHECKPOINT:
        tmp = CHECKPOINT + ".tmp"
        with open(tmp, "w") as f:
            json.dump(data, f)
        os.replace(tmp, CHECKPOINT)


def run_races(key, races, compute, done):
    if key not in done:
        done[key] = {}
    store = done[key]
    out = []
    for (t, w) in races:
        tk = "%d-%d" % (t, w)
        if tk not in store:
            tick()
            store[tk] = compute(t, w)
            save_checkpoint(done)
        out.append(store[tk])
    return out


# ----------------------------------------------------------------------------
# H1: engine + champion regression
# ----------------------------------------------------------------------------

@gate("H1_engine_champion_regression")
def h1():
    races = 0
    checks = 0
    for t in range(3, 9):
        for w in range(4, 8):
            best = {}
            for prof in combinations_with_replacement(range(t + 1), w):
                d = sum(1 for r in prof if r <= t - 1)
                if d == 0:
                    continue
                b = B(prof, t)
                if d not in best or b > best[d]:
                    best[d] = b
            for d in range(1, w + 1):
                require(d in best, "H1: no profiles d=%d" % d)
                require(best[d] == Phi(d, t, w),
                        "H1: champion mismatch t=%d w=%d d=%d" % (t, w, d))
            s = step_s(t, w)
            for x in range(t):
                prof = (x,) + (t,) * (w - 1)
                require(B(prof, t) == B1_closed(x, t, w), "H1: B1 t=%d w=%d" % (t, w))
                require(B1_closed(x, t, w) == Phi(1, t, w) - (t - 1 - x) * s,
                        "H1: AP t=%d w=%d" % (t, w))
                checks += 1
            dmax = min(w, 8)
            for d in range(1, dmax):
                require(Phi(d + 1, t, w) < Phi(d, t, w), "H1: spine t=%d w=%d" % (t, w))
            races += 1
    return {"summary": "races=%d b1_checks=%d" % (races, checks),
            "races": races, "b1_checks": checks}


# ----------------------------------------------------------------------------
# H2: Lemma S
# ----------------------------------------------------------------------------

H2_FAMILIES = [
    [4, 1], [5, 1], [6, 1], [7, 1], [8, 1], [9, 1], [10, 1], [12, 1],
    [2, 3], [2, 4], [2, 5], [2, 6], [3, 3], [3, 4], [3, 5], [4, 4],
    [1, 1, 3], [1, 2, 3], [1, 1, 4], [1, 1, 5], [1, 3, 3], [2, 2, 3],
    [1, 1, 1, 2], [1, 1, 1, 1], [1, 2, 4], [5, 5], [2, 3, 4], [1, 1, 2],
    [6, 6], [1, 4, 4], [2, 2, 2], [3, 3, 3], [1, 1, 1, 3], [1, 1, 2, 2],
    [7, 2], [8, 3], [9, 4], [10, 5], [6, 1, 1], [4, 4, 4, 4],
]


@gate("H2_lemma_S")
def h2():
    cnt = 0
    for t in range(3, 31):
        for w in range(4, 16):
            for defi in H2_FAMILIES:
                if max(defi) > t or len(defi) > w:
                    continue
                S_eng = raw_S(profile_of(defi, t, w), t)
                require(S_eng == S_form(defi, t, w),
                        "H2: S mismatch t=%d w=%d fam=%s" % (t, w, defi))
                cnt += 1
    return {"summary": "checks=%d families=%d" % (cnt, len(H2_FAMILIES)),
            "checks": cnt}


# ----------------------------------------------------------------------------
# H3: Lemma V (general)
# ----------------------------------------------------------------------------

@gate("H3_lemma_V_general")
def h3():
    cnt = 0
    for t in range(3, 31):
        for w in range(4, 16):
            for defi in H2_FAMILIES:
                if max(defi) > t or len(defi) > w:
                    continue
                d = len(defi)
                V_eng = d * Phi(4, t, w) - raw_S(profile_of(defi, t, w), t)
                require(V_eng == V_general(defi, t, w),
                        "H3: V mismatch t=%d w=%d fam=%s" % (t, w, defi))
                cnt += 1
    return {"summary": "checks=%d" % cnt, "checks": cnt}


# ----------------------------------------------------------------------------
# H4: ladder closed form + clean forms + normalized tables
# ----------------------------------------------------------------------------

@gate("H4_closed_forms")
def h4():
    out = {}
    # (a) ladder family, all j
    cnt = 0
    for t in range(3, 31):
        for w in range(4, 16):
            for j in range(2, min(t, 16) + 1):
                require(V_ladder(j, t, w) == V_general([j, 1], t, w),
                        "H4a: ladder j=%d t=%d w=%d" % (j, t, w))
                cnt += 1
    out["ladder_checks"] = cnt
    # (b) clean forms vs Lemma V
    clean = [("V_33", V_33, [3, 3]), ("V_23", V_23, [2, 3]),
             ("V_24", V_24, [2, 4]), ("V_113", V_113, [1, 1, 3]),
             ("V_L4", V_L4, [4, 1])]
    for label, fn, defi in clean:
        c = 0
        for t in range(3, 61):
            for w in range(4, 31):
                if max(defi) > t:
                    continue
                require(fn(t, w) == V_general(defi, t, w),
                        "H4b: %s t=%d w=%d" % (label, t, w))
                c += 1
        out[label + "_checks"] = c
    # (c) normalized tables vs Lemma V, big grid
    for name in TABLES:
        d, defi, terms, const = TABLES[name]
        c = 0
        for t in range(3, 61):
            for w in range(4, 31):
                if max(defi) > t:
                    continue
                require(V_table(name, t, w) == V_general(defi, t, w),
                        "H4c: table %s t=%d w=%d" % (name, t, w))
                c += 1
        out[name + "_table_checks"] = c
    # (d) champ4: V = 0
    for t in range(3, 61):
        for w in range(4, 31):
            require(V_general([1, 1, 1, 1], t, w) == 0, "H4d: champ4 t=%d w=%d" % (t, w))
    out["summary"] = "ladder=%d clean+tables+champ4 OK" % cnt
    return out


# ----------------------------------------------------------------------------
# H5: delta = ceil(V/d), champ4 exactness, (3,3) parity
# ----------------------------------------------------------------------------

@gate("H5_delta_ceiling")
def h5():
    cnt = 0
    for t in range(3, 31):
        for w in range(4, 16):
            P4 = Phi(4, t, w)
            for defi in H2_FAMILIES:
                if max(defi) > t or len(defi) > w:
                    continue
                d = len(defi)
                B_eng = raw_S(profile_of(defi, t, w), t) // d
                dl = ceil_div(V_general(defi, t, w), d)
                require(B_eng == P4 - dl,
                        "H5: delta t=%d w=%d fam=%s" % (t, w, defi))
                # below Phi(4) iff V >= 1  (dl >= 1)
                require((B_eng < P4) == (dl >= 1),
                        "H5: below-iff t=%d w=%d fam=%s" % (t, w, defi))
                cnt += 1
            # ladder sample
            for j in range(2, min(t, 10) + 1):
                B_eng = raw_S(profile_of([j, 1], t, w), t) // 2
                dl = ceil_div(V_ladder(j, t, w), 2)
                require(B_eng == P4 - dl, "H5: ladder j=%d t=%d w=%d" % (j, t, w))
                cnt += 1
    # champ4 exactness: S == 4*Phi(4)
    for t in range(3, 61):
        for w in range(4, 31):
            S = raw_S(profile_of([1, 1, 1, 1], t, w), t)
            require(S == 4 * Phi(4, t, w), "H5: champ4 exact t=%d w=%d" % (t, w))
    # (3,3) parity + exact delta
    for t in range(3, 61):
        for w in range(4, 31):
            v = V_33(t, w)
            require(v % 2 == 0, "H5: V_33 parity t=%d w=%d" % (t, w))
            require(v >= 1, "H5: V_33 >= 1 t=%d w=%d" % (t, w))
            dl = v // 2
            require(raw_S(profile_of([3, 3], t, w), t) // 2 == Phi(4, t, w) - dl,
                    "H5: delta_33 t=%d w=%d" % (t, w))
            require(dl == 2 * comb(N_of(t, w) - 3, t - 1) + 6,
                    "H5: delta_33 closed t=%d w=%d" % (t, w))
    return {"summary": "checks=%d (+champ4, V_33 parity)" % cnt, "checks": cnt}


# ----------------------------------------------------------------------------
# H6: enumeration cross-checks
# ----------------------------------------------------------------------------

NONLADDER_CANDS = [[2, 3], [2, 4], [3, 3], [1, 1, 3]]


def cand_d2side(t, w):
    """closed-form d>=2 side: (label, delta) = min over full ladder j=2..t,
    nonladder candidates, and spine Phi(5). None if nothing below Phi(4)."""
    P4 = Phi(4, t, w)
    best = None
    sp = G_of(4, t, w)
    if sp >= 1:
        best = ("spine", sp)
    for j in range(2, t + 1):
        dl = ceil_div(V_ladder(j, t, w), 2)
        if dl >= 1 and (best is None or dl < best[1]):
            best = ("L(%d)" % j, dl)
    for defi in NONLADDER_CANDS:
        if max(defi) > t or len(defi) > w:
            continue
        dl = delta_of(defi, t, w)
        if dl >= 1 and (best is None or dl < best[1]):
            best = (str(tuple(defi)), dl)
    return best


def full_enum_race(t, w):
    """full enumeration: d>=2 side and d>=5 side below Phi(4)."""
    P4 = Phi(4, t, w)
    d2 = None
    d2fam = None
    d5 = None
    for prof in combinations_with_replacement(range(t + 1), w):
        d = sum(1 for r in prof if r <= t - 1)
        if d == 0 or d == 1:
            continue
        b = B(prof, t)
        if b >= P4:
            continue
        if d >= 5:
            if d5 is None or b > d5:
                d5 = b
        else:
            if d2 is None or b > d2:
                d2 = b
                d2fam = tuple(sorted(t - r for r in prof if r <= t - 1))
    return {"t": t, "w": w, "d2": d2, "d2fam": [str(x) for x in d2fam] if d2fam else None,
            "d5": d5, "spine": Phi(5, t, w) if w >= 5 else None}


@gate("H6a_full_enum_crosscheck")
def h6a(done):
    races = [(t, w) for t in range(3, 13) for w in range(4, 9)]
    res = run_races("H6a", races, full_enum_race, done)
    cnt = 0
    spine_ok = 0
    for r in res:
        t, w = r["t"], r["w"]
        cm = cand_d2side(t, w)
        P4 = Phi(4, t, w)
        if r["d2"] is None:
            require(cm is None, "H6a: enum none but cand %s t=%d w=%d" % (cm, t, w))
        else:
            require(cm is not None, "H6a: cand none but enum t=%d w=%d" % (t, w))
            require(P4 - r["d2"] == cm[1],
                    "H6a: mismatch t=%d w=%d enum_fam=%s cand=%s"
                    % (t, w, r["d2fam"], cm))
        if w >= 5:
            # d>=5 side == Phi(5) (spine dominance on this grid)
            require(r["d5"] == r["spine"],
                    "H6a: d5 spine t=%d w=%d d5=%s spine=%s" % (t, w, r["d5"], r["spine"]))
            spine_ok += 1
        cnt += 1
    return {"summary": "races=%d spine_checks=%d" % (cnt, spine_ok),
            "races": cnt, "spine_checks": spine_ok}


def sweep_race(t, w):
    """d=2,3,4 full sweep + spine: d>=2 side below Phi(4)."""
    P4 = Phi(4, t, w)
    best = None
    bestfam = None
    for dd in (2, 3, 4):
        if dd > w:
            continue
        for low in combinations_with_replacement(range(1, t + 1), dd):
            prof = profile_of(list(low), t, w)
            b = raw_S(prof, t) // dd
            if b >= P4:
                continue
            if best is None or b > best:
                best = b
                bestfam = tuple(sorted(low))
    sp = G_of(4, t, w)
    if sp >= 1 and (best is None or P4 - sp > best):
        best = P4 - sp
        bestfam = "spine"
    return {"t": t, "w": w, "best": best,
            "fam": [str(x) for x in bestfam] if bestfam and bestfam != "spine" else bestfam}


@gate("H6b_sweep_crosscheck")
def h6b(done):
    races = [(t, w) for t in range(10, 29) for w in range(4, 11)]
    res = run_races("H6b", races, sweep_race, done)
    cnt = 0
    for r in res:
        t, w = r["t"], r["w"]
        cm = cand_d2side(t, w)
        P4 = Phi(4, t, w)
        if r["best"] is None:
            require(cm is None, "H6b: enum none but cand t=%d w=%d" % (t, w))
        else:
            require(cm is not None, "H6b: cand none but enum t=%d w=%d" % (t, w))
            require(P4 - r["best"] == cm[1],
                    "H6b: mismatch t=%d w=%d enum_fam=%s cand=%s"
                    % (t, w, r["fam"], cm))
        cnt += 1
    return {"summary": "races=%d" % cnt, "races": cnt}



def sweep23_race(t, w):
    """d=2 and d=3 full sweep + spine: best d>=2 side below Phi(4)
    restricted to classes d=2,3 (for large-t cross-check)."""
    P4 = Phi(4, t, w)
    best = None
    bestfam = None
    for dd in (2, 3):
        if dd > w or (dd == 3 and w > 6):
            continue
        for low in combinations_with_replacement(range(1, t + 1), dd):
            prof = profile_of(list(low), t, w)
            b = raw_S(prof, t) // dd
            if b >= P4:
                continue
            if best is None or b > best:
                best = b
                bestfam = tuple(sorted(low))
    sp = G_of(4, t, w)
    if sp >= 1 and (best is None or P4 - sp > best):
        best = P4 - sp
        bestfam = "spine"
    return {"t": t, "w": w, "best": best,
            "fam": [str(x) for x in bestfam] if bestfam and bestfam != "spine" else bestfam}


@gate("H6c_large_t_d23_crosscheck")
def h6c(done):
    """d=2,3 full sweep + spine for t=29..60:
       w=4..10 for d=2 (cheap), w=4..6 for d=3 (moderate).
       Checks the closed-form d>=2 side restricted to the same classes."""
    races = [(t, w) for t in range(29, 61) for w in range(4, 11)]
    res = run_races("H6c", races, sweep23_race, done)
    cnt = 0
    for r in res:
        t, w = r["t"], r["w"]
        P4 = Phi(4, t, w)
        # closed-form candidates restricted to d=2,3 + spine
        best = None
        sp = G_of(4, t, w)
        if sp >= 1:
            best = ("spine", sp)
        for j in range(2, t + 1):
            dl = ceil_div(V_ladder(j, t, w), 2)
            if dl >= 1 and (best is None or dl < best[1]):
                best = ("L(%d)" % j, dl)
        for defi in [[2, 3], [2, 4], [3, 3], [1, 1, 3]]:
            if len(defi) > w or (len(defi) == 3 and w > 6):
                continue   # match the enum class coverage (d=3 skipped when w>6)
            dl = delta_of(defi, t, w)
            if dl >= 1 and (best is None or dl < best[1]):
                best = (str(tuple(defi)), dl)
        if r["best"] is None:
            require(best is None, "H6c: enum none but cand t=%d w=%d" % (t, w))
        else:
            require(best is not None, "H6c: cand none but enum t=%d w=%d" % (t, w))
            require(P4 - r["best"] == best[1],
                    "H6c: mismatch t=%d w=%d enum_fam=%s cand=%s"
                    % (t, w, r["fam"], best))
        cnt += 1
    return {"summary": "races=%d (d=2 w4..10, d=3 w4..6 via w-grid)" % cnt,
            "races": cnt}

# ----------------------------------------------------------------------------
# H7: winner map (observation)
# ----------------------------------------------------------------------------

def winner_race(t, w):
    P4 = Phi(4, t, w)
    r4 = rho4(t, w)
    cm = cand_d2side(t, w)
    tier = None
    tier_delta = None
    if r4 is not None and cm is not None:
        if r4 < cm[1]:
            tier, tier_delta = "d1", r4
        elif cm[1] < r4:
            tier, tier_delta = cm[0], cm[1]
        else:
            tier, tier_delta = "TIE:" + cm[0], r4
    elif r4 is not None:
        tier, tier_delta = "d1", r4
    elif cm is not None:
        tier, tier_delta = cm[0], cm[1]
    return {"t": t, "w": w, "intr": r4 is not None,
            "rho4": str(r4) if r4 is not None else None,
            "d2": cm[0] if cm else None,
            "d2d": str(cm[1]) if cm else None,
            "tier": tier, "tierd": str(tier_delta) if tier_delta is not None else None}


@gate("H7_winner_map")
def h7(done):
    # (a) K8165 I4-map regression on the big grid
    reg = 0
    for t in range(3, 61):
        for w in range(4, 31):
            actual = B1_closed(0, t, w) < Phi(4, t, w)
            require(i4_map_predict(t, w) == actual,
                    "H7a: I4-map regression t=%d w=%d" % (t, w))
            reg += 1
    # (b) winner map
    races = [(t, w) for t in range(3, 61) for w in range(4, 31)]
    res = run_races("H7", races, winner_race, done)
    d2_hist = {}
    tier_hist = {}
    d1_wins = 0
    d2_wins = 0
    ties = 0
    no_tier = []
    for r in res:
        d2_hist[r["d2"]] = d2_hist.get(r["d2"], 0) + 1
        tier_hist[r["tier"]] = tier_hist.get(r["tier"], 0) + 1
        if r["tier"] == "d1":
            d1_wins += 1
        elif r["tier"] is None:
            no_tier.append([r["t"], r["w"]])
        elif r["tier"].startswith("TIE"):
            ties += 1
        else:
            d2_wins += 1
    return {"summary": "races=%d d1=%d d2=%d ties=%d" % (len(res), d1_wins, d2_wins, ties),
            "i4map_regression_checks": reg,
            "races": len(res), "d1_wins": d1_wins, "d2_wins": d2_wins, "ties": ties,
            "no_tier": no_tier,
            "d2_winner_histogram": d2_hist,
            "tier_winner_histogram": tier_hist,
            "details": res}


# ----------------------------------------------------------------------------
# main
# ----------------------------------------------------------------------------

def main():
    global MAX_SECONDS, CHECKPOINT
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-seconds", type=float, default=None)
    ap.add_argument("--checkpoint", default=None)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    MAX_SECONDS = args.max_seconds
    CHECKPOINT = args.checkpoint

    done = load_checkpoint()
    try:
        h1()
        h2()
        h3()
        h4()
        h5()
        h6a(done)
        h6b(done)
        h6c(done)
        h7(done)
    except TimeBudgetExceeded:
        save_checkpoint(done)
        RESULTS["status"] = "TIMEOUT"
        RESULTS["elapsed_s"] = round(time.time() - T0, 1)
        with open(args.output, "w") as f:
            json.dump(RESULTS, f, indent=1)
        print("TIMEOUT after %.1fs; checkpoint saved, rerun to resume" % RESULTS["elapsed_s"])
        return 2
    except AssertionError as e:
        save_checkpoint(done)
        RESULTS["status"] = "FAIL"
        RESULTS["error"] = str(e)
        RESULTS["elapsed_s"] = round(time.time() - T0, 1)
        with open(args.output, "w") as f:
            json.dump(RESULTS, f, indent=1)
        print("FAIL: %s" % e)
        return 1

    RESULTS["status"] = "ALL GATES PASS"
    RESULTS["elapsed_s"] = round(time.time() - T0, 1)
    with open(args.output, "w") as f:
        json.dump(RESULTS, f, indent=1)
    print("ALL GATES PASS (%.1fs)" % RESULTS["elapsed_s"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
