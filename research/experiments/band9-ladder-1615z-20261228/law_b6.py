#!/usr/bin/env python3
"""law_b6.py - Theorem B6 (band-6, z = R-6) closed form via closure conditions.

Structure (proved in PROOF-B6.md):
  Children of band-6 cell (R, X, z=R-6):
    A child (x>=2 -> x-1): band 5 @ R-1  (Theorem B5)
    B child (remove a 1):  band 4 @ R-1  (Theorem B4)
    C child (z>=1):        1 ^ band6 @ R-1 (induction on R)

  Edges:
    R=1 -> 1, R=2 -> 0, R=3 -> 1, R=4 -> 0   (X-independent)
    R=5 -> mex(Avals ∪ Bval) where Avals = {1 if A-child all-ones else 0},
           Bval = 1 if B4class(X\\1) in W1 else 0.

  R >= 6: value = T(X) in {0, 1, 2(R mod 2)} where, with
    V1 = B5 value-1 classes {C1 all-ones, C2 r1=0-all>=3, C10 (2,1^r), C11 rest}
    V0 = B5 const-0 classes {C3 2^c2, C5 r1=1-no-2s, C6 (2,2,1)}
    W1 = B4 value-1 classes {mixed r1=1, (2,1^r) r>=2}
    E  = B4 1-free-no-2s class (const 0),
  the unique consistent type is:
    T=0  <=> all A in V1 and (r1=0 or B in W1)
    T=1  <=> all A not in V1 and (r1=0 or B not in W1)
             and (some A in V0 or (r1>=1 and B in E))
    T=2p <=> (some A not in V1 or (r1>=1 and B not in W1))
             and all A not in V0 and (r1=0 or B not in E)
  (exactly one holds - proven by case analysis on r1 in PROOF-B6.md)
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions


# ---------- B5 class of a composition (Theorem B5 classes) ----------
def b5class(Y):
    r1 = sum(1 for y in Y if y == 1)
    if r1 == 0:
        if all(y >= 3 for y in Y): return "C2"      # value 1
        if all(y == 2 for y in Y): return "C3"      # value 0
        return "C4"                                  # 2p
    if r1 == 1:
        if not any(y == 2 for y in Y): return "C5"   # 0
        if Y == (2, 2, 1): return "C6"               # 0
        return "C7"                                  # 2p
    rest = Y[:-r1] if Y[-r1:] == (1,) * r1 else None
    if rest == (2, 2): return "C8"                   # 2p
    if rest == (3,): return "C9"                     # 2p
    if rest == (2,): return "C10"                    # 1
    return "C11"                                     # 1

V0 = {"C3", "C5", "C6"}
V1 = {"C2", "C10", "C11"}   # + all-ones handled below


def b5class_allones(Y):
    return all(y == 1 for y in Y)


# ---------- B4 class of X\\1 ----------
def b4class(Y):
    if not Y:
        return None
    r1 = sum(1 for y in Y if y == 1)
    if r1 == 0:
        return "E" if 2 not in Y else "F"            # E: 1-free-no-2 (0), F: 1-free-has-2 (2q)
    if all(y == 1 for y in Y):
        return "A"                                   # all-ones (2q)
    if r1 == 1:
        return "M1"                                  # mixed r1=1 (1)
    if all(y in (1, 2) for y in Y) and Y.count(2) == 1:
        return "M2"                                  # (2,1^r) (1)
    return "M3"                                      # mixed else (2q)

W1 = {"M1", "M2"}
E = {"E"}


def achildren(X):
    out = []
    for x in sorted(set(X)):
        if x >= 2:
            lst = list(X); lst.remove(x); lst.append(x - 1)
            out.append(tuple(sorted(lst, reverse=True)))
    return out


def b6type(X):
    """0, 1, or 2 (meaning 2p). Fall-through returns -1 (must not happen)."""
    A = achildren(X)
    r1 = sum(1 for x in X if x == 1)
    aV1 = all((b5class_allones(Y) or b5class(Y) in V1) for Y in A)
    aV0 = any(b5class(Y) in V0 for Y in A)
    aNotV1 = any(not (b5class_allones(Y) or b5class(Y) in V1) for Y in A)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bcls = b4class(tuple(lst))
        bW1 = bcls in W1
        bE = bcls in E
    else:
        bcls, bW1, bE = None, False, False
    if aV1 and (r1 == 0 or bW1):
        return 0
    if aNotV1 and (r1 == 0 or not bW1) and (aV0 or (r1 >= 1 and bE)):
        return 1
    if (aNotV1 or (r1 >= 1 and not bW1)) and (not aV0) and (r1 == 0 or not bE):
        return 2
    return -1


def law_b6(R, X):
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    if R == 4: return 0
    if R == 5:
        # A child value: B5(4, Y) = 1 iff Y all-ones else 0
        # B child value: B4(4, X\\1) = 1 iff class in W1 else 0
        opts = set()
        for Y in achildren(X):
            opts.add(1 if b5class_allones(Y) else 0)
        r1 = sum(1 for x in X if x == 1)
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(1 if b4class(tuple(lst)) in W1 else 0)
        g = 0
        while g in opts:
            g += 1
        return g
    # R >= 6
    t = b6type(X)
    assert t >= 0, f"fall-through at X={X}"
    return t if t != 2 else 2 * (R % 2)


def census(smax, k=6):
    bad = 0; total = 0; fell = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                if R >= 6 and b6type(X) < 0:
                    fell += 1
                v = H(R, X, R - k)
                lv = law_b6(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if bad <= 10:
                        print(f"  BAD s={s} X={X} R={R} z={R-k} engine={v} law={lv}")
    print(f"B6 census s<={smax}: total={total} bad={bad} fall-through={fell}")
    return bad


if __name__ == "__main__":
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    sys.exit(1 if census(smax) else 0)
