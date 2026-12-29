"""Closure verification suite for the k<=8 extension (law48).

RUN1: exhaustive closure, ALL k in {7,8} comps s<=36.
RUN2: balanced families (a copies of max M, rest over {1..5}), M 1..60.
RUN3: fuzz 3,000 random k in {7,8} comps, piles <= 60.
"""
import itertools, random, time
from closure48 import closure_check

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

def partitions_k(s, k):
    out = []
    def rec(rem, mx, cur):
        if len(cur) == k:
            if rem == 0:
                out.append(tuple(cur))
            return
        for x in range(min(mx, rem - (k - len(cur) - 1)), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out

t0 = time.time()
chk = 0; fails = []
for k in (7, 8):
    for s in range(k, 37):
        for X in partitions_k(s, k):
            ok, bad, ymax = closure_check(X)
            chk += 1
            if not ok:
                fails.append((X, bad[:2]))
print("RUN1 k in {7,8} s<=36 exhaustive closure:", chk, "fails:", len(fails), "time %.1fs" % (time.time() - t0))
for X, b in fails[:10]: print("  FAIL", X, b)

t0 = time.time()
chk2 = 0; fails2 = []
for k in (7, 8):
    for a in range(1, k+1):
        b = k - a
        rests = multisets(b, (1, 2, 3, 4, 5)) if b > 0 else [()]
        for r in rests:
            for M in range(1, 61):
                if a > 1 and M == 1:
                    continue
                X = tuple(sorted((M,)*a + r, reverse=True))
                ok, bad, ymax = closure_check(X)
                chk2 += 1
                if not ok:
                    fails2.append((X, bad[:2]))
print("RUN2 balanced families M 1..60:", chk2, "fails:", len(fails2), "time %.1fs" % (time.time() - t0))
for X, b in fails2[:10]: print("  FAIL", X, b)

random.seed(20261229)
chk3 = 0; fails3 = []
for _ in range(3000):
    k = random.randint(7, 8)
    X = tuple(sorted([random.randint(1, 60) for _ in range(k)], reverse=True))
    ok, bad, ymax = closure_check(X)
    chk3 += 1
    if not ok:
        fails3.append((X, bad[:2]))
print("RUN3 fuzz 3000 (k in {7,8}, piles <=60):", chk3, "fails:", len(fails3))
for X, b in fails3[:10]: print("  FAIL", X, b)
