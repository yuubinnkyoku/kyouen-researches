#!/usr/bin/env python3
"""Probe 2: factor m = 85*F(n) for k=19 column n=95..113, estimate |B|."""
import sys, time
from math import isqrt, gcd

_MR = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_prime(n):
    if n < 2:
        return False
    for p in _MR:
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _MR:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def pollard(n):
    if n % 2 == 0:
        return 2
    if is_prime(n):
        return n
    c = 1
    while True:
        x = y = 2
        d = 1
        cnt = 0
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            cnt += 1
            if cnt % 128 == 0:
                d = gcd(abs(x - y), n)
        if d != n:
            return d
        c += 1

def factor(n):
    f = {}
    if n <= 1:
        return f
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            f[v] = f.get(v, 0) + 1
            continue
        d = pollard(v)
        stack.append(d)
        stack.append(v // d)
    return f

def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

for n in range(95, 114, 2):
    if n % 3 == 0:
        continue
    m = 85 * fib(n)
    t0 = time.time()
    f = factor(m)
    el = time.time() - t0
    prod = 1
    for p, e in sorted(f.items()):
        if p % 4 == 1:
            prod *= (2 * e + 1)
    nfac = " * ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f.items()))
    print(f"n={n}: |B|~{prod} circle={4*prod} t={el:.1f}s")
    print(f"   {nfac}")
    sys.stdout.flush()
