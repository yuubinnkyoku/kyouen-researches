"""Independent budget-2 checker: NO congruence solver. Direct enumeration of
(S, w) pairs with exact integer arithmetic (w from -(6n-6) to 6n-6 step 2).
Different code path from b2scan.py (which solves w^2 = Xi+S*D mod 2D).
Usage: b2brute.py KLO KHI  -> prints verdict per k, compares nothing itself."""
import sys
from math import comb, isqrt

def D(k): return k*k - 5*k + 8
def n0(k): return (comb(k,3) + k - 1)//2

def qmin_b(k, n, S):
    a = (S - k*(k-1)//2)//k
    best = None
    for aa in (a-1, a, a+1):
        base = aa*k + k*(k-1)//2
        r = S - base
        if 0 <= r < k:
            xs = list(range(aa, aa+k))
            for i in range(k-r, k):
                xs[i] += 1
            if len(set(xs)) == k and all(-n <= x <= n for x in xs) and sum(xs) == S:
                q = sum(x*x for x in xs)
                if best is None or q < best: best = q
    return best

def qmax_b(k, n, S):
    # brute-ish structural: extremes + one free (same math, re-derived independently)
    best = None
    for j in range(0, k+1):
        top = [n - i for i in range(j)]
        rem = k - j
        bot = [-n + i for i in range(rem)]
        # no free point
        if sum(top) + sum(bot) == S:
            q = sum(x*x for x in top + bot)
            if best is None or q > best: best = q
        # free point replacing one bottom or extending
        if rem >= 1:
            for drop in range(rem):
                b2 = bot[:drop] + bot[drop+1:]
                x = S - sum(top) - sum(b2)
                used = set(top) | set(b2)
                if -n <= x <= n and x not in used:
                    q = sum(y*y for y in top) + sum(y*y for y in b2) + x*x
                    if best is None or q > best: best = q
        if j >= 1:
            for drop in range(j):
                t2 = top[:drop] + top[drop+1:]
                x = S - sum(t2) - sum(bot)
                used = set(t2) | set(bot)
                if -n <= x <= n and x not in used:
                    q = sum(y*y for y in t2) + sum(y*y for y in bot) + x*x
                    if best is None or q > best: best = q
    return best

def check(k):
    n = n0(k) - 1
    d = D(k)
    W3 = n*(n+1)*(2*n+1)//3
    kk = k*(k-3)
    Smax = 4*(3*n-3)//kk
    for S in range(0, Smax+1):
        e1 = S*kk//2
        wmax = 6*n - 6 - abs(e1)
        if wmax < 0: continue
        Xi = 2*(k-2)*S*S - 2*W3 - e1*e1
        Qmin = qmin_b(k, n, S); Qmax = qmax_b(k, n, S)
        for w in range(-(wmax - (wmax % 2 != S % 2)*1) if wmax >= 0 else 0, wmax+1):
            if w % 2 != S % 2: continue
            num = w*w - Xi
            if num % d != 0: continue
            j = num // d
            if j < Qmin or j > Qmax: continue
            if j % 2 != S % 2: continue
            return ("SURVIVE", (S, w, j))
    return ("KILL", None)

if __name__ == "__main__":
    klo, khi = int(sys.argv[1]), int(sys.argv[2])
    for k in range(klo, khi+1):
        if k % 4 != 1 or k < 5: continue
        v, w = check(k)
        print(f"k={k} {v} {w if w else ''}", flush=True)
