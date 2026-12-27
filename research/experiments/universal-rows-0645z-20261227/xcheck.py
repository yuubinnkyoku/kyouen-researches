# Independent Python implementation of H(R;X;z) (different code path from engine.js)
# Cross-checks Theorem U pattern on a sample of families.
import sys
from functools import lru_cache
sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def Hp(R, X, z):
    if R == 0: return 0
    if len(X) == 0: return 0
    opts = set()
    for i, x in enumerate(X):
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(Hp(R-1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(Hp(R-1, Y, z+1))
    if z >= 1:
        opts.add(1 ^ Hp(R-1, X, z-1))
    g = 0
    while g in opts: g += 1
    return g

def pattern(t, z): return 2*(t % 2) if t <= z else 1

def partitions(s, minlen=2, maxt=None, acc=()):
    if maxt is None: maxt = s
    if s == 0:
        if len(acc) >= minlen: yield acc
        return
    for t in range(min(maxt, s), 0, -1):
        yield from partitions(s - t, minlen, t, acc + (t,))

bad = 0; pts = 0
for s in range(3, 13):
    for X in partitions(s):
        for z in range(0, s):
            for t in range(0, z + 2):
                pts += 1
                if Hp(t, X, z) != pattern(t, z):
                    bad += 1
                    if bad < 5: print("BAD", s, X, z, t, Hp(t, X, z), pattern(t, z))
# spots
for X in [(10,9),(18,1),(15,3,1),(10,10),(7,6,6),(1,)*19]:
    s = sum(X)
    if s not in (19,20): continue
    for z in range(0, s):
        for t in range(0, z + 2):
            pts += 1
            if Hp(t, X, z) != pattern(t, z): bad += 1
print(f"PY-XCHECK points={pts} bad={bad}")
sys.exit(1 if bad else 0)
