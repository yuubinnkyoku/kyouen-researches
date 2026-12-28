#!/usr/bin/env python3
"""xcheck_b5.py - independent cross-check for Theorem B5 (separate code path).

- engine: from-scratch memoized recursion using an explicit dict (no lru_cache,
  children built by list manipulation).
- law: independently re-transcribed from PROOF-B5.md section 1 (the class
  table), not copied from verify_b5.py.
- compositions: generated in ascending order then reversed (different
  generator from engine.partitions).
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
    for x in set(X):
        lst = [t for t in X]
        if x >= 2:
            lst.remove(x)
            lst.append(x - 1)
            opts[Hx(R - 1, tuple(sorted(lst, reverse=True)), z)] = 1
        else:
            lst.remove(1)
            opts[Hx(R - 1, tuple(sorted(lst, reverse=True)), z + 1)] = 1
    if z >= 1:
        opts[1 ^ Hx(R - 1, X, z - 1)] = 1
    g = 0
    while g in opts:
        g += 1
    MEMO[key] = g
    return g

def comps(s):
    out = []
    def rec(rem, lo, cur):
        if rem == 0:
            out.append(tuple(reversed(cur)))
            return
        for x in range(1, min(rem, lo) + 1):
            rec(rem - x, x, cur + [x])
    rec(s, s, [])
    return out

# independent transcription of the Theorem B5 class table
# (comps() emits ascending tuples; normalize to descending here - the class
# table is stated on descending compositions)
def b5(R, X):
    X = tuple(sorted(X, reverse=True))
    if R <= 4:
        # R=1 -> 1, R=2 -> 0, R=3 -> 1, R=4 -> all-ones ? 1 : 0
        if R == 1: return 1
        if R == 2: return 0
        if R == 3: return 1
        return 1 if max(X) == 1 else 0
    par = R % 2
    ones = X.count(1)
    if ones == 0:
        if min(X) >= 3: return 1
        if max(X) == 2: return 0
        return 2 * par
    if ones == 1:
        if 2 not in X: return 0
        if list(X) == [2, 2, 1]: return 0
        return 2 * par
    body = list(X[:len(X) - ones])
    if body == [2, 2]: return 2 * par
    if body == [3]: return 2 * par
    return 1

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in comps(s):
            for R in range(1, s + 1):
                v = Hx(R, X, R - 5)
                lv = b5(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if len(first) < 10:
                        first.append(f"  s={s} X={X} R={R} eng={v} law={lv}")
    print(f"xcheck_b5.py (independent impl): s<={smax}: {total} cell-checks, bad={bad}")
    for f in first: print(f)
    sys.exit(0 if bad == 0 else 1)

if __name__ == "__main__":
    main()
