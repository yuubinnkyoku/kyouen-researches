"""Theorem C check: budget-1 moment survivors must satisfy (N*(2k-5)|p)=1
for every odd prime p|D(k), p!=7, p∤N.  Plus QR-only kill-power measurement."""
from math import comb, gcd, isqrt

def D(k): return k*k - 5*k + 8
def A(k): return k*k*(k-3)*(k-3)//4 - (k-2)
def nb(k): return (comb(k,3) + k - 2)//2   # budget-1 boundary (k not 1 mod 4)

def factor(n):
    f = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p,0)+1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1: f[n] = f.get(n,0)+1
    return f

def legendre(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p-1)//2, p) == 1 else -1

survivors = [4, 8, 11, 12, 16, 19, 28, 56, 143, 1362, 2679, 7887, 22576, 25723, 25884, 34095, 2837612, 4616155]

print("=== Theorem C on the 18 known survivors (all must PASS) ===")
allpass = True
for k in survivors:
    n = nb(k)
    d = D(k)
    N = 2*n*(n+1)*(2*n+1)//3
    x = 2*k-5
    fac = factor(d)
    ok = True
    details = []
    for p, e in sorted(fac.items()):
        if p == 2 or p == 7: continue
        if N % p == 0:
            details.append(f"p={p}:p|N(no-obstr)")
            continue
        lr = legendre(N*x, p)
        details.append(f"p={p}:({'OK' if lr==1 else 'FAIL'})")
        if lr != 1: ok = False
    allpass &= ok
    oddstr = "*".join(f"{p}^{e}" if e>1 else f"{p}" for p,e in sorted(fac.items()) if p>2)
    print(f"k={k}: D={d} = 2^{fac.get(2,0)}*{oddstr}  QR: {'PASS' if ok else 'FAIL'}  [{' '.join(details)}]")
print("ALL SURVIVORS PASS THEOREM C:", allpass)

print()
print("=== QR-only kill power on k<=10^4 budget-1 boundary boards ===")
qr_killed = 0; qr_pass = 0; total = 0
qr_pass_list = []
for k in range(4, 10001):
    if k % 4 == 1: continue
    total += 1
    n = nb(k); d = D(k); N = 2*n*(n+1)*(2*n+1)//3; x = 2*k-5
    fac = factor(d)
    dead = False
    for p, e in fac.items():
        if p == 2 or p == 7: continue
        if N % p == 0: continue
        if legendre(N*x, p) == -1:
            dead = True; break
    if dead: qr_killed += 1
    else:
        qr_pass += 1
        qr_pass_list.append(k)
print(f"boards={total}  QR-killed={qr_killed}  QR-pass={qr_pass}")
print(f"known survivors (12) all in QR-pass: {all(k in qr_pass_list for k in [4,8,11,12,16,19,28,56,143,1362,2679,7887])}")
print("QR-pass list (k<=10^4):", qr_pass_list)
