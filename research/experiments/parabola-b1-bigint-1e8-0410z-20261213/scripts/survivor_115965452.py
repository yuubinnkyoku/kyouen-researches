"""Analysis of the first budget-1 moment survivor beyond k = 94,906,268:
k = 115,965,452, found by the (1e8, 1e9] BigInt sweep (0410z session).
Computes: board, D(k) factorization (Pollard rho + Miller-Rabin), the
Theorem C (K2233) QR necessary condition per odd prime, gcd(2A,D), Smax,
and all S-candidates of the published b1 kill rule.
"""
from math import comb, gcd

def pollard_rho(m):
    if m % 2 == 0: return 2
    import random
    random.seed(1)
    while True:
        x = random.randrange(2, m); y = x; c = random.randrange(1, m); g = 1
        while g == 1:
            x = (x*x + c) % m
            y = (y*y + c) % m; y = (y*y + c) % m
            g = gcd(abs(x-y), m)
        if g != m: return g

def isprime(m):
    if m < 2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if m % p == 0: return m == p
    d_ = m-1; r = 0
    while d_ % 2 == 0: d_//=2; r+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x = pow(a,d_,m)
        if x in (m-1, 1): continue
        for _ in range(r-1):
            x = x*x % m
            if x == m-1: break
        else: return False
    return True

def factorize(m):
    fac = {}
    def _f(m):
        if m == 1: return
        for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
            if m % p == 0:
                fac[p] = fac.get(p,0)+1; _f(m//p); return
        if isprime(m): fac[m] = fac.get(m,0)+1; return
        g = pollard_rho(m); _f(g); _f(m//g)
    _f(m)
    return fac

k = 115965452
n = (comb(k,3) + k - 2)//2
d = k*k - 5*k + 8
print(f"k={k}  n_b={n:,}")
print(f"D(k) = {d:,}")
fac = factorize(d)
print("D(k) factorization:", fac)
oddfac = {p:v for p,v in fac.items() if p != 2}
print("distinct odd prime factors:", len(oddfac), oddfac)
N = 2*n*(n+1)*(2*n+1)//3
two_k5 = 2*k - 5
print("\nTheorem C (K2233) QR necessary condition per odd p (survivor must PASS):")
for p, v in oddfac.items():
    if p == 7: continue
    a = (N * two_k5) % p
    leg = pow(a % p, (p-1)//2, p) if a % p else 0
    print(f"  p={p}: (N(2k-5)|p) = " + ("PASS" if leg == 1 else ("0 (p|N, no obstruction)" if leg == 0 else "FAIL")))
A = (k*(k-3)//2)**2 - (k-2)
g = gcd(2*A, d)
Smax = 2*(3*n-3)//(k*(k-3))
print(f"\ng=gcd(2A,D)={g}, Smax={Smax}")
# S-candidates by direct quadratic-congruence solve (Smax << D/g, so at most
# a handful of root classes intersect [-Smax, Smax]; the full 1.16e8 scan is
# unnecessary). Cross-checked against the b1sweep.py scan() verdict.
from cong_solver import factorize as cs_factorize, solve_x2
assert N % g == 0
Dp = d // g
c = (-(N // g) * pow((2*A) // g, -1, Dp)) % Dp if Dp > 1 else 0
roots = solve_x2(c, Dp, fac=cs_factorize(Dp)) if Dp > 1 else [(0, 1)]
cands = []
seen = set()
for (r, M) in roots:
    j = 0
    while True:
        for S in (r + j*M, r - j*M if j > 0 else r + j*M):
            if S in seen: continue
            if -Smax <= S <= Smax:
                num = N + 2*A*S*S
                if num % d == 0:
                    Q = num // d
                    if Q % 2 == S % 2:
                        cands.append((S, Q)); seen.add(S)
        if r + j*M > Smax and (r - j*M < -Smax or j > 0 and r - j*M < -Smax):
            break
        j += 1
        if r + j*M > Smax and r - j*M < -Smax:
            break
cands.sort()
print(f"S-candidates: {len(cands)}")
for S, Q in cands:
    print(f"  S={S}  Q={Q}")
