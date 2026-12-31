"""Verify the top-coefficient closed form against the constructor (K8310 VSTAR-A
cross-check route) and the finite-difference identity, then compute the exact
transverse saturation thresholds a*(v).

Checks (all exact integer arithmetic):
  V1: pval(TP_a[DEG], v) == A_a(v) := 2v^3(v+1)^(a-4) - (v+1)^(a-1) - v^(a-1)
      for a=6..130, v=2..8 (875 points). [K8310 closed form, independent re-derivation
      from the constructor's factor structure: only t2, t4, t6 have x-degree DEG=a+1.]
  V2: dNum(4,v,DEG) == DEG! * pval(TP_a[DEG], v) (875 points). [top FD identity]
  V3: v=2,3: A_a(v) < 0 for all a=6..130 (window instance of K8310's universal proof).
  V4: exact thresholds a*(v) = min{a>=6 : v^(a-1) < D(v)(v+1)^(a-4)},
      D(v) = 2v^3-(v+1)^3, for v=4..24 (integer comparison; matches K8310's
      v_A(a) table transversely: v_A(a) <= v <==> a >= a*(v)).

Output: thresholds.json + stdout log. Standard library only. Deterministic.
"""
import json, time
from math import factorial

def vadd(a, b):
    n = max(len(a), len(b))
    r = [0] * n
    for i in range(n):
        r[i] = (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
    return r

def vmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def vscale(a, c):
    return [c * x for x in a]

def build_NumL_a(a):
    def lin(c1, c0, j):
        return [[-j], [c1, c0]]
    def NL(j):
        return lin(1, 1, j)
    def TV(i):
        return lin(0, 1, i)
    T1 = [[0], [1]]
    Tm1 = [[-1], [1]]
    Tma = [[-a], [1]]
    def prod(factors):
        r = [[1]]
        for f in factors:
            new = [[0]] * (len(r) + len(f) - 1)
            for i in range(len(new)):
                new[i] = [0]
            for i, x in enumerate(r):
                for jj, y in enumerate(f):
                    new[i + jj] = vadd(new[i + jj], vmul(x, y))
            r = new
        return r
    t1 = prod([NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 4)])
    t2 = prod([Tm1, T1] + [NL(j) for j in range(4, a)] + [TV(i) for i in range(0, 3)])
    t3 = prod([TV(0)] + [NL(j) for j in range(1, a)])
    t4 = prod([Tma, T1] + [NL(j) for j in range(1, a)])
    t5 = prod([TV(a - 1)] + [TV(i) for i in range(0, a - 1)])
    t6 = prod([Tm1, T1] + [TV(i) for i in range(0, a - 1)])
    def tadd(p, q):
        n = max(len(p), len(q))
        r = []
        for i in range(n):
            r.append(vadd(p[i] if i < len(p) else [0], q[i] if i < len(q) else [0]))
        return r
    def tscale(p, c):
        return [vscale(x, c) for x in p]
    num = tadd(tadd(tscale(t1, 4), tscale(t2, 2)),
               tadd(tadd(tscale(t3, -2), tscale(t4, -1)),
                    tadd(tscale(t5, -2), tscale(t6, -1))))
    while len(num) > 1 and all(x == 0 for x in num[-1]):
        num.pop()
    return num

def pval(cs, x):
    r = 0
    for c in reversed(cs):
        r = r * x + c
    return r

MAXK = 133
PASCAL = [[1]]
for n in range(1, MAXK + 1):
    PASCAL.append([1] + [PASCAL[n-1][j] + PASCAL[n-1][j+1] for j in range(n-1)] + [1])

def A_formula(a, v):
    return 2 * v**3 * (v+1)**(a-4) - (v+1)**(a-1) - v**(a-1)

t0 = time.time()
mismatches = 0
fd_checks = 0
neg23 = 0
for a in range(6, 131):
    TP = build_NumL_a(a)
    DEG = len(TP) - 1
    assert DEG == a + 1, (a, DEG)
    top_poly = TP[DEG]
    for v in range(2, 9):
        csv_top = pval(top_poly, v)
        cf = A_formula(a, v)
        if csv_top != cf:
            mismatches += 1
            print(f"V1 MISMATCH a={a} v={v}: constructor={csv_top} formula={cf}")
        csv = [pval(TP[k], v) for k in range(DEG + 1)]
        def Num(t):
            r = 0
            for k in range(DEG, -1, -1):
                r = r * t + csv[k]
            return r
        vals = [Num(4 + j) for j in range(DEG + 2)]
        s = 0
        for j in range(DEG + 1):
            term = PASCAL[DEG][j] * vals[j]
            s += term if (DEG - j) % 2 == 0 else -term
        if s != factorial(DEG) * csv_top:
            mismatches += 1
            print(f"V2 FD-IDENTITY FAIL a={a} v={v}")
        else:
            fd_checks += 1
        if v in (2, 3) and csv_top >= 0:
            neg23 += 1
            print(f"V3 FAIL v={v} a={a}: top coeff NOT negative: {csv_top}")
    if a % 25 == 0:
        print(f"a={a} done ({time.time()-t0:.1f}s)", flush=True)

print(f"\nV1 closed-form check: a=6..130 x v=2..8 = {125*7} points, mismatches={mismatches}")
print(f"V2 FD identity dNum(DEG)=DEG!*csv[DEG]: {fd_checks} exact integer checks, all pass={mismatches==0}")
print(f"V3 v=2,3 top-coeff negatives in window: violations={neg23}")

print("\n=== V4 exact thresholds a*(v) (integer arithmetic) ===")
tab = {}
for v in range(4, 25):
    D = 2 * v**3 - (v+1)**3
    assert D > 0
    a_star = None
    for a in range(6, 200):
        if v**(a-1) < D * (v+1)**(a-4):
            a_star = a
            break
    tab[v] = a_star
    print(f"v={v:2d}: D={D:8d} a*={a_star}")
with open("output/thresholds.json", "w") as f:
    json.dump({"a_star": tab,
               "note": "a*(v) = min{a>=6: v^(a-1) < D(v)(v+1)^(a-4)}, D(v)=2v^3-(v+1)^3; "
                       "equivalently A_a(v)>0; transverse of K8310 v_A(a) table"}, f)
print(f"\ntime={time.time()-t0:.1f}s")
print("ALL CHECKS PASS" if (mismatches == 0 and neg23 == 0) else "FAILURES PRESENT")
