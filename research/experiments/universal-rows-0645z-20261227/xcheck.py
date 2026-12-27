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

# ADDENDUM cross-checks (independent code path):
def q(k): return k if k % 2 == 1 else k - 1
def PM(s, R):
    M = q(s + 1)
    if R % 2 == 1 and R <= M: return 2
    if R % 2 == 0 and R <= M: return 0
    return s % 2
def vv(x, z, R):  # K0832 closed form (transcribed)
    if z == 0: return min(R, x) % 2
    L = x + z + 1
    if z == x:
        if R % 2 == 1 and R <= 2*x - 1: return 2
        if R % 2 == 0 and R <= x - 1: return 0
        return x % 2
    if 1 <= z <= x - 1:
        m = q(z)
        if R % 2 == 1 and R <= m: return 2
        if R % 2 == 0 and R <= m: return 0
        if R < L - 1: return (R + z) % 2
        return x % 2
    m = q(x)
    if R % 2 == 1 and R <= m: return 2
    if R % 2 == 0 and R <= m: return 0
    return x % 2

# A1: C-PM identity (s<=30, u<=3s+20): c_s(u)=v(s-1,s,u)===PM(s-1,u) except (s odd,u=s): 0 vs 2
for s in range(2, 31):
    for u in range(0, 3*s + 21):
        pts += 1
        cs, pm = vv(s - 1, s, u), PM(s - 1, u)
        ok = (cs == pm) if not (s % 2 == 1 and u == s) else (cs == 0 and pm == 2)
        if not ok:
            bad += 1
            if bad < 10: print("BAD-CPM", s, u, cs, pm)
# A2: ODD-EXACT (s odd 3..11, all has-1 families, row s === PM complete; tail R>=2s+n-1 is s%2 by K1312)
for s in range(3, 12, 2):
    for X in partitions(s):
        if 1 not in X: continue
        n = len(X)
        for R in range(0, 2*s + n - 1):
            pts += 1
            if Hp(R, X, s) != PM(s, R):
                bad += 1
                if bad < 10: print("BAD-OE", s, X, R, Hp(R, X, s), PM(s, R))
# A3: EVEN-EXACT (s even 4..10, >=2 ones, complete)
for s in range(4, 11, 2):
    for X in partitions(s):
        if X.count(1) < 2: continue
        n = len(X)
        for R in range(0, 2*s + n - 1):
            pts += 1
            if Hp(R, X, s) != PM(s, R):
                bad += 1
                if bad < 10: print("BAD-EE", s, X, R)
# A4: far-avoidance spot (s=3..9 has-1: parity-conditioned avoid on rho)
for s in range(3, 10):
    for X in partitions(s):
        if 1 not in X: continue
        n = len(X)
        for u in range(s, 2*s + n + 4):
            pts += 1
            r = Hp(u, X, s - 1)
            ok = (not (u >= s + 1 and r == 1)) if s % 2 == 0 else (r != 0)
            if not ok:
                bad += 1
                if bad < 10: print("BAD-FA", s, X, u, r)
print(f"PY-XCHECK points={pts} bad={bad}")
sys.exit(1 if bad else 0)
