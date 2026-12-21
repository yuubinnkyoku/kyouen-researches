#!/usr/bin/env python3
"""Probe: next columns of the 10 seed chains + k=19 column classes n<=113."""
from math import isqrt

def unit_of(s):
    """minimal (t,u): t^2 - s u^2 = 1 (fundamental unit of x^2 - s y^2 = 1)."""
    # continued fraction of sqrt(s)
    a0 = isqrt(s)
    if a0 * a0 == s:
        return None
    m, d, a = 0, 1, a0
    P = [a0]
    period = 0
    # track convergents until Pell x^2 - s y^2 = 1
    h1, h2 = 1, a0   # h_{-1}=1, h_0=a0
    k1, k2 = 0, 1    # k_{-1}=0, k_0=1
    while True:
        m = d * a - m
        d = (s - m * m) // d
        a = (a0 + m) // d
        period += 1
        h1, h2 = h2, a * h2 + h1
        k1, k2 = k2, a * k2 + k1
        if h2 * h2 - s * k2 * k2 == 1:
            return (h2, k2)

CHAINS = {
    5:  (1,  [(1,1),(19,17),(341,305),(6119,5473),(109801,98209)]),
    13: (3,  [(9,5),(11691,6485)]),
    29: (5,  [(35,13)]),
    53: (7,  [(91,25)]),
    85: (9,  [(189,41)]),
    173:(13, [(559,85)]),
    229:(15, [(855,113)]),
    293:(17, [(1241,145)]),
    365:(19, [(1729,181)]),
    445:(21, [(2331,221)]),
}

print("=== next columns (j+1) ===")
for s, (t0, cols) in sorted(CHAINS.items()):
    T, U = unit_of(s)
    k_last, a_last = cols[-1]
    x, y = 2 * k_last, a_last
    xn = x * T + y * U * s
    yn = x * U + y * T
    kn, an = xn // 2, yn
    ok = (xn % 2 == 0) and (4 * kn * kn + 1 == s * an * an) and an % 2 == 1
    print(f"s={s:4d} t0={t0:3d} unit=({T},{U}) last k={k_last} -> next k={kn} a={an} verify={ok}")

print()
print("=== k=19 column: classes n=93..113 (odd, 3!|n) ===")
def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def lucas(n):
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a

for n in range(93, 114, 2):
    if n % 3 == 0:
        print(f"n={n}: 3|n -> F even, skipped")
        continue
    F = fib(n); L = lucas(n)
    m = 85 * F
    w = L
    print(f"n={n}: m=85*F({n})={m} (~{len(str(m))} digits) w=L({n})={w} 2w={2*w}")
