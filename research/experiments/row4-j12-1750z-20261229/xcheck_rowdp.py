"""xcheck_rowdp.py - validate the DP engine against the pinned rowengine.

Layer X1: rowdp == rowengine on a broad set of small comps (all comps with
k in 1..12, s <= 16, window y <= 12), plus targeted j=11 comps with 1s and
small values (the y+1 shift paths), all with window 0..16.
"""
import time
import rowengine
import rowdp
from comps import comps_with_k

t0 = time.time()
chk = 0
bad = 0
badlist = []

# X1a: all comps k in 1..12, s <= 16, window 12
for k in range(1, 13):
    for s in range(k, 17):
        for X in comps_with_k(s, k):
            a = rowengine.row_window(4, X, 12)
            b = rowdp.rowdp(X, 12)
            chk += 1
            if a != b:
                bad += 1
                badlist.append((X, a, b))
rowengine.row.cache_clear()
print(f"X1a all comps k<=12 s<=16 window12: {chk} comps, bad {bad}", flush=True)

# X1b: targeted j=11 comps (1s, 2s, 3s mixed), window 16
target = []
for a in range(1, 12):
    for m in (4, 5, 6):
        rest = (1,) * (11 - a)
        X = tuple(sorted((m,) * a + rest, reverse=True))
        target.append(X)
for m in (3, 4, 5):
    for w2 in range(0, 12, 3):
        core = (m,) * (11 - w2) + (2,) * w2 if w2 <= 11 else None
        if core:
            target.append(tuple(sorted(core, reverse=True)))
chk2 = 0
bad2 = 0
for X in target:
    a = rowengine.row_window(4, X, 16)
    b = rowdp.rowdp(X, 16)
    chk2 += 1
    if a != b:
        bad2 += 1
        badlist.append((X, a, b))
    rowengine.row.cache_clear()
print(f"X1b targeted j=11 comps window16: {chk2} comps, bad {bad2}", flush=True)

# X1c: a couple of mid-size boxes (the OOM-class for lru_cache at 3.2GB is
# box ~5e4; check just below it, window 14)
mid = [(7, ) * 11, (6, ) * 12, (5, ) * 13]
chk3 = 0
bad3 = 0
for X in mid:
    a = rowengine.row_window(4, X, 14)
    b = rowdp.rowdp(X, 14)
    chk3 += 1
    if a != b:
        bad3 += 1
        badlist.append((X, a, b))
    rowengine.row.cache_clear()
print(f"X1c mid boxes window14: {chk3} comps, bad {bad3}", flush=True)

for X, a, b in badlist[:10]:
    print("BAD", X, "rowengine:", a, "rowdp:", b)
print(f"TOTAL {chk+chk2+chk3} comps, bad {bad+bad2+bad3}, time {time.time()-t0:.1f}s", flush=True)
