import math, json
L = 20000
def f(n):
    s = 0
    for d in range(1, int(math.isqrt(n)) + 1):
        if n % d == 0:
            for dd in (d, n // d):
                if dd % 4 == 1: s += 1
                elif dd % 4 == 3: s -= 1
    return s
# precompute f via sieve-like: f(n) = r2(n)/4; use divisor loop over d: add chi4(d) to all multiples
F = [0] * (L * 2 + 8)
for d in range(1, L * 2 + 8):
    if d % 4 == 1: c = 1
    elif d % 4 == 3: c = -1
    else: continue
    for mult in range(d, L * 2 + 8, d):
        F[mult] += c
mismatch = 0; parity_viol = 0; total = 0
perV = {}
for V in range(1, L + 1):
    n = 2 * V * V - 8
    if n < 1: continue
    if V % 4 == 0:
        # count solutions to confirm impossibility
        cnt = 0
        for W in range(1, math.isqrt(n) + 1):
            U2 = n - W * W
            U = math.isqrt(U2)
            if U >= 1 and U * U == U2: cnt += 1
        if cnt: parity_viol += cnt
        continue
    cnt = 0
    for W in range(1, math.isqrt(n) + 1):
        U2 = n - W * W
        U = math.isqrt(U2)
        if U >= 1 and U * U == U2: cnt += 1
    total += cnt
    if V % 2 == 0:
        a = (V - 2) // 4
        # P(a) = f(a)f(a+1) - I[a(a+1)/2 square]
        sq = math.isqrt(a * (a + 1) // 2)
        corr = 1 if sq * sq == a * (a + 1) // 2 else 0
        pred = F[a] * F[a + 1] - corr
    else:
        pred = F[V - 2] * F[V + 2]
    if pred != cnt: mismatch += 1
print(json.dumps({"L": L, "brute_solutions": total, "mismatches": mismatch, "parity_violations_V0mod4": parity_viol}))
