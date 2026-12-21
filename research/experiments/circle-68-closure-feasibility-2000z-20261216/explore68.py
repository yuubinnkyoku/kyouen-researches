#!/usr/bin/env python3
"""explore68.py — n=68 direction-window closure FEASIBILITY EXPLORATION
(long-lane 2000z session). NOT a proof; quantifies what closing m=68 at n=68
would take, as a planning datum for the next session.

Computes: budgets, windows, domain (forcing boundary), t-structure counts,
case-expansion counts, and a TIME-CAPPED measured run of the smallest
enumeration case (k=4 all-t=1) to estimate the full scale.
"""
import math, time, sys
from math import isqrt, gcd, comb
from collections import Counter
from fractions import Fraction

E12 = 10**12
def flo12(v2):
    return isqrt(v2 * E12 * E12)

prim = []
for a in range(-14, 15):
    for b in range(-14, 15):
        if a == 0 and b == 0:
            continue
        if gcd(abs(a), abs(b)) == 1:
            prim.append((a, b, a * a + b * b))
prim.sort(key=lambda t: (t[2], t[0], t[1]))

P = [0]
for (a, b, l2) in prim:
    P.append(P[-1] + flo12(l2))

NBOARD = 68
M = 68
BUD = {k: int((Fraction(4 * (NBOARD - 1)) - Fraction(239 * k, 408)) * E12) for k in (2, 3, 4)}

# m >= 69 exclusion at n=68 (budget side alone)
print(f"n=68: P(69) = {P[69]} > BUD_2 = {BUD[2]} ? {P[69] > BUD[2]} (margin {P[69]-BUD[2]})")

# forcing boundary
Lmax = BUD[2] - P[67]
l2max = max(l2 for l2 in range(1, 400) if flo12(l2) <= Lmax)
cut = next(i for i, v in enumerate(prim) if v[2] > l2max)
dom = prim[:cut]
print(f"forcing: max flo12(len) = {Lmax} -> len^2 <= {l2max} ({len(dom)} elements)")
print(f"  boundary {l2max+1} perfect square? {isqrt(l2max+1)**2 == l2max+1}")
# gap check: primitives at len^2 = l2max+1 .. first class above
above = [l2 for l2 in range(l2max + 1, l2max + 20) if any(v[2] == l2 for v in prim)]
print(f"  primitive classes just above boundary: {above}")

cnt = Counter(v[2] for v in dom)
classes = sorted(cnt.items())

for k in (4, 3, 2):
    w = BUD[k] - P[M]
    print(f"k={k}: window = {w} ({w/E12:.6f})")

# ---- t-structures per k ----
def t_structures(window_int):
    l2s = sorted(cnt)
    results = set()
    def rec(idx, used, remaining, items):
        if items:
            results.add(tuple(sorted(items)))
        for i in range(idx, len(l2s)):
            l2 = l2s[i]
            for c in range(1, 33):
                f = flo12(c * c * l2)
                if f > remaining:
                    break
                if used.get(l2, 0) + 1 > cnt[l2]:
                    continue
                used[l2] = used.get(l2, 0) + 1
                rec(i, used, remaining - f, items + ((c, l2),))
                used[l2] -= 1
    rec(0, {}, window_int, ())
    return sorted(results)

def case_count(structures):
    """Number of concrete cases (pinned-vector combinations), combinations not permutations."""
    total = 0
    for st in structures:
        if not st:
            total += 1
            continue
        ways = 1
        i = 0
        while i < len(st):
            j = i
            while j < len(st) and st[j] == st[i]:
                j += 1
            r = j - i
            ways *= comb(cnt[st[i][1]], r)
            i = j
        total += ways
    return total

STRUCTS = {}
CASES = {}
for k in (4, 3, 2):
    st = t_structures(BUD[k] - P[M])
    STRUCTS[k] = st
    CASES[k] = case_count(st) + 1  # + all-t=1
    print(f"k={k}: t-structures = {len(st)}  case expansions (incl all-t=1) = {CASES[k]}")
print(f"TOTAL cases: {CASES[4] + CASES[3] + CASES[2]} (n=69 was 125)")

# ---- measured capped run: k=4 all-t=1 (smallest) ----
CAP_S = int(sys.argv[1]) if len(sys.argv) > 1 else 100

def run_all_t1_capped(k, cap_s):
    flo = [flo12(v[2]) for v in dom]
    n_el = len(dom)
    bound = BUD[k]
    need = M
    INF = float("inf")
    sufmin = [[INF] * (need + 1) for _ in range(n_el + 1)]
    for i in range(n_el + 1):
        sufmin[i][0] = 0
    for i in range(n_el - 1, -1, -1):
        for c in range(1, need + 1):
            take = sufmin[i + 1][c - 1] + flo[i]
            skip = sufmin[i + 1][c]
            sufmin[i][c] = take if take < skip else skip
    enumerated = 0
    closed = 0
    t0 = time.time()
    deadline = t0 + cap_s
    timed_out = False
    # iterative DFS with explicit stack to allow timeout checks
    # state: (i, cnt, s, sx, sy, phase) — use recursion with time check
    sys.setrecursionlimit(10000)
    chosen = []
    def dfs(i, cnt, s, sx, sy):
        nonlocal enumerated, closed, timed_out
        if enumerated % 500000 == 0 and time.time() > deadline:
            timed_out = True
            return
        if timed_out:
            return
        if cnt == need:
            enumerated += 1
            if sx == 0 and sy == 0:
                closed += 1
            return
        if i >= n_el:
            return
        rem = need - cnt
        if s + sufmin[i][rem] > bound:
            return
        ns = s + flo[i]
        if ns + sufmin[i + 1][rem - 1] <= bound:
            v = dom[i]
            chosen.append(i)
            dfs(i + 1, cnt + 1, ns, sx + v[0], sy + v[1])
            chosen.pop()
            if timed_out:
                return
        dfs(i + 1, cnt, s, sx, sy)
    dfs(0, 0, 0, 0, 0)
    dt = time.time() - t0
    return enumerated, closed, dt, timed_out

for k in (4, 3, 2):
    en, cl, dt, to = run_all_t1_capped(k, CAP_S)
    rate = en / dt if dt > 0 else 0
    status = "TIMED OUT (lower bound)" if to else "COMPLETE"
    print(f"k={k} all-t=1: enumerated >= {en:,}  closed = {cl:,}  "
          f"{dt:.1f}s  rate {rate/1e6:.2f}M/s  {status}")
    if to:
        break
