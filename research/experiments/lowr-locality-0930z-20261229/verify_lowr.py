#!/usr/bin/env python3
"""verify_lowr.py - LOW-R LOCALITY of the raw engine H(R,X,z).

Theorem L (proved by induction on R in NOTES.md):
  For every R >= 0, X, z:
      H(R, X, z) = H(R, trunc_R(X), z),
  trunc_R(X) = the composition with every pile x replaced by min(x, R)
  (pile count preserved).

Layers:
  L1: exhaustive machine check, R=1..8, ALL compositions s<=12, z=0..8.
  L2: random large compositions (s<=40, k<=12, parts<=30), R=1..8,
      z=0..6.
  L3: classification tables of the low-R domain:
      R=1: H(1,X,z) for nonempty X = [1@z=0, 2@z>=1] (X-independent).
      R=2: H(2,X,z) = 1 if X=(1,) else [0@z=0, 1@z=1, 0@z>=2]
           (X-independent beyond [X==(1,)]).
      R=3/R=4: dependence on the count vector (c1,c2,c3[,c4]) of
           truncated piles - stabilization in each count at R
           (CS hypothesis, probe_stab.py tests it against random comps).
  L4: TAMPER: trunc at R-1 or R+1 must FAIL the identity somewhere
      (the level R is the sharp one), for at least one R in 2..8.
"""
import sys
import random
from functools import lru_cache
sys.setrecursionlimit(1000000)
from engine import H


def trunc(X, L):
    return tuple(sorted((min(x, L) for x in X), reverse=True))


def partitions(s):
    out = []

    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out


def layer_l1():
    bad = 0
    cells = 0
    for s in range(1, 13):
        for X in partitions(s):
            for R in range(1, 9):
                T = trunc(X, R)
                if T == X:
                    continue
                for z in range(0, 9):
                    cells += 1
                    if H(R, X, z) != H(R, T, z):
                        bad += 1
                        if bad <= 8:
                            print(f"  L1 FAIL R={R} X={X} z={z}: "
                                  f"{H(R, X, z)} vs {H(R, T, z)}")
        H.cache_clear()
    print(f"L1 (R<=8, all comps s<=12, z<=8): {cells} checks, FAIL={bad}")
    return bad == 0


def layer_l2():
    random.seed(20261229)
    bad = 0
    cells = 0
    for trial in range(400):
        k = random.randint(1, 12)
        s = random.randint(k, 40)
        # random composition of s into k parts >= 1
        cuts = sorted(random.sample(range(1, s), k - 1)) if k > 1 else []
        parts = []
        prev = 0
        for cpt in cuts + [s]:
            parts.append(cpt - prev)
            prev = cpt
        X = tuple(sorted(parts, reverse=True))
        for R in range(1, 9):
            T = trunc(X, R)
            if T == X:
                continue
            for z in range(0, 7):
                cells += 1
                if H(R, X, z) != H(R, T, z):
                    bad += 1
                    if bad <= 8:
                        print(f"  L2 FAIL R={R} X={X} z={z}")
        H.cache_clear()
    print(f"L2 (400 random comps s<=40, R<=8, z<=6): {cells} checks, "
          f"FAIL={bad}")
    return bad == 0


def layer_l3():
    ok = True
    # R=1: X-independence for nonempty X
    bad = 0
    for s in range(1, 13):
        for X in partitions(s):
            for z in range(0, 7):
                want = 1 if z == 0 else 2
                if H(1, X, z) != want:
                    bad += 1
    print(f"L3 R=1: H(1,X,z) == [1@z=0, 2@z>=1] for all comps s<=12, "
          f"z<=6: FAIL={bad}")
    ok &= bad == 0
    H.cache_clear()
    # R=2: only [X==(1,)] matters
    bad = 0
    for s in range(1, 13):
        for X in partitions(s):
            for z in range(0, 7):
                if X == (1,):
                    want = 1
                else:
                    want = 0 if z != 1 else 1
                if H(2, X, z) != want:
                    bad += 1
                    if bad <= 6:
                        print(f"  R2 FAIL X={X} z={z}: {H(2, X, z)} "
                              f"want {want}")
    print(f"L3 R=2: H(2,X,z) == (1 if X==(1,) else [0,1,0][min(z,2)]) "
          f"for all comps s<=12, z<=6: FAIL={bad}")
    ok &= bad == 0
    H.cache_clear()
    # R=3 / R=4: dependence on count vectors, stabilization
    for R in (3, 4):
        table = {}
        stable = {}
        for c1 in range(0, 7):
            for c2 in range(0, 7):
                for c3 in range(0, 7):
                    cs = [c1, c2, c3]
                    if R == 4:
                        cs.append(0)
                    if sum(cs) == 0:
                        continue
                    X = tuple(sorted([1] * cs[0] + [2] * cs[1]
                                     + [3] * cs[2] + ([4] * cs[3]
                                                      if R == 4 else []),
                                    reverse=True))
                    for z in range(0, 7):
                        table[(tuple(cs), z)] = H(R, X, z)
                H.cache_clear()
        # stabilization in c1, c2, c3 (at value 6 = the max tested)
        def val_at(cs, z):
            cs2 = tuple(min(c, 6) for c in cs)
            return table.get((cs2, z))
        # report distinct value patterns by (c1,c2,c3) truncated at R
        pats = {}
        for (cs, z), v in table.items():
            key = (tuple(min(c, R) for c in cs), z)
            pats.setdefault(key, set()).add(v)
        conflicts = {k: v for k, v in pats.items() if len(v) > 1}
        print(f"L3 R={R}: count-vector table {len(table)} entries; "
              f"conflicts when counts truncated at R: {len(conflicts)}")
        for k in list(conflicts)[:6]:
            print("   conflict at", k, conflicts[k])
        ok &= not conflicts
    return ok


def layer_l4():
    # TAMPER: trunc at R-1 must fail somewhere (sharpness of level R)
    random.seed(7)
    found = {R: 0 for R in range(2, 9)}
    for trial in range(300):
        k = random.randint(1, 10)
        s = random.randint(k, 30)
        cuts = sorted(random.sample(range(1, s), k - 1)) if k > 1 else []
        parts = []
        prev = 0
        for cpt in cuts + [s]:
            parts.append(cpt - prev)
            prev = cpt
        X = tuple(sorted(parts, reverse=True))
        for R in range(2, 9):
            Tm = trunc(X, R - 1)
            if Tm == X:
                continue
            for z in range(0, 5):
                if H(R, X, z) != H(R, Tm, z):
                    found[R] += 1
                    break
        H.cache_clear()
    print("L4 TAMPER (trunc at R-1 must break the identity):",
          {R: ("DETECTED" if found[R] > 0 else "not detected")
           for R in range(2, 9)})
    return all(v > 0 for v in found.values())


if __name__ == "__main__":
    r1 = layer_l1()
    r2 = layer_l2()
    r3 = layer_l3()
    r4 = layer_l4()
    print("RESULT:", "ALL PASS" if (r1 and r2 and r3 and r4)
          else "FAILURES PRESENT")
