"""law48 == engine check (args: s_lo s_hi). All k in {7,8} comps in the
s-range, full window equality vs the pinned row engine.
Cache cleared after each s to bound memory (0448z lesson)."""
import sys, time
from functools import lru_cache
sys.setrecursionlimit(1000000)

def B(X): return sum(X) + len(X) - 1

@lru_cache(maxsize=None)
def row(c, X, y):
    if y + B(X) - c == 0:
        return 0
    opts = set(); seen = set()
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

from law48 import law48
from law4 import form_vals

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

slo, shi = int(sys.argv[1]), int(sys.argv[2])
t0 = time.time(); bad = 0; chk = 0; badlist = []
for k in (7, 8):
    for s in range(slo, shi + 1):
        for X in partitions_k(s, k):
            f = law48(X); sig = s % 2
            tau = f[1] if f[0] == "P" else None
            ymax = (tau + 4) if f[0] == "P" else 14
            vals = [row(4, X, y) for y in range(ymax + 1)]
            lv = form_vals(f, sig, ymax)
            chk += 1
            if vals != lv:
                bad += 1
                badlist.append((X, f, vals[:12], lv[:12]))
        row.cache_clear()
print("law48==engine k in {7,8} s in [%d,%d]: %d comps, bad: %d, time %.1fs" % (slo, shi, chk, bad, time.time() - t0))
for b in badlist[:15]:
    print("BAD", b[0], "law:", b[1], "engine:", b[2], "lawvals:", b[3])
