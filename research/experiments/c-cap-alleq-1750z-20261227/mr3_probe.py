"""MR3 PROBE: sigma-13 term role and [3^4,2,2] exception isolation.

Companion probe to measure_c_cap.py (same verbatim _g port of xcheck_d6.py).
Proves-by-measurement the inequality analysis: sigma = sum(R)+4 >= 3mR+4,
so sigma-13 >= L(mR) for mR>=4 (the sigma-13 term never binds there);
it is needed only at [3^3,2,2]@13 (C=0) and [4,3,3,2,2]@14 (C=1).
The sigma=16 mR=3 families [6,3,3,2,2] and [5,4,3,2,2] follow the unified
formula (C=3), isolating the C=1 exception to the all-3s [3^4,2,2]@16.
18 families, KMAX=14, deterministic.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def _g(R, X, z):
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

KMAX = 14

def measure(R, label):
    X0 = tuple(sorted(list(R) + [2, 2], reverse=True))
    s = sum(X0)
    base = s % 2
    mR = min(R)
    vals = [_g(s + k, X0, s - 6) for k in range(1, KMAX + 1)]
    obsC = 0
    for k in range(1, KMAX + 1):
        if k % 2 != s % 2 and vals[k - 1] == 2:
            obsC = max(obsC, k)
    L = max((k for k in range(1, mR + 1) if k % 2 != s % 2), default=0)
    gen = min(s - 13, L)
    struct_ok = all(vals[k-1] == base for k in range(1, KMAX+1) if k % 2 == s % 2) \
        and all(vals[k-1] == 2 for k in range(1, KMAX+1) if k % 2 != s % 2 and k <= obsC) \
        and all(vals[k-1] == base for k in range(1, KMAX+1) if k % 2 != s % 2 and k > obsC)
    print(f"{label}@{s} base={base} vals={vals}")
    print(f"  obsC={obsC} struct_ok={struct_ok} mR={mR} L={L} sigma13={s-13} gen={gen} "
          f"gen={'HIT' if obsC == gen else 'MISS'}")
    _g.cache_clear()

fams = [
    ([4,3,3], "[4,3,3,2,2]"), ([5,3,3], "[5,3,3,2,2]"), ([6,3,3], "[6,3,3,2,2]"),
    ([7,3,3], "[7,3,3,2,2]"), ([8,3,3], "[8,3,3,2,2]"), ([9,3,3], "[9,3,3,2,2]"),
    ([5,4,3], "[5,4,3,2,2]"), ([4,4,3], "[4,4,3,2,2]"), ([6,4,3], "[6,4,3,2,2]"),
    ([5,5,3], "[5,5,3,2,2]"), ([6,5,3], "[6,5,3,2,2]"), ([4,3,3,3], "[4,3^3,2,2]"),
    ([3,3,3,3], "[3^4,2,2]"), ([4,4,5], "[4,4,5,2,2]"), ([4,5,5], "[4,5,5,2,2]"),
    ([10,3,3], "[10,3,3,2,2]"), ([5,3,3,3], "[5,3^3,2,2]"), ([6,3,3,3], "[6,3^3,2,2]"),
]
for R, lab in fams:
    measure(R, lab)
print("PROBE-DONE")
