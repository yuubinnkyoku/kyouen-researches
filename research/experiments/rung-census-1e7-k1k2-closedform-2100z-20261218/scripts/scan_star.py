"""Numerical scan: does W (= min of 8 candidates) ever equal 2M, 2h1, 2h2
for k=2-type (A,B) pairs?  u=1 (u-homogeneity: W=2h_i is u-independent).
Scan with and without p=A^2+B^2 prime."""
import math

def isprime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i*i <= n:
        if n % i == 0: return False
        i += 2
    return True

def W_and_heights(A, B):
    p = A*A + B*B
    M = p*p
    x1 = 2*A*B*p
    x2 = 4*A*B*(A*A - B*B)
    h1 = (A*A - B*B)*p
    h2 = abs(A**4 - 6*A*A*B*B + B**4)
    mx = max(x1, x2); mh = max(h1, h2); nh = min(h1, h2)
    C1 = max(mx, M+mh)
    C2 = max(x2+mx, M+h1)
    C3 = max(x1+mx, M+h2)
    C4 = max(2*mx, M-nh)
    C5a = max(x1+mx, h1+mh)
    C5c = max(x2+mx, h2+mh)
    C8 = max(2*x1, M+h1)
    C9 = max(2*x2, M+h2)
    W = min(C1, C2, C3, C4, C5a, C5c, C8, C9)
    return W, M, h1, h2, (C1,C2,C3,C4,C5a,C5c,C8,C9)

AMAX = 1500
danger_prime = []
danger_any = []
w2_prime = 0
units = 0
for A in range(2, AMAX+1):
    for B in range(1, A):
        if (A + B) % 2 == 0: continue
        if math.gcd(A, B) != 1: continue
        p = A*A + B*B
        pr = isprime(p)
        W, M, h1, h2, C = W_and_heights(A, B)
        units += 1
        if pr:
            w2 = (W % 4 == 2)
            if w2: w2_prime += 1
        hits = [v for v in (2*M, 2*h1, 2*h2) if W == v]
        if hits:
            rec = (A, B, p, pr, W, M, h1, h2, hits, C)
            (danger_prime if pr else danger_any).append(rec)
print(f'units scanned (A<={AMAX}): {units}, prime p: w2 units {w2_prime}')
print(f'dangerous with p prime: {len(danger_prime)}')
for r in danger_prime[:10]: print(' PRIME', r)
print(f'dangerous with p composite: {len(danger_any)}')
for r in danger_any[:15]: print(' COMP ', r)
