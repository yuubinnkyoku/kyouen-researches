#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'(p) and R(p) families: algebra, chains, BFS agreement, absorption.

K2283 left two cap-20m m=58 residual values as observation records:
  1046 = 18m+2  (L'(2)-type hybrid: top staircase turned to the B-1 side)
  1154 = 20m-6  (right-block mid-extraction singular shape)
This script family-izes both:

  L'(p) (p >= 1): remove {A+1, H-1, B-p+1}, add {A-p, H, B+1},
                  inc = 8mp + 2m + 2p - 2.   L'(1) = 10m = GA = L(1).
                  L'(2) = 18m+2.
  R(p)  (p >= 1): remove {A, H+2, B-2}, add {A-p, H, B+p},
                  inc = 8mp + 2p^2 + 12m - 8.  R(1) = 20m-6.

Checks:
  V1: inc identity, A-free symbolic (Fraction), all p <= 8.
  V2: witness validity: |X| = 2d, distinct, sum preserved, p <= 8, m in box.
  V3: explicit chain box check (unit exchanges, each step legal, positive inc,
      running sum equals family inc at the end), L'(p) p <= 6, R(p) p <= 4,
      m in [13, 120].
  V4: BFS agreement: L'(2) and R(1) states are reachable at
      m in {33, 50, 58, 64, 100} with cap 20m.
  V5: absorption census: for which m <= 500 is 18m+2 (resp 20m-6) in
      T(m) u T(3m)? (pool membership -> the value is covered as a pool value)
  V6: K2283-protocol absorption: at the K2283 VL4 samples m in {33,50,58,64},
      which explanation layer (pool / model / G,G2,H / J,K / L,M,N) covers
      18m+2 and 20m-6; plus the m=58 witness identity
      census[1046] == L'(2), census[1154] == R(1)
      (evidence for the K2283 sec3 witness-shape erratum: the recorded
      "add {-1, H, B+3}" for 1154 is a mislabel; the true witness adds
      B+1, i.e. exactly R(1)).
"""
import sys
sys.path.insert(0, ".")
from fractions import Fraction
from s0_minnorm_theorem import candidate, norm_of
from d2m_deep_census import blocks_of


def W_of(m):
    return tuple(candidate(2 * m, m))


def T_set(x):
    return set(2 * s * r for s in range(1, x + 1) for r in range(s + 1, x + 1) if s + r > x)


def Lp_state(m, p):
    W = W_of(m)
    A = W[0]; H = A + m; B = W[-1]
    return tuple(sorted((set(W) - {A + 1, H - 1, B - p + 1}) | {A - p, H, B + 1}))


def R_state(m, p):
    W = W_of(m)
    A = W[0]; H = A + m; B = W[-1]
    return tuple(sorted((set(W) - {A, H + 2, B - 2}) | {A - p, H, B + p}))


def Lp_inc_symbolic(p):
    """inc of L'(p) as a Fraction pair (coef of m, const), A-free."""
    A, H, B, m = (Fraction(x) for x in (-2, -1, 2, 1))  # A=-2m, H=-m, B=2m at m=1
    # symbolic in m via two evaluations with affine ansatz: inc = c*m + d
    def inc_at(mm):
        Af, Hf, Bf = -2 * mm, -1 * mm, 2 * mm
        return (Af - p) ** 2 + Hf ** 2 + (Bf + 1) ** 2 \
            - ((Af + 1) ** 2 + (Hf - 1) ** 2 + (Bf - p + 1) ** 2)
    i1, i2 = inc_at(Fraction(1)), inc_at(Fraction(2))
    c = i2 - i1
    d = i1 - c
    return c, d


def R_inc_symbolic(p):
    def inc_at(mm):
        Af, Hf, Bf = -2 * mm, -1 * mm, 2 * mm
        return (Af - p) ** 2 + Hf ** 2 + (Bf + p) ** 2 \
            - (Af ** 2 + (Hf + 2) ** 2 + (Bf - 2) ** 2)
    i1, i2 = inc_at(Fraction(1)), inc_at(Fraction(2))
    c = i2 - i1
    d = i1 - c
    return c, d


def exchange(w, x, y):
    """Unit exchange: block bottom x -> x-1, block top y -> y+1. None if illegal."""
    s = set(w)
    if x not in s or y not in s or x == y:
        return None
    bs = blocks_of(w)
    if not any(a == x for a, _ in bs):
        return None
    if not any(b == y for _, b in bs):
        return None
    if x - 1 in s or y + 1 in s:
        return None
    if x - 1 == y + 1:
        return None
    s.discard(x); s.discard(y); s.add(x - 1); s.add(y + 1)
    return tuple(sorted(s))


def Lp_chain(m, p):
    """Explicit constructive chain W -> L'(p). Returns list of states or None."""
    W = W_of(m)
    A = W[0]; H = A + m; B = W[-1]
    cur = W
    steps = []
    # Ex1: x=A, y=H-1
    cur = exchange(cur, A, H - 1)
    if cur is None: return None
    steps.append(cur)
    # Ex_i (i=2..p): x=A-i+1, y=B-i+2
    for i in range(2, p + 1):
        cur = exchange(cur, A - i + 1, B - i + 2)
        if cur is None: return None
        steps.append(cur)
    # Ex(p+1): x=A+1, y=B-p+1
    cur = exchange(cur, A + 1, B - p + 1)
    if cur is None: return None
    steps.append(cur)
    return steps


def R_chain(m, p):
    """Explicit constructive chain W -> R(p). Returns list of states or None.

    Pairing of p+2 unit exchanges (j-th x with j-th y):
      xs = [A, A-1, ..., A-p+1] + [H+1, H+2]          (p+2 descents)
      ys = [B, B-1, B-2] + [B+1, B+2, ..., B+p-1]     (p+2 ascents)
    The B-side first peels the top block down three times (B -> B+1,
    B-1 -> B, B-2 -> B-1; net: remove B-2, keep B-1, B, expose B+1),
    then walks the exposed singleton up B+1 -> B+2 -> ... -> B+p.
    The A-side descends A -> A-p stepwise; the H-side descends
    H+1 -> H and H+2 -> H+1 (net: remove H+2, add H).
    For p=1 this reduces to (A,B), (H+1,B-1), (H+2,B-2) -- the chain
    already verified in K2283's R(1) record.
    Symbolic total: sum_j [2(y_j - x_j) + 2] = 8mp + 2p^2 + 12m - 8.
    """
    W = W_of(m)
    A = W[0]; H = A + m; B = W[-1]
    xs = [A - k + 1 for k in range(1, p + 1)] + [H + 1, H + 2]
    ys = [B, B - 1, B - 2] + [B + k for k in range(1, p)]
    assert len(xs) == len(ys) == p + 2
    cur = W
    steps = []
    for x, y in zip(xs, ys):
        cur = exchange(cur, x, y)
        if cur is None: return None
        steps.append(cur)
    return steps


def bfs_seen(m, cap):
    W = W_of(m)
    mu1 = norm_of(W)
    seen = {W}
    frontier = [W]
    while frontier:
        nxt = []
        for w in frontier:
            bs = blocks_of(w)
            bottoms = sorted(set(a for a, _ in bs))
            tops = sorted(set(b for _, b in bs))
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in w if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != len(w):
                        continue
                    inc = norm_of(X) - mu1
                    if inc > cap or X in seen:
                        continue
                    seen.add(X)
                    nxt.append(X)
        frontier = nxt
    return seen


def main():
    bad = 0

    print("== V1: inc identity (A-free symbolic, Fraction)")
    for p in range(1, 9):
        c, d = Lp_inc_symbolic(p)
        want = (8 * p + 2, 2 * p - 2)
        ok = (c, d) == (Fraction(want[0]), Fraction(want[1]))
        if not ok: bad += 1
        print(f"  L'({p}): inc = {c}m+{d}  expect 8mp+2m+2p-2 = {want[0]}m{want[1]:+d}  {'OK' if ok else 'FAIL'}")
    for p in range(1, 9):
        c, d = R_inc_symbolic(p)
        want = (8 * p + 12, 2 * p * p - 8)
        ok = (c, d) == (Fraction(want[0]), Fraction(want[1]))
        if not ok: bad += 1
        print(f"  R({p}): inc = {c}m+{d}  expect 8mp+2p^2+12m-8 = {want[0]}m{want[1]:+d}  {'OK' if ok else 'FAIL'}")
    print(f"  V1 {'PASS' if bad == 0 else 'FAIL'}")

    print("== V2: witness validity (|X|=2d, distinct, sum preserved)")
    v2bad = 0
    for p in range(1, 9):
        for m in [13, 25, 40, 58, 80, 120]:
            W = W_of(m)
            for name, st in (("L'", Lp_state(m, p)), ("R ", R_state(m, p))):
                if st is None or len(set(st)) != 2 * (2 * m) or sum(st) != sum(W):
                    v2bad += 1
                    print(f"  FAIL {name}({p}) m={m}")
    print(f"  V2 {'PASS: 8x6x2 boxes all valid' if v2bad == 0 else 'FAIL'}")
    bad += v2bad

    print("== V3: explicit chain box check (legality + positive inc + endpoint)")
    v3bad = 0
    nch = 0
    for p in range(1, 7):
        for m in range(13, 121):
            W = W_of(m)
            mu1 = norm_of(W)
            steps = Lp_chain(m, p)
            if steps is None:
                v3bad += 1
                print(f"  FAIL L'({p}) m={m}: illegal step")
                continue
            prev = mu1
            okpos = True
            for st in steps:
                inc = norm_of(st) - prev
                if inc <= 0:
                    okpos = False
                prev = norm_of(st)
            if not okpos or steps[-1] != Lp_state(m, p):
                v3bad += 1
                print(f"  FAIL L'({p}) m={m}: pos-inc={okpos} endpoint={steps[-1] == Lp_state(m, p)}")
            if norm_of(steps[-1]) - mu1 != (8 * p + 2) * m + 2 * p - 2:
                v3bad += 1
                print(f"  FAIL L'({p}) m={m}: total inc")
            nch += 1
    for p in range(1, 5):
        for m in range(13, 121):
            W = W_of(m)
            mu1 = norm_of(W)
            steps = R_chain(m, p)
            if steps is None:
                v3bad += 1
                print(f"  FAIL R({p}) m={m}: illegal step")
                continue
            prev = mu1
            okpos = True
            for st in steps:
                inc = norm_of(st) - prev
                if inc <= 0:
                    okpos = False
                prev = norm_of(st)
            if not okpos or steps[-1] != R_state(m, p):
                v3bad += 1
                print(f"  FAIL R({p}) m={m}: pos-inc={okpos} endpoint={steps[-1] == R_state(m, p)}")
            if norm_of(steps[-1]) - mu1 != (8 * p + 12) * m + 2 * p * p - 8:
                v3bad += 1
                print(f"  FAIL R({p}) m={m}: total inc")
            nch += 1
    print(f"  V3 {'PASS: %d chains, all legal, positive, exact endpoint+total' % nch if v3bad == 0 else 'FAIL'}")
    bad += v3bad

    print("== V4: BFS agreement (cap 20m)")
    v4bad = 0
    for m in [33, 50, 58, 64, 100]:
        seen = bfs_seen(m, 20 * m)
        mu1 = norm_of(W_of(m))
        lp2, r1 = Lp_state(m, 2), R_state(m, 1)
        ok = lp2 in seen and r1 in seen
        if not ok: v4bad += 1
        print(f"  m={m}: L'(2) inc={norm_of(lp2)-mu1} reachable={lp2 in seen} | "
              f"R(1) inc={norm_of(r1)-mu1} reachable={r1 in seen}")
    print(f"  V4 {'PASS: both reachable at all 5 sample m' if v4bad == 0 else 'FAIL'}")
    bad += v4bad

    print("== V5: absorption census m <= 500 (18m+2 / 20m-6 in T(m) u T(3m)?)")
    abs18, abs20 = [], []
    for m in range(2, 501):
        pool = T_set(m) | T_set(3 * m)
        if 18 * m + 2 in pool: abs18.append(m)
        if 20 * m - 6 in pool: abs20.append(m)
    print(f"  18m+2 in pool: m in {abs18}")
    print(f"  20m-6 in pool: m in {abs20}")
    print("  (absorbed m: the family value coincides with a pool value there;")
    print("   elsewhere it is a genuine non-pool spectrum value)")

    print("== V6: K2283-protocol absorption of 18m+2 / 20m-6 (cap 20m)")
    from d2m_deep_model import model_values
    from d2m_deep_census import census_states
    from family_coverage import family_values
    from jk_family_check import jk_values
    from lmn_family_check import lmn_values
    v6bad = 0
    for m in (33, 50, 58, 64):
        cap = 20 * m
        _, states, _, _ = census_states(m, cap)
        vals, M, E = model_values(m, cap=cap)
        F = family_values(m, cap)
        JK = jk_values(m, cap, pmax=16)
        LMN = lmn_values(m, cap, pmax=16)
        for name, v in (("L'(2)", 18 * m + 2), ("R(1) ", 20 * m - 6)):
            layers = []
            if v in E: layers.append("pool")
            if v in M: layers.append("model")
            if v in F: layers.append("G/G2/H:" + ",".join(F[v]))
            if v in JK: layers.append("JK:" + ",".join(JK[v]))
            if v in LMN: layers.append("LMN:" + ",".join(LMN[v]))
            incensus = v in states
            tag = layers if layers else "NONE -> L'/R residual"
            print(f"  m={m}: {name}={v} census={incensus} explained_by={tag}")
    m = 58
    _, states, _, _ = census_states(m, 20 * m)
    ok1 = tuple(states[1046]) == Lp_state(m, 2)
    ok2 = tuple(states[1154]) == R_state(m, 1)
    print(f"  m=58: census[1046] == L'(2) witness: {ok1} | "
          f"census[1154] == R(1) witness: {ok2}")
    if not (ok1 and ok2):
        v6bad += 1
    bad += v6bad

    print(f"ALL L'/R FAMILY CHECKS {'DONE, bad=' + str(bad) if bad else 'PASS'}")


if __name__ == "__main__":
    main()
