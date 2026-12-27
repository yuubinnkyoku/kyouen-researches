#!/usr/bin/env python3
# K3522 kit independent cross-check (fresh Python implementation, separate code path).
# Checks: X1 SZ pointwise (s even 4..12), X2 OM pointwise (s odd 5..11),
# X3 count identity (1-free s<=12), X4 all-ones exception points vs raw recursion.
import sys
sys.setrecursionlimit(100000)

MEMO = {}
def H(R, X, z):
    # X: sorted-desc tuple
    if R == 0: return 0
    if len(X) == 0: return 0
    key = (R, X, z)
    v = MEMO.get(key)
    if v is not None: return v
    opts = set()
    for i, x in enumerate(X):
        if i > 0 and X[i-1] == x: continue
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
    MEMO[key] = g
    return g

def q(k): return k if k % 2 == 1 else k - 1
def PM(s, R):
    M = q(s+1)
    if R <= M: return 2 if R % 2 == 1 else 0
    return s % 2

def fams(s):
    out = []
    def rec(rem, maxt, cur):
        if rem == 0:
            if len(cur) >= 2: out.append(tuple(cur))
            return
        for t in range(min(maxt, rem), 0, -1):
            rec(rem - t, t, cur + [t])
    rec(s, s, [])
    return out

bad = 0; pts = 0
def chk(cond, tag, info):
    global bad, pts
    pts += 1
    if not cond:
        bad += 1
        if bad <= 10: print('BAD', tag, info, file=sys.stderr)

# X1: SZ pointwise s even 4..12
for s in range(4, 13, 2):
    for X in fams(s):
        if 1 not in X: continue
        n = len(X); Rmax = 2*s + n - 2
        for R in range(s, Rmax+1):
            sig = H(R, X, s-2); tau = H(R-1, X, s-3)
            chk((sig == 0) == (tau != 1), 'X1-SZ', (s, X, R, sig, tau))

# X2: OM pointwise s odd 5..11
for s in range(5, 12, 2):
    for X in fams(s):
        if 1 not in X: continue
        n = len(X); Rmax = 2*s + n - 2
        for t in range(s+2, Rmax+1):
            rho = H(t, X, s-1); sig = H(t-1, X, s-2)
            chk(rho in (1, 2), 'X2-RHO12', (s, X, t, rho))
            chk((rho == 2) == (sig == 0), 'X2-OM', (s, X, t, rho, sig))

# X3: count identity 1-free s<=12
for s in range(4, 13):
    for X in fams(s):
        if 1 in X: continue
        n = len(X); M = q(s+1); Rmax = 2*s + n - 2
        Kd = sum(1 for R in range(M+1, Rmax+1) if H(R, X, s) == 2)
        Kr = sum(1 for u in range(s+1, 2*s+n-2) if H(u, X, s-1) == (s-1) % 2)
        chk(Kd == Kr, 'X3-IDENT', (s, X, Kd, Kr))

# X4: all-ones exception points (raw recursion, k even 4..12 + k odd 5..11)
for k in range(4, 13, 2):
    X = (1,)*k
    chk(H(k+3, X, k-2) == 2, 'X4-SIG2', (k,))
    chk(H(k+2, X, k-3) == 1, 'X4-TAU1', (k,))
for k in range(5, 12, 2):
    X = (1,)*k
    chk(H(k+2, X, k-1) == 2, 'X4-RHO2', (k,))
    chk(H(k+1, X, k-2) == 0, 'X4-SIG0', (k,))

print('PY-XCHECK pts', pts, 'bad', bad)
sys.exit(0 if bad == 0 else 1)
