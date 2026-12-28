#!/usr/bin/env python3
"""law_b9.py - Theorem B9 (band-9, z = R-9) closed form via B8 types + B7 types.

Structure (derived 2026-12-28, see PROOF-B9.md):
  Children of band-9 cell (R, X, z=R-9):
    A child (x>=2 -> x-1): band 8 @ R-1  (Theorem B8)  -> value g(t8(Y), (R-1)%2)
    B child (remove a 1):  band 7 @ R-1  (Theorem B7)  -> value g(t7(X\\1), (R-1)%2)
    C child (z>=1 only):   1 ^ band9 @ R-1, SAME X
  where g(t, q) = t if t in {0,1} else 2q.

  Edges (z < 1, so no C child; all child values from B8/B7 edge/typed laws,
  inside the verified domain R' <= s'):
    R = 1..4 -> 1, 0, 1, 0   (X-independent)
    R = 5    -> 1            (A = B8@4 = 0, B = B7@4 = 0)
    R = 6    -> 1 if X all-ones else 0
                (A = B8@5 = 1; B = B7@5 = 0 iff X\\1 all-ones, which for X
                 with a part >= 2 never happens; all-ones X: only B = 0)
    R = 7    -> mex({law_b8(6, Y) : Y dec} U {law_b7(6, X\\1)})
    R = 8    -> mex({law_b8(7, Y) : Y dec} U {law_b7(7, X\\1)})

  R >= 9 (typed region; R=9 is the base, z=0, no C child):
    with T8 = set of B8 types t8 over A children,
         b7t = t7(X\\1) (B child's B7 type; only if r1 >= 1; else -1),
    the value is the unique fixed point of the parity recurrence
        v(9) = mex(S(0)),  v(R) = mex(S((R-1)%2) + {1 ^ v(R-1)})
    where S(q) = {t : t in T8 cap {0,1}} + {2q if 2 in T8}
              + {b7t if b7t in {0,1}} + {2q if b7t == 2}.
    By the separation lemmas W1/W2/W3 (complete enumeration over the 241,919
    pi9 profiles) the realizable classes reduce it to the 3-clause law:
      c0:  1 in T8 and 2 not in T8              -> 0
      c1:  1 not in T8 and b7t != 1              -> 1
      c2:  else                                  -> 2*(R%2)
    The only realizable class violating W3-with-b=2 is ({1}, 2), realized
    solely by X=(3,1,1) (s=5 < 9), outside the typed domain R <= s.

  W1: not (0 in T8 and 1 in T8)          [no t8 0/1 mixing among A children]
  W2: 0 in T8  => b7t != 1
  W3: 1 in T8  => b7t != 0               [b7t == 2 only at X=(3,1,1)]
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren
from law_b7 import law_b7
from law_b8 import b7type, law_b8


def b8type(X):
    """B8 typed-region type of X (0/1/2)."""
    T7 = set(b7type(Y) for Y in achildren(X))
    a0 = 0 in T7; a1 = 1 in T7; a2 = 2 in T7
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b = b6type(tuple(lst))
    else:
        b = None
    if not a0 and not a2 and (r1 == 0 or b == 1):
        return 0
    if not a1 and (a0 or (r1 >= 1 and b == 0)) and (r1 == 0 or b != 1):
        return 1
    return 2


def klass(X):
    T8 = frozenset(b8type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b7t = b7type(tuple(lst))
    else:
        b7t = -1
    return T8, b7t


def _mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g


def law_b9(R, X):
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
        return 1
    if R == 6:
        if all(x == 1 for x in X):
            return 1
        return 0
    if R == 7:
        opts = set(law_b8(6, Y) for Y in achildren(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(law_b7(6, tuple(lst)))
        return _mex(opts)
    if R == 8:
        opts = set(law_b8(7, Y) for Y in achildren(X))
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(law_b7(7, tuple(lst)))
        return _mex(opts)
    # R >= 9 typed region
    T8, b7t = klass(X)
    if 1 in T8 and 2 not in T8:
        return 0
    if 1 not in T8 and b7t != 1:
        return 1
    return 2 * (R % 2)


def census(smax, k=9):
    bad = 0
    total = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                total += 1
                v = H(R, X, R - k)
                lv = law_b9(R, X)
                if v != lv:
                    bad += 1
                    if bad <= 10:
                        print("  BAD s=%d X=%s R=%d z=%d engine=%d law=%d" % (s, X, R, R - k, v, lv))
        print("s<=%d: total=%d bad=%d" % (s, total, bad), flush=True)
    print("B9 census s<=%d: total=%d bad=%d" % (smax, total, bad))
    return bad


if __name__ == "__main__":
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    sys.exit(1 if census(smax) else 0)
