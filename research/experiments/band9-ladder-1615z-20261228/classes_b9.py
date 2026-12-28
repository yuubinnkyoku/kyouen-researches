#!/usr/bin/env python3
"""classes_b9.py - all 40 (T8, b7t) classes: recurrence solution vs 3-clause law.
The 3-clause law: c0: 1 in T8 and 2 not in T8 -> 0
                  c1: 1 not in T8 and b7t != 1 -> 1
                  c2: else -> 2*(R%2)
Mismatched classes are the exact agenda for separation lemmas.
"""
import sys
sys.path.insert(0, '.')
from verify_b9 import Sopts, mex, simulate


def clause3(T8, b7t, R):
    if 1 in T8 and 2 not in T8:
        return 0
    if 1 not in T8 and b7t != 1:
        return 1
    return 2 * (R % 2)


def fmt_seq(seq):
    # seq: dict R->value for R=9..; render transient+cycle compactly
    vals = [seq[R] for R in range(9, 41)]
    pairs = [(seq[R], seq[R + 1]) for R in range(9, 40)]
    for i in range(len(pairs)):
        for L in range(1, 6):
            if pairs[i:i + L] == pairs[i + L:i + 2 * L]:
                tr = vals[:i]
                cyc = vals[i:i + L]
                return (tr, cyc)
    return (vals, [])


def main():
    subsets = [[], [0], [1], [2], [0, 1], [0, 2], [1, 2], [0, 1, 2]]
    bs = [-1, 0, 1, 2]
    print("class (T8, b7t) | recurrence (transient->cycle) | 3-clause | match?")
    mism = []
    for T8 in subsets:
        for b in bs:
            seq = simulate(frozenset(T8), b, 40)
            tr, cyc = fmt_seq(seq)
            # 3-clause values at R=9..15
            c3 = [clause3(T8, b, R) for R in range(9, 16)]
            rec = [seq[R] for R in range(9, 16)]
            ok = c3 == rec
            S0 = sorted(Sopts(frozenset(T8), b, 0))
            S1 = sorted(Sopts(frozenset(T8), b, 1))
            tag = "OK" if ok else "MISMATCH"
            if not ok:
                mism.append((T8, b))
            print("T8=%-10s b=%2d | S0=%-8s S1=%-10s | tr=%s cyc=%s | c3@9..15=%s | %s" % (
                T8, b, S0, S1, tr, cyc, c3, tag))
    print("\nmismatched classes (%d):" % len(mism))
    for T8, b in mism:
        seq = simulate(frozenset(T8), b, 40)
        print("  T8=%s b=%d -> rec@9..15=%s c3=%s" % (
            T8, b, [seq[R] for R in range(9, 16)], [clause3(T8, b, R) for R in range(9, 16)]))


if __name__ == "__main__":
    main()
