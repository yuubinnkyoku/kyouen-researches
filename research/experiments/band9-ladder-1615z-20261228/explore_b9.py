#!/usr/bin/env python3
"""explore_b9.py - band-9 (z = R-9) reconnaissance: recursion hypothesis check.

Hypothesis (from PROOF-B8.md section 6): band 9's A children are band-8 cells
(whose law is the T8 type), B children are band-7 cells (t7 type). If the
ladder has reached a recursive fixed point, the band-9 value in the typed
region R >= 9 should be a function of (T8set, t7-of-B-child, r1>0, parity).
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren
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


def features(X):
    T8 = tuple(sorted(set(b8type(Y) for Y in achildren(X))))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b7t = b7type(tuple(lst))
    else:
        b7t = -1
    return (T8, b7t, r1 >= 1)


def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 14
    values = {}
    feat = {}
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(1, s + 1):
                v = H(R, X, R - 9)
                values[v] = values.get(v, 0) + 1
                if R >= 9:
                    f = features(X)
                    feat.setdefault(f, {}).setdefault((R % 2, v), 0)
                    feat[f][(R % 2, v)] += 1
    print("value set (band 9, s<=%d):" % smax, dict(sorted(values.items())))
    inconsistent = []
    for f, d in sorted(feat.items()):
        par = {}
        for (p, v), n in d.items():
            par.setdefault(p, set()).add(v)
        for p, vs in par.items():
            if len(vs) > 1:
                inconsistent.append((f, p, sorted(vs)))
    print("features seen:", len(feat))
    print("inconsistent (value not a function of (T8set, t7b, r1>0, parity)):", len(inconsistent))
    for row in inconsistent[:10]:
        print("  ", row)
    print("feature table:")
    for f, d in sorted(feat.items()):
        par = {}
        for (p, v), n in sorted(d.items()):
            par.setdefault(p, {})[v] = n
        print("  ", f, {p: dict(vv) for p, vv in sorted(par.items())})


if __name__ == "__main__":
    main()
