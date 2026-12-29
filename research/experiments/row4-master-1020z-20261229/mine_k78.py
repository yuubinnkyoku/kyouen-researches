"""Mine the Row_4 P-band structure at k=7,8 (j>=7 cores, beyond K3771 scope).

For every comp with k in {7,8}, s <= 40: compute the engine window,
classify the row as AS / P(tau) / OTHER(anomalies), and for P comps compute
the implied Lambda = tau + 4*o + t. Group by (k, j, o, w=#2s, th=#3s) and
dump the Lambda sets to identify the second-order parameterization.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

def B(X): return sum(X) + len(X) - 1

@lru_cache(maxsize=None)
def row(c, X, y):
    if y + B(X) - c == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(row(c, Y, y))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(row(c, Y, y + 1))
    if y >= 1:
        opts.add(1 ^ row(c, X, y - 1))
    g = 0
    while g in opts:
        g += 1
    return g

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

def classify(X, wmax=30):
    s = sum(X); sig = s % 2
    vals = [row(4, X, y) for y in range(wmax + 1)]
    if all(v == sig for v in vals):
        return ("AS", None)
    twos = [y for y, v in enumerate(vals) if v == 2]
    if len(twos) == 1:
        tau = twos[0]
        ok = all(v == 1 - sig for y, v in enumerate(vals) if y < tau)
        tail_ok = all(v == sig for y, v in enumerate(vals) if y > tau)
        if ok and tail_ok:
            return ("P", tau)
    return ("OTHER", [(y, v) for y, v in enumerate(vals) if v != sig][:8])

groups = {}
others = []
SMAX = 40
for k in (7, 8):
    for s in range(k, SMAX + 1):
        for X in partitions_k(s, k):
            f, tau = classify(X)
            if f == "OTHER":
                others.append((X, tau))
                continue
            o = X.count(1)
            core = tuple(p for p in X if p > 1)
            j = len(core)
            w = core.count(2)
            th = core.count(3)
            t = 2 * max(X) - B(X)
            key = (k, j, o, w, th)
            g = groups.setdefault(key, {"P": 0, "AS": 0, "lam": set()})
            if f == "P":
                g["P"] += 1
                g["lam"].add(tau + 4 * o + t)
            else:
                g["AS"] += 1
        row.cache_clear()

print("groups with P-claims (key -> Lambdas, #P, #AS):")
for key in sorted(groups):
    g = groups[key]
    if g["P"]:
        print("  k=%d j=%d o=%d w=%d th=%d  Lambda=%s  #P=%d #AS=%d" % (key[0], key[1], key[2], key[3], key[4], sorted(g["lam"]), g["P"], g["AS"]))
print()
print("groups with only AS (no P instance at s<=%d):" % SMAX)
nonly = 0
for key in sorted(groups):
    g = groups[key]
    if not g["P"]:
        nonly += 1
        if key[2] >= 1 or key[1] <= 6:
            print("  k=%d j=%d o=%d w=%d th=%d  #AS=%d" % (key + (g["AS"],)))
print("  (total AS-only groups: %d; all-ones and j<=6 exception-core groups listed only)" % nonly)
print()
print("OTHER forms:", len(others))
for X, a in others[:20]:
    print("  OTHER", X, a)
