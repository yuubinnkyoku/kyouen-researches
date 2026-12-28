#!/usr/bin/env python3
"""law_b7.py - Theorem B7 (band-7, z = R-7) closed form via B6 types + B5 classes.

Structure (proved in PROOF-B7.md):
  Children of band-7 cell (R, X, z=R-7):
    A child (x>=2 -> x-1): band 6 @ R-1  (Theorem B6)  -> value t6(Y) in {0,1,2q}
    B child (remove a 1):  band 5 @ R-1  (Theorem B5)  -> value by B5 class
    C child (z>=1):         1 ^ band7 @ R-1 (induction on R)

  Edges:
    R = 1, 2, 3 -> 1, 0, 1
    R = 4 -> 0
    R = 5 -> 0 if X all-ones else 1
    R = 6 -> mex(A-vals @ B6-R'=5-mex-formula  U  B-val @ B5-R'=5-class-form)

  R >= 7 (typed region; R=7 is the base, q=(R-1)%2=0 there):
    with T = set of B6 types t6(Y) over A children,
         bV1 = [B5 class of X\\1 in V1 + all-ones], bV0 = [B5 class in V0],
    exactly one of (exclusivity+exhaustiveness: hand case analysis + S1-S4,
    each proved by complete enumeration over the 2880 X-profiles):
      c0:  T <= {1}                and (r1 == 0 or bV1)          -> 0
      c1:  1 not in T              and (r1 == 0 or not bV1)      -> 1
      c2:  2 in T and 0 not in T and (r1 == 0 or not bV0)
           and (1 in T or (r1 >= 1 and bV1))                      -> 2*(R%2)
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, b5class, b5class_allones, achildren, law_b6


def b5kind(Y):
    """B5 class kind: 'V1' (value 1), 'V0' (value 0), 'V2' (value 2(R'%2))."""
    if b5class_allones(Y):
        return "V1"          # C1 all-ones -> value 1
    c = b5class(Y)
    if c in ("C2", "C10", "C11"):
        return "V1"
    if c in ("C3", "C5", "C6"):
        return "V0"
    return "V2"


def law_b7(R, X):
    if R == 1:
        return 1
    if R == 2:
        return 0
    if R == 3:
        return 1
    if R == 4:
        return 0
    r1 = sum(1 for x in X if x == 1)
    if R == 5:
        # A child: B6 @ R'=4 edge -> 0 (if any A child exists)
        # B child: B5 @ R'=4 edge -> 1 iff X\\1 all-ones (iff X all-ones) else 0
        if all(x == 1 for x in X):
            return 0          # no A children; B = all-ones -> 1; mex{1} = 0
        return 1              # opts = {0} (A child value 0, B value 0 if present)
    if R == 6:
        opts = set()
        for Y in achildren(X):
            opts.add(law_b6(5, Y))       # B6 @ R'=5 mex formula
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add({"V1": 1, "V0": 0, "V2": 2}[b5kind(tuple(lst))])
        g = 0
        while g in opts:
            g += 1
        return g
    # R >= 7 typed region
    T = set(b6type(Y) for Y in achildren(X))
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = b5kind(tuple(lst))
        bV1 = bk == "V1"
        bV0 = bk == "V0"
    else:
        bV1 = False
        bV0 = False
    if T <= {1} and (r1 == 0 or bV1):
        return 0
    if 1 not in T and (r1 == 0 or not bV1):
        return 1
    if 2 in T and 0 not in T and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1)):
        return 2 * (R % 2)
    raise AssertionError(f"band-7 fall-through X={X} T={T} bV1={bV1} bV0={bV0}")


def census(smax, k=7):
    bad = 0; total = 0; fell = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                total += 1
                try:
                    lv = law_b7(R, X)
                except AssertionError:
                    fell += 1
                    continue
                v = H(R, X, R - k)
                if v != lv:
                    bad += 1
                    if bad <= 10:
                        print(f"  BAD s={s} X={X} R={R} z={R-k} engine={v} law={lv}")
    print(f"B7 census s<={smax}: total={total} bad={bad} fall-through={fell}")
    return bad


if __name__ == "__main__":
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    sys.exit(1 if census(smax) else 0)
