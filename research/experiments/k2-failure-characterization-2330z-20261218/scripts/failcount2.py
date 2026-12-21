#!/usr/bin/env python3
"""Replicate k2scan.py's EXACT loop structure (outer while bound included) to
diagnose the discrepancy between the published 217,866/52,284 numbers and the
complete p<=10^7 enumeration (332,180/98,079)."""
import sys
from math import gcd

def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d = n - 1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else:
            return False
    return True

Pmax = 10**7
n_units = 0
n_fail = 0
Amax_seen = 0
A = 1
while 2*A*A - 1 < Pmax + 2*A:  # k2scan's outer bound
    if A*A + 1 > 2*Pmax: break
    for B in range(1 + (A % 2 == 1), A, 2):
        if A*A + B*B > Pmax: break
        if gcd(A, B) != 1: continue
        p = A*A + B*B
        if not is_prime(p): continue
        n_units += 1
        Amax_seen = max(Amax_seen, A)
        M = p*p
        x1 = 2*A*B*p; h1 = (A*A-B*B)*p
        x2 = 4*A*B*(A*A-B*B); h2 = abs(A**4-6*A*A*B*B+B**4)
        mx = max(x1,x2); mh = max(h1,h2); nh = min(h1,h2)
        W1 = min(max(mx, M+mh), max(mx+x2, M+h1), max(x1+mx, M+h2),
                 max(2*mx, M-nh), max(x1+mx, h1+mh), max(x2+mx, h2+mh),
                 max(2*x1, M+h1), max(2*x2, M+h2))
        d1 = max(x1-h1, x2-h2) + max(M, x1+h1, x2+h2)
        d2 = 2*max(M, x2+h2)
        if min(d1, d2) - W1 == 0:
            n_fail += 1
    A += 1
print('k2scan-replica units:', n_units)
print('k2scan-replica failures:', n_fail)
print('max A reached:', Amax_seen)
