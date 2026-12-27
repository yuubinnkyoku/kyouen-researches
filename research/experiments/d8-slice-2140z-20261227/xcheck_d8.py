#!/usr/bin/env python3
"""Independent cross-check for the D8-SLICE LAW (this work).

Separate code path from verify_d8.js:
- H is re-implemented directly from the game definition (raw recursion + global
  dict memo; empty X falls out of the move loop, C still applies).
- The D8 claim is the Python port in d8claim_py.py, whose equivalence with the
  JS claims_d8.js is machine-verified over the full census domain
  (s=1..18 k=1..30, s=19..23 k=1..24, s=24 k=1..20; 179,364 points, 0
  mismatches) by the eqcheck run recorded in report.md.
- The staircase claim is re-implemented from the published statement (K3548).
Batteries:
  Y1: D8 claim vs Python H, s=1..12, k=1..12 (all families).
  Y2: OUT-OF-SAMPLE D8 claim vs Python H, s=19..21, k=1..6 (beyond the
      extraction census s<=18; the JS battery covers s=19..24).
  Y3: D8-REDUCTION identity (Python H at child coordinates), s=1..10, k=1..10:
      d8 = mex{ H(s-1+k,Y,s-8), H(s-1+k,X\\1,s-7), 1^H(s+k-1,X,s-9) (s>=9) }.
  Y4: [m,1] staircase d=1..12 vs Python H (d=12 beyond the d7 kit's d<=11),
      m=2..12, k=1..12, plus d8claim/stairClaim consistency at d=8.
  Y5: spot audit of census-exact quirk families at their own s (each encoded
      exception must be a real engine deviation with the claimed value).
Deterministic; prints a summary; exit 0 iff all checks pass.
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def _g(R, X, z):
    # X: tuple, descending. Moves: A (x>=2 -> x-1), B (1 -> remove, z+1), C (z>=1 -> z-1, xor 1).
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(_g(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(_g(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ _g(R - 1, X, z - 1))
    m = 0
    while m in opts:
        m += 1
    return m

def H(R, X, z):
    return _g(R, tuple(sorted(X, reverse=True)), z)

def mex(s):
    m = 0
    while m in s:
        m += 1
    return m

def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    hi = n if cap is None else min(n, cap)
    for x in range(hi, 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p

def a_children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)))
    return out

def remove_one(X):
    i = X.index(1)
    return tuple(X[:i] + X[i+1:])

# ---- D8 claim: machine-verified Python port of claims_d8.js ----
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from d8claim_py import d8claim

# ---- [m,1] staircase (K3548, published statement) ----
def stair_claim(m, d, k):
    s = m + 1
    base = s % 2
    if d <= 2 or d > m:
        return base
    depth = m - d + 1
    parity = (s + 1) % 2 if d % 2 == 1 else s % 2
    if k % 2 != parity or k > depth:
        return base
    return 2 if d == 3 else (s + 1) % 2

def main():
    bad = 0
    total = 0
    fails = []

    # Y1: D8 claim vs Python H, s=1..12, k=1..12
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 13):
                exp = H(s + k, X, s - 8)
                got = d8claim(s, list(X), k)
                c += 1
                if got != exp:
                    bad += 1
                    if len(fails) < 40:
                        fails.append(f"Y1 s={s} X={list(X)} k={k} got={got} exp={exp}")
    print(f"Y1 claim-vs-PyH s=1..12 k=1..12: {c} checks, {bad} bad")
    total += c

    # Y2: OOS s=19..21, k=1..6
    b2 = 0
    c = 0
    for s in range(19, 22):
        for X in parts(s):
            for k in range(1, 7):
                exp = H(s + k, X, s - 8)
                got = d8claim(s, list(X), k)
                c += 1
                if got != exp:
                    b2 += 1
                    if len(fails) < 40:
                        fails.append(f"Y2 s={s} X={list(X)} k={k} got={got} exp={exp}")
    print(f"Y2 OOS s=19..21 k=1..6: {c} checks, {b2} bad")
    bad += b2
    total += c

    # Y3: D8-REDUCTION identity, s=1..10, k=1..10
    b3 = 0
    c = 0
    for s in range(1, 11):
        for X in parts(s):
            X = tuple(sorted(X, reverse=True))
            for k in range(1, 11):
                opts = set()
                for Y in a_children(X):
                    opts.add(H(s - 1 + k, Y, s - 8))
                if 1 in X:
                    opts.add(H(s - 1 + k, remove_one(X), s - 7))
                if s >= 9:
                    opts.add(1 ^ H(s + k - 1, X, s - 9))
                red = mex(opts)
                v = H(s + k, X, s - 8)
                c += 1
                if v != red:
                    b3 += 1
                    if len(fails) < 40:
                        fails.append(f"Y3 s={s} X={list(X)} k={k} v={v} red={red}")
    print(f"Y3 D8-REDUCTION s=1..10 k=1..10: {c} checks, {b3} bad")
    bad += b3
    total += c

    # Y4: staircase d=1..12 vs PyH + d8claim consistency at d=8
    b4 = 0
    c = 0
    for m in range(2, 13):
        X = (m, 1)
        s = m + 1
        for d in range(1, 13):
            for k in range(1, 13):
                v = H(s + k, X, s - d)
                sc = stair_claim(m, d, k)
                c += 1
                if v != sc:
                    b4 += 1
                    if len(fails) < 40:
                        fails.append(f"Y4 m={m} d={d} k={k} v={v} stair={sc}")
        for k in range(1, 13):
            c += 1
            if d8claim(s, list(X), k) != stair_claim(m, 8, k):
                b4 += 1
                if len(fails) < 40:
                    fails.append(f"Y4 consistency m={m} k={k}")
    print(f"Y4 staircase d=1..12 + d8 consistency: {c} checks, {b4} bad")
    bad += b4
    total += c

    # Y5: quirk family spot audit (census-exact entries at their own s)
    QUIRKS = [
        (9,  [3, 3, 3]),            # [3^3]@9: k1->0
        (12, [3, 3, 3, 3]),         # [3^4]@12: k1->2, k3/k5->1
        (15, [3, 3, 3, 3, 3]),      # [3^5]@15: k2->2, k9->0
        (18, [3]*6),                 # [3^6]@18: k1,3,13->2
        (21, [3]*7),                 # [3^7]@21: k2->2
        (24, [3]*8),                 # [3^8]@24: k1->2, k3->1
        (12, [4, 4, 4]),             # [4^3]@12: k2,4->1
        (16, [4, 4, 4, 4]),          # [4^4]@16: k7,9->2
        (15, [4, 4, 4, 3]),          # k6,8->2
        (22, [6, 4, 3, 3, 3, 3]),   # k1->2 only (k3 clean)
        (22, [5, 4, 4, 3, 3, 3]),   # k1->2 only
        (22, [5, 5, 3, 3, 3, 3]),   # k1->2
        (14, [4, 3, 3, 2, 2]),      # k0->2
        (10, [4, 3, 2, 1]),          # k1,3->2
        (11, [4, 4, 2, 1]),          # k2,4->2
        (7,  [3, 1, 1, 1, 1]),      # [3,1^4]@7: k1->0
        (12, [3, 3, 2, 2, 1, 1]),   # [3^2,2^2,1,1]@12: k7->2
    ]
    b5 = 0
    c = 0
    for s, X in QUIRKS:
        for k in range(1, 13):
            exp = H(s + k, X, s - 8)
            got = d8claim(s, X, k)
            c += 1
            if got != exp:
                b5 += 1
                if len(fails) < 40:
                    fails.append(f"Y5 s={s} X={X} k={k} got={got} exp={exp}")
    print(f"Y5 quirk spot audit: {c} checks, {b5} bad")
    bad += b5
    total += c

    print(f"TOTAL: {total} checks, {bad} bad")
    for f in fails[:40]:
        print("  FAIL", f)
    if bad:
        print("XCHECK FAIL")
        sys.exit(1)
    print("XCHECK PASS")

if __name__ == '__main__':
    main()