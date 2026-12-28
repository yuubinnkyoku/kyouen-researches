#!/usr/bin/env python3
"""explore_b10.py - band-10 (z = R-10) reconnaissance: does the typed
recurrence structure repeat one more level?

Hypothesis: with T9 = {b9type(Y) : Y dec children}, b8t = b8type(X\\1),
  v10(10, X) = mex(S(0))            (base, z=0, no C child)
  v10(R, X)  = mex(S((R-1)%2) + {1 ^ v10(R-1, X)})   for R >= 11
where S(q) = {t : t in T9 cap {0,1}} + {2q if 2 in T9}
          + {b8t if b8t in {0,1}} + {2q if b8t == 2}.
Checks V1 (value = function of (class, R)) and V2 (simulation vs engine).
"""
import sys
sys.path.insert(0, '.')
from engine import H, partitions
from law_b6 import b6type, achildren
from law_b8 import b7type
from law_b9 import b8type


def b9type(X):
    T8 = frozenset(b8type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b7t = b7type(tuple(lst))
    else:
        b7t = -1
    if 1 in T8 and 2 not in T8:
        return 0
    if 1 not in T8 and b7t != 1:
        return 1
    return 2


def klass10(X):
    T9 = frozenset(b9type(Y) for Y in achildren(X))
    r1 = sum(1 for x in X if x == 1)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        b8t = b8type(tuple(lst))
    else:
        b8t = -1
    return T9, b8t


def Sopts(T9, b8t, q):
    s = set(t for t in T9 if t in (0, 1))
    if 2 in T9:
        s.add(2 * q)
    if b8t in (0, 1):
        s.add(b8t)
    elif b8t == 2:
        s.add(2 * q)
    return s


def mex(s):
    g = 0
    while g in s:
        g += 1
    return g


def simulate(T9, b8t, Rmax=60):
    S0 = Sopts(T9, b8t, 0)
    S1 = Sopts(T9, b8t, 1)
    # base R=10: children at R'=9 (odd) -> type-2 value 2 -> use S(1).
    # (band-9 base R=9 had children at R'=8 even -> S(0); parity alignment
    #  alternates per band: base R=k uses S((k-1)%2).)
    seq = {10: mex(S1)}
    for R in range(11, Rmax + 1):
        S = S1 if R % 2 == 0 else S0
        seq[R] = mex(S | {1 ^ seq[R - 1]})
    return seq


def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    table = {}
    seqs = {}
    v2bad = 0
    total = 0
    for s in range(1, smax + 1):
        for X in partitions(s):
            for R in range(10, s + 1):
                v = H(R, X, R - 10)
                total += 1
                c = klass10(X)
                table.setdefault((c, R), set()).add(v)
                if c not in seqs or seqs[c].get(R) is None:
                    seqs[c] = simulate(c[0], c[1], max(R, 60))
                if v != seqs[c][R]:
                    v2bad += 1
                    if v2bad <= 8:
                        print("V2 BAD s=%d X=%s R=%d engine=%d sim=%d" % (s, X, R, v, seqs[c][R]))
    multi = {k: v for k, v in table.items() if len(v) > 1}
    print("band-10 typed: cells=%d  conflicting (class,R)=%d  V2 sim mismatches=%d" % (total, len(multi), v2bad))
    for k, v in sorted(multi.items(), key=str)[:8]:
        print("   CONFLICT class=%s R=%d values=%s" % (sorted(k[0]), k[1], sorted(v)))
    # value set
    vals = {}
    for (c, R), vs in table.items():
        for v in vs:
            vals[v] = vals.get(v, 0) + 1
    print("value set:", dict(sorted(vals.items())))
    # class census + closed forms
    classes = sorted(set(c for (c, R) in table), key=str)
    print("classes seen: %d" % len(classes))
    for c in classes:
        seq = simulate(c[0], c[1], 60)
        vals2 = [seq[R] for R in range(10, 42)]
        pairs = [(seq[R], seq[R + 1]) for R in range(10, 41)]
        cyc = None
        for i in range(len(pairs)):
            for L in range(1, 6):
                if pairs[i:i + L] == pairs[i + L:i + 2 * L]:
                    cyc = (vals2[:i], vals2[i:i + L])
                    break
            if cyc:
                break
        rs = sorted(R for (cc, R) in table if cc == c)
        print("  T9=%s b8t=%2d  R=%d..%d  transient=%s cycle=%s" % (
            sorted(c[0]), c[1], min(rs), max(rs), cyc[0], cyc[1]))


if __name__ == "__main__":
    main()
