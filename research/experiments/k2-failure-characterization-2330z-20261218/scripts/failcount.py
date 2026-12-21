#!/usr/bin/env python3
"""Theorem F, finite cross-check leg: over the COMPLETE enumeration of all
(A,B) with p = A^2+B^2 prime, p <= 10^7, gcd(A,B)=1, opposite parity, verify:
  (1) gap1 == 0  <=>  A^2 - 4AB - B^2 > 0     [Theorem F, finite projection]
  (2) unit count 332,180 (= all primes 1 mod 4 up to 10^7) and failure
      count 98,079, and
  (3) for every failure, W = D = 2*x2 = 8AB(A^2-B^2) (u=1 scale).
gap1 = min(delta1,delta2) - W1 uses the PROVED closed forms (S10b + D2).

ERRATUM (vs the published k2scan-1e7 numbers): the k2scan.py outer loop bound
`while 2*A*A - 1 < Pmax + 2*A` stops at A = 2236, so the published sweep
covered only (A,B) with A <= 2236 (217,866 units, 52,284 failures), not all
p <= 10^7. failcount2.py reproduces those published numbers exactly under
the published loop bound, confirming the diagnosis. The 52,284 published
failure families remain valid infinite families and are complete for
p <= 2236^2 = 4,999,696; the complete p <= 10^7 failure count is 98,079.
"""
import sys
from math import gcd

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

Pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
n_units = 0
n_fail = 0
n_pos = 0
mismatch = []
first_fails = []
A = 1
while True:
    if A*A + 1 > 2*Pmax: break
    for B in range(1 + (A % 2 == 1), A, 2):  # opposite parity, B < A
        if A*A + B*B > Pmax: break
        if gcd(A, B) != 1: continue
        p = A*A + B*B
        if not is_prime(p): continue
        n_units += 1
        M = p*p
        x1 = 2*A*B*p; h1 = (A*A-B*B)*p
        x2 = 4*A*B*(A*A-B*B); h2 = abs(A**4-6*A*A*B*B+B**4)
        mx = max(x1,x2); mh = max(h1,h2); nh = min(h1,h2)
        W1 = min(max(mx, M+mh), max(mx+x2, M+h1), max(x1+mx, M+h2),
                 max(2*mx, M-nh), max(x1+mx, h1+mh), max(x2+mx, h2+mh),
                 max(2*x1, M+h1), max(2*x2, M+h2))
        d1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2)
        d2 = 2*max(M, x2+h2)
        D1 = min(d1, d2)
        gap1 = D1 - W1
        pos = (A*A - 4*A*B - B*B) > 0
        if pos: n_pos += 1
        isfail = (gap1 == 0)
        if isfail:
            n_fail += 1
            if len(first_fails) < 20:
                first_fails.append((A,B,p,W1))
        if isfail != pos:
            if len(mismatch) < 20:
                mismatch.append((A,B,p,gap1,pos))
        # (3) failure value check: W = D = 2*x2
        if isfail and (W1 != 2*x2 or D1 != 2*x2):
            if len(mismatch) < 20:
                mismatch.append(('value',A,B,p,W1,D1,2*x2))
    A += 1
print('units:', n_units)
print('failures (gap1==0):', n_fail)
print('A^2-4AB-B^2 > 0:', n_pos)
print('mismatches:', mismatch)
print('first failures:', first_fails)
if n_units == 332180 and n_fail == 98079 and n_pos == 98079 and not mismatch:
    print('FAILCOUNT OK: gap1==0 <=> A^2-4AB-B^2>0 on all 332,180 units; '
          '98,079 failures = 98,079 positive-discriminant units.')
else:
    print('FAILCOUNT MISMATCH')
    sys.exit(1)
