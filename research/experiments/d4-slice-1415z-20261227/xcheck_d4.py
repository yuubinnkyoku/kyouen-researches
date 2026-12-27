#!/usr/bin/env python3
"""Independent cross-check for the D4-SLICE kit (2026-12-27 1415z fast lane).

Separate code path from verify_d4.js:
- raw recursion engine re-implemented here from the game spec only
  (A: token>=2 -> -1; B: token 1 -> remove, z+1; C: z>=1 -> z-1, value^1; mex)
- every claim re-implemented from the published law text, not from the JS.
Fail-closed: exit 1 and nonzero bad on any mismatch.
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

# ---------- independent raw engine (own memo) ----------
memo = {}

def H(R, X, z):
    if R == 0 or not X:
        return 0
    key = (R, X, z)
    v = memo.get(key)
    if v is not None:
        return v
    child = set()
    for i, x in enumerate(X):
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            child.add(H(R - 1, Y, z))
        elif x == 1:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            child.add(H(R - 1, Y, z + 1))
    if z >= 1:
        child.add(H(R - 1, X, z - 1) ^ 1)
    g = 0
    while g in child:
        g += 1
    memo[key] = g
    return g

def parts(n, cap=None):
    if n == 0:
        yield ()
        return
    if cap is None or cap > n:
        cap = n
    for x in range(cap, 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p

def mex(vals):
    s = set(vals)
    g = 0
    while g in s:
        g += 1
    return g

def all_ones(X):
    return all(x == 1 for x in X)

def min_of(X):
    return X[-1]

# ---------- claims (re-implemented from law text) ----------

def d4_law(s, X, k):
    """D4-SLICE LAW: H(s+k; X; s-4). base = s%2.

    all-ones: s<=3 base; s=4: k=1 -> 1 else 0; s odd >=5: k=3 -> 0 else 1;
              s even >=6: k=1 -> 1, k=5 -> 2, else 0.
    1-free: s<=4 base; single: k not ~ s (mod 2), k<=s-5 -> (s+1)%2;
            mu=2 clean except [2,2,2]@6 k=2 ->1, [2,2,2,2]@8 k=5 ->2;
            else k not ~ s, k<=mu-2 -> 2 at k=mu-2 else (s+1)%2.
    has-1: s<=4 base; r=1: single-Y k ~ s, k<=m-3 -> (s+1)%2;
            multi-Y muY=2 clean except [2,2,1]@5 k=1->0, [2,2,2,1]@7 k=4->2;
            multi-Y muY>=3: k ~ s, k<=muY-2 -> (s+1)%2;
            r=2 single-Y: k not ~ s, k<=m-3 -> 2;
            r=2 multi-Y: k not ~ s, k<=T -> 2 (T = largest k<=muY, k not ~ s),
              except [2,2,1,1]@6 k=3->2, [3,3,1,1]@8 k=1->2, [3,2,1,1]@7 clean;
            r>=3: [2,1^r] defect 2 at smallest k with k not ~ s (k=1 if s even, k=2 if s odd);
                  [3,1^r] clean; [2,2,1^r] clean; generic defect 2 at k=1 iff s even.
    """
    base = s % 2
    if all_ones(X):
        if s <= 3:
            return base
        if s == 4:
            return 1 if k == 1 else 0
        if s % 2 == 1:
            return 0 if k == 3 else 1
        if k == 1:
            return 1
        if k == 5 and s >= 6:
            return 2
        return 0
    ones = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if ones == 0:
        if s <= 4:
            return base
        if len(Y) == 1:
            return (s + 1) % 2 if (k % 2 != s % 2 and k <= s - 5) else base
        mu = min_of(Y)
        if mu == 2:
            if Y == (2, 2, 2) and s == 6:
                return 1 if k == 2 else base
            if Y == (2, 2, 2, 2) and s == 8:
                return 2 if k == 5 else base
            return base
        if k % 2 != s % 2 and k <= mu - 2:
            return 2 if k == mu - 2 else (s + 1) % 2
        return base
    # has-1
    if s <= 4:
        return base
    if ones == 1:
        if len(Y) == 1:
            m = Y[0]
            return (s + 1) % 2 if (k % 2 == s % 2 and k <= m - 3) else base
        muy = min_of(Y)
        if muy == 2:
            if Y == (2, 2) and s == 5:
                return 0 if k == 1 else base
            if Y == (2, 2, 2) and s == 7:
                return 2 if k == 4 else base
            return base
        return (s + 1) % 2 if (k % 2 == s % 2 and k <= muy - 2) else base
    if len(Y) == 1:
        m = Y[0]
        if ones == 2:
            return 2 if (k % 2 != s % 2 and k <= m - 3) else base
        if m == 2:
            kk = 1 if s % 2 == 0 else 2
            return 2 if k == kk else base
        if m == 3:
            return base
        return 2 if (k == 1 and s % 2 == 0) else base
    muy = min_of(Y)
    if ones == 2:
        if X == (2, 2, 1, 1) and s == 6:
            return 2 if k == 3 else base
        if X == (3, 3, 1, 1) and s == 8:
            return 2 if k == 1 else base
        if X == (3, 2, 1, 1) and s == 7:
            return base
        T = muy if muy % 2 != s % 2 else muy - 1
        return 2 if (k % 2 != s % 2 and k <= T) else base
    if Y == (2, 2):
        return base
    return 2 if (k == 1 and s % 2 == 0) else base


def off0_law(s, X, d):
    """OFFSET-0 H(s; X; s-d), d=1..5 (d=1..4 published, d=5 this kit)."""
    if d == 1:
        return 1
    if all_ones(X):
        if s == 1:
            return 1
        if d == 2:
            return 2 * (s % 2)
        if d == 3:
            return 0
        if d == 4:
            return s % 2 if s <= 3 else 2 * (s % 2)
        return 0 if s == 2 else 1  # d == 5
    mu = min_of(X)
    if mu >= 2:  # 1-free
        if d == 2:
            return 0
        if d == 3:
            return 0 if s == 2 else 1
        if d == 4:
            if s <= 3:
                return s % 2
            return 2 if (s % 2 == 1 and mu == 2 and len(X) >= 2) else 0
        # d == 5
        if s <= 4:
            return s % 2
        if s % 2 == 1:
            return 2 if mu == 2 else 1
        return 1 if mu >= 3 else 0
    # has-1 non-all-ones
    if d == 2:
        return 2 * (s % 2)
    if d == 3:
        return 2 * (s % 2)
    ones = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    if d == 4:
        if s <= 3:
            return s % 2
        if ones == 1 or Y == (2,):
            return 1
        return 2 * (s % 2)
    # d == 5
    if ones == 1:
        if s <= 4:
            return s % 2
        if s == 5:
            return 0
        return 2 if (s % 2 == 1 and min_of(Y) == 2) else 0
    if ones == 2:
        if s <= 5:
            return 2 if s == 5 else 0
        if s == 6 and Y == (2, 2):
            return 0
        return 1
    if Y == (3,):
        return 2 * (s % 2)
    if Y == (2, 2):
        return 2 * (s % 2)
    return 1


def d3_law(s, X, k):
    """D3-SLICE LAW (K3548): H(s+k; X; s-3)."""
    if s <= 3:
        return s % 2
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 2 if (s >= 5 and k == 4) else 1
        return 1 if k == 2 else 0
    mu = min_of(X)
    if mu == 1:
        ones = sum(1 for x in X if x == 1)
        Y = tuple(x for x in X if x != 1)
        if ones == 1:
            if Y == (2, 2):
                return 2 if k == 2 else base
            muy = min_of(Y)
            return 2 if (k % 2 != s % 2 and k <= muy - 1) else base
        if Y == (2,) and s % 2 == 0:
            return 2 if k == 1 else base
        return base
    if X == (2, 2, 2):
        return 2 if k == 3 else base
    T = s - 4 if len(X) == 1 else mu - 2
    if k <= T and k % 2 == s % 2:
        return (s + 1) % 2
    return base


def d2_law(s, X, k):
    """D2-SLICE LAW (K3547): H(s+k; X; s-2)."""
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 0 if (s >= 3 and k == 1) else 1
        return 2 if (s >= 4 and k == 3) else 0
    mu = min_of(X)
    if mu == 1:
        return base
    if len(X) == 1:
        T = s - 3
    else:
        T = mu - 1 - (0 if mu % 2 == s % 2 else 1)
    if k > T or k % 2 == s % 2:
        return base
    return 2 if k == mu - 1 else (s + 1) % 2


def d1_law(s, X, k):
    """D1-SLICE LAW (K3546): H(s+k; X; s-1)."""
    if not X:
        return 0
    mu = min_of(X)
    if s % 2 == 1:
        if all_ones(X):
            return 2 if (s >= 3 and k == 2) else 1
        if mu == 1:
            return 1
        return 0 if (k % 2 == 1 and k <= mu - 1) else 1
    else:
        if mu <= 2:
            return 0
        return 1 if (k % 2 == 0 and k <= mu - 1) else 0


def stair_law(m, d, k):
    """[m,1] STAIRCASE (K3548)."""
    s = m + 1
    base = s % 2
    if d <= 2 or d > m:
        return base
    depth = m - d + 1
    parity = (s + 1) % 2 if d % 2 == 1 else s % 2
    if k % 2 != parity or k > depth:
        return base
    return 2 if d == 3 else (s + 1) % 2


def a_children(X):
    out, seen = [], set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True)))
    return out


def remove_one(X):
    i = X.index(1)
    return X[:i] + X[i+1:]


def main():
    bad = 0
    total = 0
    def check(tag, cond, info):
        nonlocal bad, total
        total += 1
        if not cond:
            bad += 1
            if bad <= 40:
                print(f"BAD {tag} {info}")

    # Y1: D4 law vs raw engine, s=1..12, k=1..14
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 15):
                v = H(s + k, X, s - 4)
                check('Y1', v == d4_law(s, X, k), f"s={s} X={X} k={k} got={v} exp={d4_law(s, X, k)}")
                c += 1
    print(f"Y1 d4-law: {c} checks")

    # Y2: OFF0 d=1..5 vs raw engine, s=1..12
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for d in range(1, 6):
                v = H(s, X, s - d)
                check('Y2', v == off0_law(s, X, d), f"d={d} s={s} X={X} got={v} exp={off0_law(s, X, d)}")
                c += 1
    print(f"Y2 off0 d=1..5: {c} checks")

    # Y3: D4-REDUCTION identity with raw engine children, s=1..12, k=1..14
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 15):
                opts = set()
                for Yc in a_children(X):
                    opts.add(H(s - 1 + k, Yc, s - 4))
                if 1 in X:
                    opts.add(H(s - 1 + k, remove_one(X), s - 3))
                if s >= 5:
                    opts.add(H(s + k - 1, X, s - 5) ^ 1)
                red = mex(opts)
                v = H(s + k, X, s - 4)
                check('Y3', v == red, f"s={s} X={X} k={k} v={v} red={red}")
                c += 1
    print(f"Y3 d4-reduction: {c} checks")

    # Y4: D3-IMPLICATION step-rewrite (claims only), s=1..12, k=1..14
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 15):
                opts = set()
                for Yc in a_children(X):
                    opts.add(d2_law(s - 1, Yc, k))
                if 1 in X:
                    opts.add(d1_law(s - 1, remove_one(X), k))
                if s >= 4:
                    opts.add((d4_law(s, X, k - 1) if k >= 2 else off0_law(s, X, 4)) ^ 1)
                red = mex(opts)
                cl = d3_law(s, X, k)
                eng = H(s + k, X, s - 3)
                check('Y4', red == cl, f"s={s} X={X} k={k} claim={cl} rewrite={red}")
                check('Y4e', red == eng, f"s={s} X={X} k={k} eng={eng} rewrite={red}")
                c += 1
    print(f"Y4 d3-implication: {c} steps")

    # Y5: obstruction rewrite (claims + raw d5), s=1..12, k=1..14
    c = 0
    for s in range(1, 13):
        for X in parts(s):
            for k in range(1, 15):
                opts = set()
                for Yc in a_children(X):
                    opts.add(d3_law(s - 1, Yc, k))
                if 1 in X:
                    opts.add(d2_law(s - 1, remove_one(X), k))
                if s >= 5:
                    opts.add((H(s + k - 1, X, s - 5) if k >= 2 else off0_law(s, X, 5)) ^ 1)
                red = mex(opts)
                cl = d4_law(s, X, k)
                eng = H(s + k, X, s - 4)
                check('Y5', red == cl, f"s={s} X={X} k={k} claim={cl} rewrite={red}")
                check('Y5e', red == eng, f"s={s} X={X} k={k} eng={eng} rewrite={red}")
                c += 1
    print(f"Y5 obstruction-rewrite: {c} steps")

    # Y6: staircase d=1..8, m=2..12, k=1..14
    c = 0
    for m in range(2, 13):
        X = (m, 1)
        s = m + 1
        for d in range(1, 9):
            for k in range(1, 15):
                v = H(s + k, X, s - d)
                check('Y6', v == stair_law(m, d, k), f"m={m} d={d} k={k} got={v} exp={stair_law(m, d, k)}")
                c += 1
    print(f"Y6 staircase: {c} checks")

    print(f"TOTAL {total} bad {bad}")
    if bad > 0:
        print("FAIL-CLOSED")
        sys.exit(1)
    print("ALL PASS")


if __name__ == '__main__':
    main()
