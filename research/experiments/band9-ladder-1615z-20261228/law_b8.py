#!/usr/bin/env python3
"""law_b8.py - Theorem B8 (band-8, z = R-8) closed form via B7 types + B6 types.

Structure (derived 2026-12-28, see PROOF-B8.md):
  Children of band-8 cell (R, X, z=R-8):
    A child (x>=2 -> x-1): band 7 @ R-1  (Theorem B7)  -> type t7(Y) in {0,1,2}
    B child (remove a 1):  band 6 @ R-1  (Theorem B6)  -> type t6(X\\1)
    C child (z>=1):         1 ^ band8 @ R-1 (induction on R)

  Edges:
    R = 1, 2, 3, 4 -> 1, 0, 1, 0   (X-independent)
    R = 5 -> 1                      (X-independent; A=B7@4=0, B=B6@4=0)
    R = 6 -> mex({B7@R'=5(Y_x)} U {B6@R'=5(X\\1)})
    R = 7 -> mex({B7@R'=6(Y_x)} U {B6@R'=6(X\\1)})

  R >= 8 (typed region; R=8 is the base, z=0 there):
    with T7 = set of B7 types t7 over A children,
         b = t6(X\\1) (B child's B6 type; only if r1 >= 1),
    exactly one of (c0/c1 exclusivity is unconditional; c2 = else;
    the c2 mex analysis needs sibling separations U1-U3, each proved by
    complete enumeration over the 25,200 pi8 profiles):
      c0:  0 not in T7 and 2 not in T7 and (r1 == 0 or b == 1)   -> 0
      c1:  1 not in T7 and (0 in T7 or (r1 >= 1 and b == 0))
           and (r1 == 0 or b != 1)                                -> 1
      c2:  else                                                   -> 2*(R%2)

  U1: 0 in T7  => 1 not in T7      (no t7 0/1 mixing among A children)
  U2: 0 in T7 and r1 >= 1 => b != 1
  U3: 1 in T7 and r1 >= 1 => b != 0
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren, law_b6
from law_b7 import b5kind, law_b7


def b7type(X):
    """B7 typed-region type of X (0/1/2), from Theorem B7 conditions."""
    T = set(b6type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = b5kind(tuple(lst))
        bV1 = bk == "V1"; bV0 = bk == "V0"
    else:
        bV1 = False; bV0 = False
    if T <= {1} and (r1 == 0 or bV1):
        return 0
    if 1 not in T and (r1 == 0 or not bV1):
        return 1
    if 2 in T and 0 not in T and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1)):
        return 2
    raise AssertionError(f"b7type fall-through X={X}")


def law_b8(R, X):
    if R == 1:
        return 1
    if R == 2:
        return 0
    if R == 3:
        return 1
    if R == 4:
        return 0
    if R == 5:
        return 1
    r1 = sum(1 for x in X if x == 1)
    if R == 6:
        opts = set(law_b7(5, Y) for Y in achildren(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(law_b6(5, tuple(lst)))
        g = 0
        while g in opts:
            g += 1
        return g
    if R == 7:
        opts = set(law_b7(6, Y) for Y in achildren(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(law_b6(6, tuple(lst)))
        g = 0
        while g in opts:
            g += 1
        return g
    # R >= 8 typed region
    T7 = set(b7type(Y) for Y in achildren(X))
    a0 = 0 in T7
    a1 = 1 in T7
    a2 = 2 in T7
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b = b6type(tuple(lst))
    else:
        b = None
    if not a0 and not a2 and (r1 == 0 or b == 1):
        return 0
    if not a1 and (a0 or (r1 >= 1 and b == 0)) and (r1 == 0 or b != 1):
        return 1
    return 2 * (R % 2)


def census(smax, k=8):
    bad = 0; total = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                total += 1
                v = H(R, X, R - k)
                lv = law_b8(R, X)
                if v != lv:
                    bad += 1
                    if bad <= 10:
                        print(f"  BAD s={s} X={X} R={R} z={R-k} engine={v} law={lv}")
    print(f"B8 census s<={smax}: total={total} bad={bad}")
    return bad


if __name__ == "__main__":
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    sys.exit(1 if census(smax) else 0)
