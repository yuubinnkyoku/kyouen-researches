"""Extended gap-scan verification of the empirical singular series
c_h = kappa(v2(h)) * sigma_-1^odd(h) for h = 33..64 at x = 10^6.

kappa(v) = 1/2 (v=0), 1 - 3/2^(v+1) (v >= 1); sigma_-1^odd = harmonic
sum over odd divisors. Complements supply_arithmetic.py (h = 1..32).
"""
import math

XG = 1000000
N = XG + 64
F = [0] * (N + 1)
for d in range(1, N + 1):
    if d % 4 == 1: c = 1
    elif d % 4 == 3: c = -1
    else: continue
    for m in range(d, N + 1, d):
        F[m] += c

def sigma_odd(h):
    return sum(1.0 / d for d in range(1, h + 1) if h % d == 0 and d % 2 == 1)

def kappa(v):
    return 0.5 if v == 0 else 1 - 3.0 / 2 ** (v + 1)

def v2(h):
    v = 0
    while h % 2 == 0:
        h //= 2
        v += 1
    return v

print("h  measured  predicted  diff")
worst = 0
for h in range(33, 65):
    s = 0
    for n in range(1, XG + 1):
        if F[n] and F[n + h]:
            s += F[n] * F[n + h]
    meas = s / XG
    pred = kappa(v2(h)) * sigma_odd(h)
    d = abs(meas - pred)
    worst = max(worst, d)
    print(f"{h:2d}  {meas:.4f}   {pred:.4f}    {d:.4f}")
print("worst |diff| =", round(worst, 5))
