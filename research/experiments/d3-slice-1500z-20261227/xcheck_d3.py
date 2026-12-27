#!/usr/bin/env python3
"""Independent xcheck for the D3-SLICE kit (1500z fast lane).

Separate code path from verify_d3.js:
- raw recursion engine (base cases only, no empty-fiber shortcut, own memo)
- claims re-implemented from the law text (not copied from JS)
- Y-batteries mirror V0/V1/V3/V4/V5 at reduced scale, plus an all-ones battery.
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)

MEMO = {}

def norm(X):
    return tuple(sorted(X, reverse=True))

def hraw(R, X, z):
    """Raw engine: H(0;X;z)=0; A: x>=2 -> x-1; B: 1 -> remove, z+1; C: z>=1 -> z-1 xor 1."""
    if R == 0:
        return 0
    key = (R, X, z)
    v = MEMO.get(key)
    if v is not None:
        return v
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = norm(X[:i] + (x - 1,) + X[i + 1:])
            opts.add(hraw(R - 1, Y, z))
        else:
            Y = norm(X[:i] + X[i + 1:])
            opts.add(hraw(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ hraw(R - 1, X, z - 1))
    v = min(set(range(max(opts) + 2 if opts else 1)) - opts) if opts else 0
    MEMO[key] = v
    return v

def mex(s):
    g = 0
    while g in s:
        g += 1
    return g

def parts(n, mx=None):
    if n == 0:
        yield ()
        return
    mx = mx if mx is not None else n
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x):
            yield (x,) + p

def ssum(X):
    return sum(X)

def all_ones(X):
    return all(x == 1 for x in X)

# ---------------- independent claim re-implementations ----------------

def d3_claim(s, X, k):
    """D3-SLICE LAW (from the report text):
    row s-3, base s%2.
    all-ones: s odd>=5 defect k=4 val 2; s even>=4 defect k=2 val 1.
    has-1 r=1: defects val 2 at k with k%2 != s%2 and k <= min(non-1)-1;
               [2,2,1]@5 instead defect at k=2.
    has-1 r>=2: only [2,1^(s-2)] with s even: defect k=1 val 2.
    1-free: defects val (s+1)%2 at k%2==s%2, k <= (single? s-4 : min-2);
            [2,2,2]@6 instead defect k=3 val 2.
    s<=3 (no C move): constant s%2.
    """
    if s <= 3:
        return s % 2
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 2 if (s >= 5 and k == 4) else 1
        return 1 if k == 2 else 0
    mu = min(X)
    if mu == 1:
        r = sum(1 for x in X if x == 1)
        Y = tuple(x for x in X if x != 1)
        if r == 1:
            if Y == (2, 2):
                return 2 if k == 2 else base
            muY = min(Y)
            if k % 2 != s % 2 and k <= muY - 1:
                return 2
            return base
        if Y == (2,) and s % 2 == 0:
            return 2 if k == 1 else base
        return base
    if X == (2, 2, 2):
        return 2 if k == 3 else base
    T = s - 4 if len(X) == 1 else mu - 2
    if k <= T and k % 2 == s % 2:
        return (s + 1) % 2
    return base

def off0_claim(s, X, d):
    """OFFSET-0 H(s;X;s-d). d=1: 1 (K3545). d=2,3: K3547. d=4: this work:
    1-free: 2 iff (s odd, min=2, |X|>=2) else 0;
    has-1: 1 iff (exactly one 1 or non-1 part == (2,)) else 2*(s%2);
    all-ones: 2*(s%2) (s>=4). s<=3 boundaries: s%2 (no C move)."""
    if d == 1:
        return 1
    if all_ones(X):
        if s == 1:
            return 1
        if d == 2:
            return 2 * (s % 2)
        if d == 3:
            return 0
        return s % 2 if s <= 3 else 2 * (s % 2)
    mu = min(X)
    if mu >= 2:
        if d == 2:
            return 0
        if d == 3:
            return 0 if s == 2 else 1
        if s <= 3:
            return s % 2
        return 2 if (s % 2 == 1 and mu == 2 and len(X) >= 2) else 0
    if d in (2, 3):
        return 2 * (s % 2)
    if s <= 3:
        return s % 2
    r = sum(1 for x in X if x == 1)
    Y = tuple(x for x in X if x != 1)
    return 1 if (r == 1 or Y == (2,)) else 2 * (s % 2)

def d2_claim(s, X, k):
    """D2-SLICE LAW (K3547)."""
    base = s % 2
    if all_ones(X):
        if s % 2 == 1:
            return 0 if (s >= 3 and k == 1) else 1
        return 2 if (s >= 4 and k == 3) else 0
    mu = min(X)
    if mu == 1:
        return base
    if len(X) == 1:
        T = s - 3
    else:
        T = mu - 1 - (0 if mu % 2 == s % 2 else 1)
    if k > T or k % 2 == s % 2:
        return base
    return 2 if k == mu - 1 else (0 if s % 2 == 1 else 1)

def d1_claim(s, X, k):
    """D1-SLICE LAW (K3546). Empty family: empty-fiber lemma (K3545 proved) -> 0."""
    if len(X) == 0:
        return 0
    mu = min(X)
    if s % 2 == 1:
        if all_ones(X):
            return 2 if (s >= 3 and k == 2) else 1
        if mu == 1:
            return 1
        return 0 if (k % 2 == 1 and k <= mu - 1) else 1
    if mu <= 2:
        return 0
    return 1 if (k % 2 == 0 and k <= mu - 1) else 0

def col_head(sChild):
    return 1 if sChild % 2 == 1 else 2

def far_field(sChild):
    return 1 if sChild % 2 == 1 else 0

def col_claim(sChild, Z, k):
    if len(Z) == 0:
        return 0
    if k == 1:
        return col_head(sChild)
    return mex({(sChild + 1) % 2, 1 ^ d1_claim(sChild, Z, k - 1)})

def stair_claim(m, d, k):
    """[m,1] STAIRCASE: d<=2 or d>m: base; else defects at
    k%2 != s%2 (d odd) / k%2 == s%2 (d even), k <= m-d+1,
    value 2 (d=3) or (s+1)%2 (d>=4)."""
    s = m + 1
    base = s % 2
    if d <= 2 or d > m:
        return base
    depth = m - d + 1
    par = (s + 1) % 2 if d % 2 == 1 else s % 2
    if k % 2 != par or k > depth:
        return base
    return 2 if d == 3 else (s + 1) % 2

def a_children(X):
    out = []
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            out.append(norm(X[:i] + (x - 1,) + X[i + 1:]))
    return out

def remove_one(X):
    i = X.index(1)
    return norm(X[:i] + X[i + 1:])

bad = 0
total = 0
def chk(tag, cond, info):
    global bad, total
    total += 1
    if not cond:
        bad += 1
        if bad <= 30:
            print(f"BAD {tag} {info}", file=sys.stderr)

# Y1: D3 law, s=1..12, k=1..14, all families
c = 0
for s in range(1, 13):
    for X in parts(s):
        Xn = norm(X)
        for k in range(1, 15):
            chk('Y1', hraw(s + k, Xn, s - 3) == d3_claim(s, Xn, k),
                f"s={s} X={Xn} k={k} eng={hraw(s + k, Xn, s - 3)} cl={d3_claim(s, Xn, k)}")
            c += 1
print(f"Y1 d3-law: {c} checks")

# Y2: OFF0 d=3,4, s=1..12
c = 0
for s in range(1, 13):
    for X in parts(s):
        Xn = norm(X)
        for d in (3, 4):
            chk('Y2', hraw(s, Xn, s - d) == off0_claim(s, Xn, d),
                f"d={d} s={s} X={Xn} eng={hraw(s, Xn, s - d)} cl={off0_claim(s, Xn, d)}")
            c += 1
print(f"Y2 off0: {c} checks")

# Y3: D2-IMPLICATION rewrite vs engine (independent), s=1..12, k=1..14
c = 0
for s in range(1, 13):
    for X in parts(s):
        Xn = norm(X)
        for k in range(1, 15):
            opts = set()
            for Y in a_children(Xn):
                opts.add(d1_claim(s - 1, Y, k))
            if 1 in Xn:
                opts.add(col_claim(s - 1, remove_one(Xn), k))
            if s >= 3:
                opts.add(1 ^ (d3_claim(s, Xn, k - 1) if k >= 2 else off0_claim(s, Xn, 3)))
            red = mex(opts)
            eng = hraw(s + k, Xn, s - 2)
            chk('Y3', red == eng, f"s={s} X={Xn} k={k} eng={eng} red={red}")
            c += 1
print(f"Y3 d2-implication: {c} steps")

# Y4: D3 rewrite vs engine ({D2,D1,OFF0(d4)} + engine d4), s=1..12, k=1..14
c = 0
for s in range(1, 13):
    for X in parts(s):
        Xn = norm(X)
        for k in range(1, 15):
            opts = set()
            for Y in a_children(Xn):
                opts.add(d2_claim(s - 1, Y, k))
            if 1 in Xn:
                opts.add(d1_claim(s - 1, remove_one(Xn), k))
            if s >= 4:
                opts.add(1 ^ (hraw(s + k - 1, Xn, s - 4) if k >= 2 else off0_claim(s, Xn, 4)))
            red = mex(opts)
            eng = hraw(s + k, Xn, s - 3)
            chk('Y4', red == eng, f"s={s} X={Xn} k={k} eng={eng} red={red}")
            c += 1
print(f"Y4 d3-rewrite: {c} steps")

# Y5: staircase, m=2..12, d=1..8, k=1..14
c = 0
for m in range(2, 13):
    Xn = (m, 1)
    s = m + 1
    for d in range(1, 9):
        for k in range(1, 15):
            chk('Y5', hraw(s + k, Xn, s - d) == stair_claim(m, d, k),
                f"m={m} d={d} k={k} eng={hraw(s + k, Xn, s - d)} cl={stair_claim(m, d, k)}")
            c += 1
print(f"Y5 staircase: {c} checks")

# Y6: all-ones battery, s=1..16, k=1..16 (D3 + OFF0 d=4)
c = 0
for s in range(1, 17):
    Xn = (1,) * s
    for k in range(1, 17):
        chk('Y6', hraw(s + k, Xn, s - 3) == d3_claim(s, Xn, k),
            f"allones s={s} k={k} eng={hraw(s + k, Xn, s - 3)} cl={d3_claim(s, Xn, k)}")
        c += 1
    chk('Y6', hraw(s, Xn, s - 4) == off0_claim(s, Xn, 4),
        f"allones off0d4 s={s} eng={hraw(s, Xn, s - 4)} cl={off0_claim(s, Xn, 4)}")
    c += 1
print(f"Y6 all-ones: {c} checks")

print(f"TOTAL: {total} checks, bad {bad}")
if bad:
    sys.exit(1)
print("XCHECK ALL PASS")
