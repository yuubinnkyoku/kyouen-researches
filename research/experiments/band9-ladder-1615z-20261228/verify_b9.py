#!/usr/bin/env python3
"""verify_b9.py - Theorem B9 candidate: band-9 (z = R-9) closed form via recurrence.

Rigorous derivation (given Theorems B8, B7, B6 and the engine child structure):
  Children of band-9 cell (R, X, z=R-9):
    A child (x>=2 -> x-1): band 8 @ R-1  -> value g(t8(Y), (R-1)%2)
    B child (remove a 1):  band 7 @ R-1  -> value g(t7(X\\1), (R-1)%2)
    C child (z>=1 only):   1 ^ band9 @ R-1, SAME X
  where g(t, q) = t if t in {0,1} else 2q.

  Hence with class(X) = (T8 = {t8(Y) : Y in dec children}, b7t = t7(X\\1) or -1):
    v9(9, X)  = mex(S(0))                       [base: z=0, no C child]
    v9(R, X)  = mex(S((R-1)%2) + {1 ^ v9(R-1, X)})   for R >= 10
  where S(q) = {t : t in T8 cap {0,1}} + {2q if 2 in T8}
             + {b7t if b7t in {0,1}} + {2q if b7t == 2}.

This file checks on a census:
  V0: b8type reconstruction == law_b8 typed region (transcription safety)
  V1: value is a function of (class, R) over all band-9 cells
  V2: recurrence simulation matches engine exactly, per (class, R)
  V3: realizable classes + closed form (transient + cycle) per class
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren
from law_b8 import b7type, law_b8


def b8type(X):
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
    return (T8, b7t)


def Sopts(T8, b7t, q):
    s = set(t for t in T8 if t in (0, 1))
    if 2 in T8:
        s.add(2 * q)
    if b7t in (0, 1):
        s.add(b7t)
    elif b7t == 2:
        s.add(2 * q)
    return s


def mex(s):
    g = 0
    while g in s:
        g += 1
    return g


def simulate(T8, b7t, Rmax=40):
    """Closed-form sequence v9(9..Rmax) for a class."""
    S0 = Sopts(T8, b7t, 0)
    S1 = Sopts(T8, b7t, 1)
    seq = {9: mex(S0)}
    for R in range(10, Rmax + 1):
        S = S1 if R % 2 == 0 else S0
        seq[R] = mex(S | {1 ^ seq[R - 1]})
    return seq


def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    # V0: b8type transcription check vs published law_b8 (typed region R>=8)
    v0bad = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            t = b8type(X)
            for R in range(8, s + 1):
                lv = law_b8(R, X)
                w = t if t != 2 else 2 * (R % 2)
                if lv != w:
                    v0bad += 1
                    if v0bad <= 5:
                        print("V0 BAD s=%d X=%s R=%d law=%d recon=%d" % (s, X, R, lv, w))
    print("V0 (b8type reconstruction vs law_b8, R>=8): bad=%d" % v0bad)

    # V1/V2: census
    v1bad = 0
    v2bad = 0
    total = 0
    table = {}   # (class, R) -> set of engine values
    seqs = {}    # class -> simulated sequence
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(9, s + 1):
                v = H(R, X, R - 9)
                total += 1
                c = klass(X)
                table.setdefault((c, R), set()).add(v)
                if c not in seqs:
                    seqs[c] = simulate(c[0], c[1], R)
                elif seqs[c].get(R) is None:
                    seqs[c] = simulate(c[0], c[1], R)
                if v != seqs[c][R]:
                    v2bad += 1
                    if v2bad <= 10:
                        print("V2 BAD s=%d X=%s R=%d engine=%d sim=%d" % (s, X, R, v, seqs[c][R]))
    multi = {k: v for k, v in table.items() if len(v) > 1}
    v1bad = len(multi)
    print("V1 (value = function of (class,R)): cells=%d conflicting (class,R)=%d" % (total, v1bad))
    for k, v in sorted(multi.items(), key=str)[:10]:
        print("   V1 CONFLICT class=%s R=%d values=%s" % (k[0], k[1], sorted(v)))
    print("V2 (recurrence simulation vs engine): bad=%d" % v2bad)

    # V3: closed forms
    print("\nV3: realizable classes and closed forms:")
    classes = sorted(set(c for (c, R) in table), key=str)
    for c in classes:
        seq = simulate(c[0], c[1], 40)
        # find transient end: smallest t such that seq is in cycle from t on
        vals = [seq[R] for R in range(9, 41)]
        # detect cycle in the (even, odd) pair sequence
        pairs = [(seq[R], seq[R + 1]) for R in range(9, 40)]
        cyc_start = None
        for i in range(len(pairs)):
            for L in range(1, 6):
                if pairs[i:i + L] == pairs[i + L:i + 2 * L]:
                    cyc_start = (i, L)
                    break
            if cyc_start:
                break
        i, L = cyc_start
        transient = vals[:i]
        cycle = vals[i:i + L]
        rs = sorted(R for (cc, R) in table if cc == c)
        print("  T8=%s b7t=%2d  R-range=%d..%d  transient=%s cycle=%s" % (
            sorted(c[0]), c[1], min(rs), max(rs), transient, cycle))
    print("\nclasses seen: %d" % len(classes))


if __name__ == "__main__":
    main()
