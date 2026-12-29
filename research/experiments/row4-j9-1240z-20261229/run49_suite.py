"""run49_suite.py - Closure verification suite for the k<=11 extension (law49).

RUN1: exhaustive closure, ALL k in {9,10,11} comps s<=36.
RUN2: balanced families (a copies of max M, rest over {1..5} for k<=10 /
      {1..6} for k=11 - the j=11 contributing alphabet), M 1..60.
RUN3: near-max sweep {M-1,M} U {1..5} (k<=10) / {M-1,M} U {1..6} (k=11),
      M 6..60.
RUN4: fuzz 3,000 random k in {9,10,11} comps, piles <= 60.
Signature-memo dedup is used for the heavy families (per-comp semantics
unchanged; distinct signatures counted separately).
"""
import itertools, random, time
import closure49
from closure49 import closure_check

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

KS = (9, 10, 11)

t0 = time.time()
chk = 0; fails = []
for k in KS:
    for s in range(k, 37):
        for X in partitions_k(s, k):
            ok, bad, ymax = closure_check(X)
            chk += 1
            if not ok:
                fails.append((X, bad[:2]))
print("RUN1 k in {9,10,11} s<=36 exhaustive closure:", chk, "fails:", len(fails), "time %.1fs" % (time.time() - t0))
for X, b in fails[:10]: print("  FAIL", X, b)

t0 = time.time()
chk2 = 0; fails2 = []
for k in KS:
    rest_vals = (1, 2, 3, 4, 5, 6) if k == 11 else (1, 2, 3, 4, 5)
    for a in range(1, k+1):
        b = k - a
        rests = multisets(b, rest_vals) if b > 0 else [()]
        for r in rests:
            for M in range(1, 61):
                if a > 1 and M == 1:
                    continue
                X = tuple(sorted((M,)*a + r, reverse=True))
                ok, bad, ymax = closure_check(X)
                chk2 += 1
                if not ok:
                    fails2.append((X, bad[:2]))
print("RUN2 balanced families M 1..60:", chk2, "fails:", len(fails2), "distinct sigs:", len(closure49._sig_memo), "time %.1fs" % (time.time() - t0))
for X, b in fails2[:10]: print("  FAIL", X, b)

t0 = time.time()
chk3 = 0; fails3 = []
for k in KS:
    small = (1, 2, 3, 4, 5, 6) if k == 11 else (1, 2, 3, 4, 5)
    for M in range(6, 61):
        vals = sorted(set((M-1, M)) | set(small), reverse=True)
        for r in multisets(k, vals):
            if max(r) < M - 1:
                continue
            X = r
            ok, bad, ymax = closure_check(X)
            chk3 += 1
            if not ok:
                fails3.append((X, bad[:2]))
print("RUN3 near-max sweep M 6..60:", chk3, "fails:", len(fails3), "distinct sigs:", len(closure49._sig_memo), "time %.1fs" % (time.time() - t0))
for X, b in fails3[:10]: print("  FAIL", X, b)

random.seed(20261229)
chk4 = 0; fails4 = []
for _ in range(3000):
    k = random.randint(9, 11)
    X = tuple(sorted([random.randint(1, 60) for _ in range(k)], reverse=True))
    ok, bad, ymax = closure_check(X)
    chk4 += 1
    if not ok:
        fails4.append((X, bad[:2]))
print("RUN4 fuzz 3000 (k in {9,10,11}, piles <=60):", chk4, "fails:", len(fails4))
for X, b in fails4[:10]: print("  FAIL", X, b)
