"""verify49_mag.py - P-band magnitude engine verification for law49 (k in {9,10,11}).

The exhaustive engine runs (s<=36) see only AS claims for k>=9; the P band
starts at larger s. This script verifies P-predicted comps against the
pinned row engine with window = tau+12, stratified: one+ representative per
(k, a, o, small-counts, tau-bucket) class from the balanced and near-max
families, plus the (m^k) entry ladder. Per-comp cache clear (OOM
lesson). Entry-region magnitudes only (M<=12, tau<=24): the universal claim at
larger magnitudes is carried by the closure induction (run49_suite.py).
Args: k [m_hi].
"""
import sys, time, itertools
from functools import lru_cache
sys.setrecursionlimit(1000000)

def B(X): return sum(X) + len(X) - 1

@lru_cache(maxsize=None)
def row(c, X, y):
    if y + B(X) - c == 0:
        return 0
    opts = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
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
    while g in opts: g += 1
    return g

from law49 import law49
from law4 import form_vals

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

k = int(sys.argv[1])
MHI = int(sys.argv[2]) if len(sys.argv) > 2 else 9
TAU_CAP = 24
rest_vals = (1,2,3,4,5,6) if k == 11 else (1,2,3,4,5)

comps = []
for m in range(6, MHI+1):    # (m^k) entry ladder
    X = (m,)*k
    f = law49(X)
    if f[0] == "P":
        comps.append((X, f[1], "m^k"))
for M in range(6, 13):       # balanced
    for a in range(1, k+1):
        b = k - a
        rests = multisets(b, rest_vals) if b > 0 else [()]
        for r in rests:
            X = tuple(sorted((M,)*a + r, reverse=True))
            f = law49(X)
            if f[0] == "P" and f[1] <= TAU_CAP:
                comps.append((X, f[1], "bal"))
for M in range(8, 13):       # near-max
    vals = sorted(set((M-1, M)) | set(rest_vals), reverse=True)
    for r in multisets(k, vals):
        if max(r) < M-1: continue
        f = law49(r)
        if f[0] == "P" and f[1] <= TAU_CAP:
            comps.append((r, f[1], "nmax"))

def stratum(X, tau):
    o = X.count(1)
    core = tuple(p for p in X if p > 1)
    small = tuple(core.count(v) for v in range(2, 7))
    a = sum(1 for p in X if p == max(X))
    return (a, o, small, tau // 4)
CAP = 260
seen = {}
sel = []
for X, tau, fam in comps:
    if fam == "m^k":
        sel.append((X, tau, fam)); continue
    st = (fam,) + stratum(X, tau)
    if seen.get(st, 0) < 1 and len(sel) < CAP:
        seen[st] = 1
        sel.append((X, tau, fam))

print(f"k={k}: P comps collected {len(comps)}, stratified selection {len(sel)}", flush=True)
t0 = time.time(); bad = 0; done = 0
for X, tau, fam in sel:
    ts = time.time()
    f = law49(X); sig = sum(X) % 2
    ymax = tau + 12
    vals = [row(4, X, y) for y in range(ymax + 1)]
    lv = form_vals(f, sig, ymax)
    if vals != lv:
        bad += 1
        print("BAD", X, f, "engine:", vals[:16], "law:", lv[:16], flush=True)
    row.cache_clear()
    done += 1
    if done % 25 == 0:
        print(f"  progress {done}/{len(sel)} bad={bad} ({time.time()-t0:.0f}s)", flush=True)
print(f"k={k} magnitude P-band: {len(sel)} comps verified, bad: {bad}, time %.1fs" % (time.time() - t0), flush=True)
