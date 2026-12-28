#!/usr/bin/env python3
"""xcheck_b7.py - independent cross-check for Theorem B7 (separate code path).

- engine: from-scratch memoized recursion using an explicit dict (no lru_cache).
- law: independently re-transcribed from PROOF-B7.md sections 3/4, with its own
  B6-type implementation (from PROOF-B6.md section 4) and own B5 class table
  (PROOF-B7.md section 0). Not copied from law_b7.py / law_b6.py.
- compositions: generated in ascending order then reversed; the law normalizes
  every input to descending order.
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

# ---- own B5 class table (PROOF-B7.md section 0) ----
def k5(Y):
    ones = Y.count(1)
    if ones == len(Y): return "V1"
    if ones == 0:
        if min(Y) >= 3: return "V1"
        if max(Y) == 2: return "V0"
        return "V2"
    if ones == 1:
        if 2 not in Y: return "V0"
        if Y == (2, 2, 1): return "V0"
        return "V2"
    body = Y[:len(Y) - ones]
    if body == (2, 2): return "V2"
    if body == (3,): return "V2"
    return "V1"

# ---- own B4 class table ----
def k4(B):
    if not B: return "NONE"
    ones = B.count(1)
    if ones == 0:
        return "E" if 2 not in B else "X"
    if ones == len(B): return "A"
    if ones == 1: return "M1"
    if all(t in (1, 2) for t in B) and B.count(2) == 1: return "M2"
    return "M3"

def achildren(X):
    out = []
    for x in set(X):
        if x >= 2:
            lst = list(X)
            lst[X.index(x)] = x - 1
            out.append(desc(lst))
    return out

# ---- own B6 type (PROOF-B6.md section 4) ----
def t6(Y):
    A = achildren(Y)
    r1 = Y.count(1)
    kinds = [k5(Z) for Z in A]
    aV1 = all(k == "V1" for k in kinds)
    aV0 = any(k == "V0" for k in kinds)
    aNotV1 = any(k != "V1" for k in kinds)
    bW1 = bE = False
    if r1 >= 1:
        lst = list(Y); lst.remove(1)
        bk = k4(tuple(lst))
        bW1 = bk in ("M1", "M2"); bE = bk == "E"
    if aV1 and (r1 == 0 or bW1): return 0
    if aNotV1 and (r1 == 0 or not bW1) and (aV0 or (r1 >= 1 and bE)): return 1
    return 2

# ---- Theorem B7 (PROOF-B7.md sections 3/4) ----
def b7(R, X):
    X = desc(X)
    if R == 1: return 1
    if R == 2: return 0
    if R == 3: return 1
    if R == 4: return 0
    r1 = X.count(1)
    if R == 5:
        if r1 == len(X): return 0
        return 1
    if R == 6:
        opts = set()
        for Y in achildren(X):
            # B6 @ R'=5 mex formula (own transcription)
            o = set()
            for Z in achildren(Y):
                o.add(1 if Z.count(1) == len(Z) else 0)
            if Y.count(1) >= 1:
                lst = list(Y); lst.remove(1)
                o.add(1 if k4(tuple(lst)) in ("M1", "M2") else 0)
            g = 0
            while g in o: g += 1
            opts.add(g)
        if r1 >= 1:
            lst = list(X); lst.remove(1)
            opts.add({"V1": 1, "V0": 0, "V2": 2}[k5(tuple(lst))])
        g = 0
        while g in opts: g += 1
        return g
    # R >= 7
    T = set(t6(Y) for Y in achildren(X))
    if r1 >= 1:
        lst = list(X); lst.remove(1)
        bk = k5(tuple(lst))
        bV1 = bk == "V1"; bV0 = bk == "V0"
    else:
        bV1 = False; bV0 = False
    if T <= {1} and (r1 == 0 or bV1):
        return 0
    if 1 not in T and (r1 == 0 or not bV1):
        return 1
    if 2 in T and 0 not in T and (r1 == 0 or not bV0) and (1 in T or (r1 >= 1 and bV1)):
        return 2 * (R % 2)
    raise AssertionError(f"xcheck b7 fall-through X={X}")

def main():
    smax = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    bad = 0; total = 0; first = []
    for s in range(1, smax + 1):
        for X in comps(s):
            for R in range(1, s + 1):
                v = Hx(R, X, R - 7)
                lv = b7(R, X)
                total += 1
                if v != lv:
                    bad += 1
                    if len(first) < 10:
                        first.append(f"  s={s} X={X} R={R} eng={v} law={lv}")
    print(f"xcheck_b7.py (independent impl): s<={smax}: {total} cell-checks, bad={bad}")
    for f in first: print(f)
    sys.exit(0 if bad == 0 else 1)

if __name__ == "__main__":
    main()
