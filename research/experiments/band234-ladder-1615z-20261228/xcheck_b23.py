#!/usr/bin/env python3
"""xcheck_b23.py - independent cross-check (separate code path from verify_b23.py).

- engine: from-scratch memoized recursion using an explicit dict (no lru_cache,
  no tuple-sort trick: children built by list manipulation + sorted()).
- laws: independently re-transcribed from PROOF-B234.md statements.
- partitions: generated in ascending order then reversed (different generator).
"""
import sys

MEMO = {}
def Hx(R, X, z):
    if R == 0:
        return 0
    key = (R, X, z)
    if key in MEMO:
        return MEMO[key]
    opts = {}
    done = set()
    for x in set(X):
        if x >= 2:
            lst = [t for t in X]
            lst.remove(x)
            lst.append(x - 1)
            child = tuple(sorted(lst, reverse=True))
            opts[Hx(R - 1, child, z)] = 1
        else:
            lst = [t for t in X]
            lst.remove(1)
            child = tuple(sorted(lst, reverse=True))
            opts[Hx(R - 1, child, z + 1)] = 1
    if z >= 1:
        opts[1 ^ Hx(R - 1, X, z - 1)] = 1
    g = 0
    while g in opts:
        g += 1
    MEMO[key] = g
    return g

def comps(s):
    """all compositions of s as descending tuples (ascending generator, reversed)."""
    out = []
    def rec(rem, lo, cur):  # ascending parts
        if rem == 0:
            out.append(tuple(reversed(cur)))
            return
        for x in range(1, min(rem, lo) + 1):
            rec(rem - x, x, cur + [x])
    rec(s, s, [])
    return out

# independent law transcription (from the theorem statements, not from verify_b23.py)
def b2(R, X):
    if R == 1:
        return 1
    if 1 in X:
        return 2 if R % 2 == 1 else 0
    return 0

def b3(R, X):
    if R == 1:
        return 1
    if R == 2:
        return 0
    ones = (1 in X)
    big = any(t >= 2 for t in X)
    if ones and big:
        return 2 if R % 2 == 1 else 0
    if not ones:
        return 1
    return 0  # all-ones

def b4(R, X):
    if R == 1:
        return 1
    if R == 2:
        return 0
    if R == 3:
        return 1
    ones = sum(1 for t in X if t == 1)
    has_one = 1 in X
    has_two = 2 in X
    has_big = any(t >= 2 for t in X)
    if not has_one:
        return (2 if R % 2 == 1 else 0) if has_two else 0
    if not has_big:
        return 2 if R % 2 == 1 else 0
    if ones == 1:
        return 1
    if has_two and not any(t >= 3 for t in X) and X.count(2) == 1:
        return 1  # (2,1^r), r>=2
    return 2 if R % 2 == 1 else 0

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in comps(s):
            for R in range(1, s + 1):
                for k, law in ((2, b2), (3, b3), (4, b4)):
                    v = Hx(R, X, R - k)
                    lv = law(R, X)
                    total += 1
                    if v != lv:
                        bad += 1
                        if len(first) < 10:
                            first.append(f"  s={s} X={X} R={R} k={k} eng={v} law={lv}")
    print(f"xcheck_b23.py (independent impl): s<={smax}: {total} cell-checks, bad={bad}")
    for f in first: print(f)
    sys.exit(0 if bad == 0 else 1)

if __name__ == "__main__":
    main()
