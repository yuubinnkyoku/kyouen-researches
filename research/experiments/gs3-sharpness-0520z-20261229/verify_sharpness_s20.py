import sys, time
from functools import lru_cache
sys.setrecursionlimit(1000000)

@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0: return 0
    opts = set(); seen = set()
    for i, x in enumerate(X):
        if x in seen: continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x-1,) + X[i+1:], reverse=True))
            opts.add(H(R-1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R-1, Y, z+1))
    if z >= 1:
        opts.add(1 ^ H(R-1, X, z-1))
    g = 0
    while g in opts: g += 1
    return g

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0: out.append(tuple(cur)); return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem-x, x, cur); cur.pop()
    rec(s, s, []); return out

def row_first_fail(X, w, ymax):
    sig = sum(X) % 2
    for y in range(0, ymax + 1):
        if y + w < 0: continue
        if H(y + w, X, y) != sig: return y
    return None

def w0_d(X, ymax=70, scan=10):
    B = sum(X) + len(X) - 1; d = 0
    while d < scan:
        if row_first_fail(X, B - d - 1, ymax) is None: d += 1
        else: return B - d, d
    return B - d, d

t0 = time.time()
bad1 = bad2 = bad3 = n = 0
ddist = {}
gcount = {}
for s in range(16, 21):
    for X in partitions(s):
        B = sum(X) + len(X) - 1; sig = sum(X) % 2
        w0, d = w0_d(X)
        sharp = (d == 0)
        n += 1
        if (2*X[0] >= B) != sharp:
            bad1 += 1; print("C1-MISMATCH", X, d, 2*X[0], B)
        g = H(B-1, X, 0)
        if (g != sig) != sharp:
            bad2 += 1; print("C2-MISMATCH", X, g, sig, d)
        if g > 2: bad2 += 1; print("G-BIG", X, g)
        if sharp and row_first_fail(X, B-1, 70) != 0:
            bad3 += 1; print("WITNESS", X)
        ddist[d] = ddist.get(d, 0) + 1
        gcount[g if g != sig else "SIG"] = gcount.get(g if g != sig else "SIG", 0) + 1
        H.cache_clear()
print(f"X20: census s in [16,20]: comps={n} C1bad={bad1} C2bad={bad2} witbad={bad3} [{time.time()-t0:.1f}s]")
print("d-dist:", sorted(ddist.items()))
print("g-census:", sorted(gcount.items(), key=lambda kv: str(kv[0])))

# layer verdict
ok = (bad1 == 0 and bad2 == 0 and bad3 == 0)
print(f"X20 EXTENSION: {'PASS' if ok else 'FAIL'} (C1+C2+witness, s in [16,20], {n} comps)")
sys.exit(0 if ok else 1)
