#!/usr/bin/env python3
"""xcheck_b6.py - independent cross-check for Theorem B6 (separate code path).

- engine: from-scratch memoized recursion using an explicit dict (no lru_cache,
  children built by list manipulation, dedup by value set).
- law: independently re-transcribed from PROOF-B6.md sections 1/3/4 (B5/B4
  class tables + the three type conditions), not copied from law_b6.py /
  verify_b6.py.
- compositions: generated in ascending order then reversed (different
  generator from engine.partitions); the law normalizes every input to
  descending order (b5-lane lesson: position-dependent transcriptions bite).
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

def desc(X):
    return tuple(sorted(X, reverse=True))

# ---- B5 class kind of an A-child Y (desc input; PROOF-B6.md section 1) ----
def b5kind(Y):
    ones = Y.count(1)
    if ones == len(Y):
        return "V1"                      # C1 all-ones
    if ones == 0:
        if min(Y) >= 3: return "V1"      # C2
        if max(Y) == 2: return "V0"      # C3 (all 2s)
        return "V2"                      # C4
    if ones == 1:
        if 2 not in Y: return "V0"       # C5
        if Y == (2, 2, 1): return "V0"   # C6
        return "V2"                      # C7
    body = Y[:len(Y) - ones]             # non-1 parts, desc
    if body == (2, 2): return "V2"        # C8
    if body == (3,): return "V2"          # C9
    if body == (2,): return "V1"          # C10
    return "V1"                           # C11

# ---- B4 class kind of B = X\\1 (desc input; PROOF-B6.md section 1) ----
def b4kind(B):
    if not B:
        return "NONE"
    ones = B.count(1)
    if ones == 0:
        return "E" if 2 not in B else "X"   # E: value 0 / X: 2(R' mod 2)
    if ones == len(B):
        return "X"                           # all-ones
    if ones == 1:
        return "W1"                          # M1
    if all(t in (1, 2) for t in B) and B.count(2) == 1:
        return "W1"                          # M2
    return "X"                               # M3

def kind5_edge(Y):
    # B5 edge at R'=4: all-ones -> 1, else 0
    return 1 if min(Y) == 1 and max(Y) == 1 else 0

def b6(R, X):
    X = desc(X)
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    if R == 4: return 0
    r1 = X.count(1)
    # A children: decrement one occurrence of each distinct part >= 2
    A = []
    for x in set(X):
        if x >= 2:
            lst = list(X)
            lst[X.index(x)] = x - 1
            A.append(desc(lst))
    if R == 5:
        opts = set(kind5_edge(Y) for Y in A)
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add(1 if b4kind(desc(lst)) == "W1" else 0)
        g = 0
        while g in opts:
            g += 1
        return g
    # R >= 6
    kinds = [b5kind(Y) for Y in A]
    aV1 = all(k == "V1" for k in kinds)
    aV0 = any(k == "V0" for k in kinds)
    aNotV1 = any(k != "V1" for k in kinds)
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = b4kind(desc(lst))
        bW1 = bk == "W1"
        bE = bk == "E"
    else:
        bW1 = False; bE = False
    if aV1 and (r1 == 0 or bW1):
        return 0
    if aNotV1 and (r1 == 0 or not bW1) and (aV0 or (r1 >= 1 and bE)):
        return 1
    if (aNotV1 or (r1 >= 1 and not bW1)) and (not aV0) and (r1 == 0 or not bE):
        return 2 * (R % 2)
    raise AssertionError(f"xcheck fall-through X={X}")

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in comps(s):
            for R in range(1, s + 1):
                v = Hx(R, X, R - 6)
                lv = b6(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if len(first) < 10:
                        first.append(f"  s={s} X={X} R={R} eng={v} law={lv}")
    print(f"xcheck_b6.py (independent impl): s<={smax}: {total} cell-checks, bad={bad}")
    for f in first: print(f)
    sys.exit(0 if bad == 0 else 1)

if __name__ == "__main__":
    main()
