#!/usr/bin/env python3
# Focused analysis of the k=232 discrepancy: my brute-force scan finds S-candidates
# (survivor) but the published cal.log kills it. Verify exactly, cross-check with the
# j-scan method, and characterize the v2(g) < v2(D) "even D'" class.
from math import isqrt, gcd

def nb(k): return (k*(k-1)*(k-2)//6 + k - 1)//2
def params(k):
    n = nb(k)
    D = k*k - 5*k + 8
    A = (k*(k-3)//2)**2 - (k-2)
    N = 2*n*(n+1)*(2*n+1)//3
    return n, D, A, N

def factor(x):
    f = {}
    d = 2
    while d*d <= x:
        while x % d == 0: f[d] = f.get(d,0)+1; x //= d
        d += 1 if d == 2 else 2
    if x > 1: f[x] = f.get(x,0)+1
    return f

k = 232
n, D, A, N = params(k)
print(f"k={k} n={n} D={D} A={A}")
print(f"D factorization: {factor(D)}")
print(f"N mod 823 = {N % 823}, N mod 2^6={N % 64}")
g = gcd(2*A, D)
print(f"g=gcd(2A,D)={g}, v2(D)={factor(D).get(2,0)}, v2(g)={factor(g).get(2,0)}")
Smax = 6*(n-1)//(k*(k-3))
print(f"Smax={Smax}")
# brute force all S
cands = []
for S in range(0, Smax+1):
    if (N + 2*A*S*S) % D == 0:
        cands.append((S, (N + 2*A*S*S)//D))
print(f"brute-force cands (S>=0): {cands}")
for S, Q in cands:
    v = N + 2*A*S*S
    assert v == Q * D and v % D == 0
# independent verification of one candidate by direct division
for S, Q in cands:
    print(f"  check S={S}: N+2A*S^2 = {Q} * D ? {N + 2*A*S*S == Q*D}")
# j-scan cross-check
Dp = D // g
c = (-(N//g) * pow((2*A//g) % Dp, -1, Dp)) % Dp
print(f"D'={Dp} (even? {Dp%2==0}), c={c}")
found = []
v = c; j = 0
while v <= Smax*Smax:
    r = isqrt(v)
    if r*r == v: found.append(r)
    j += 1; v = c + j*Dp
print(f"j-scan roots: {found}")
# 2-adic structure: solutions mod 64?
print(f"2A mod 64 = {2*A % 64}, N mod 64 = {N % 64}")
sols64 = [S for S in range(64) if (N + 2*A*S*S) % 64 == 0]
print(f"S mod 64 solutions: {sols64}")
sols823 = [S for S in range(823) if (N + 2*A*S*S) % 823 == 0]
print(f"S mod 823 solutions: {sols823}")

# ---- characterize the even-D' class among b1 boards [4,1e4] ----
print("\n== v2(gcd(2A,D)) < v2(D) boards among b1 in [4,1e4] ==")
evd = []
for kk in range(4, 10001):
    if kk % 4 == 1: continue
    nn, DD, AA, NN = params(kk)
    gg = gcd(2*AA, DD)
    v2D = factor(DD).get(2,0)
    v2g = factor(gg).get(2,0)
    if v2g < v2D:
        evd.append((kk, v2D, v2g))
print(f"count of even-D' boards: {len(evd)}")
print(f"first 20: {evd[:20]}")
# which of my 13 survivors are even-D'?
surv13 = [4, 8, 11, 12, 16, 19, 28, 56, 143, 232, 1362, 2679, 7887]
for kk in surv13:
    nn, DD, AA, NN = params(kk)
    gg = gcd(2*AA, DD)
    v2D = factor(DD).get(2,0); v2g = factor(gg).get(2,0)
    print(f"  k={kk}: v2(D)={v2D} v2(g)={v2g} {'EVEN-DP' if v2g < v2D else ''}")
