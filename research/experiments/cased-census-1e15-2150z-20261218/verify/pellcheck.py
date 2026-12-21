#!/usr/bin/env python3
"""Independent Pell-solver verification for the 1e15 census.

The census enumerates:
  - k-columns via pellM1(s, ymax): all (x, y), x = 2k, with x^2 - s y^2 = -1, y <= ymax
    (used by famBScan on the w-column's squarefree part s),
  - w-columns via pellM4(s, emax): all (x, y), x = w, y = e, x,y odd, with
    x^2 - s y^2 = -4, y <= emax (used by famAScan on the k-column's s).

Checks (all exact integer arithmetic):
  A. JS vs independent Python CF implementation, solution-list equality:
       pellM1 on every distinct famB s (3336) at ymax = 1e6,
       pellM4 on every distinct famA s (39) at ymax = 1e6.
     Completeness of CF enumeration is a theorem: solutions of x^2 - s y^2 = N
     with |N| < sqrt(s) are convergents of sqrt(s) (|N|=1 always; |N|=4 for
     s >= 17). s = 5, 13 are handled by the closed form below.
  B. Closed form for s = 5, 13 (provably complete, unit-group theorem):
       s=5:  solutions = (L_n, F_n) for odd n with 3 !| n (Lucas/Fibonacci);
       s=13: solutions = (x_n, y_n) from eps^n = (3+sqrt(13))/2, n odd,
             via exact integer recurrence in the basis {1, omega}, omega=(1+sqrt(13))/2.
     Cross-checked against JS pellM4 at ymax = 1e8.
  C. Brute scan (direct search, no CF): for a sample of s values, all y <= 2e5:
       x^2 = s y^2 - 4 (odd-odd) and x^2 = s y^2 - 1, compared with the
       Python and JS solver outputs restricted to the same domain.
"""
import json, subprocess, sys, random
from math import isqrt

V = "/home/user/work/cased-1e15/verify"

def js(mode, s, ymax):
    out = subprocess.run(["node", V + "/jsbridge.js", mode, str(s), str(ymax)],
                          capture_output=True, text=True, check=True)
    return [[int(a), int(b)] for a, b in json.loads(out.stdout)]

def js_many(mode, slist, ymax):
    out = subprocess.run(["node", V + "/jsbridge.js", mode + "many", ",".join(map(str, slist)), str(ymax)],
                         capture_output=True, text=True, check=True)
    d = json.loads(out.stdout)
    return {int(k): [[int(a), int(b)] for a, b in v] for k, v in d.items()}

# ---------------- independent Python CF ----------------
def py_pellM1(s, ymax):
    """All (x, y): x^2 - s y^2 = -1, y <= ymax, via CF convergents of sqrt(s)."""
    if isqrt(s) ** 2 == s:
        return []
    a0 = isqrt(s)
    sols = []
    m, d, a = 0, 1, a0
    pp, p, qp, q = 1, a0, 0, 1  # convergents p/q
    if p * p - s * q * q == -1:
        sols.append((p, q))
    while q <= ymax:
        m = d * a - m
        d = (s - m * m) // d
        a = (a0 + m) // d
        p, pp = a * p + pp, p
        q, qp = a * q + qp, q
        if q > ymax:
            break
        if p * p - s * q * q == -1:
            sols.append((p, q))
    return [tuple(t) for t in sols]

def py_pellM4_cf(s, ymax):
    """All (x, y) odd: x^2 - s y^2 = -4, y <= ymax, via CF (valid s >= 17)."""
    a0 = isqrt(s)
    sols = []
    if a0 * a0 - s == -4 and a0 % 2 == 1:
        sols.append((a0, 1))
    m, d, a = 0, 1, a0
    pp, p, qp, q = 1, a0, 0, 1
    while q <= ymax:
        m = d * a - m
        d = (s - m * m) // d
        a = (a0 + m) // d
        p, pp = a * p + pp, p
        q, qp = a * q + qp, q
        if q > ymax:
            break
        if p * p - s * q * q == -4 and p % 2 == 1 and q % 2 == 1:
            sols.append((p, q))
    return [tuple(t) for t in sols]

# ---------------- closed forms for s = 5, 13 ----------------
def py_pellM4_s5(ymax):
    """(L_n, F_n), n odd, 3 !| n, F_n <= ymax (unit group of Q(sqrt(5)):
    O_K^x = {+-eps^Z}, eps = (1+sqrt5)/2 fundamental, N(eps) = -1, so all
    solutions of x^2-5y^2=-4 are (L_n, F_n), n odd; odd-odd iff 3 !| n)."""
    sols = []
    Ln, Fn = 1, 1  # n = 1
    n = 1
    while Fn <= ymax:
        if n % 2 == 1 and n % 3 != 0:
            sols.append((Ln, Fn))
        # multiply by eps: (L+F sqrt5)/2 * (1+sqrt5)/2 = ((L+5F)+(L+F) sqrt5)/4
        Ln, Fn = (Ln + 5 * Fn) // 2, (Ln + Fn) // 2
        n += 1
    return [tuple(t) for t in sols]

def py_pellM4_s13(ymax):
    """eps^n, eps = (3+sqrt(13))/2 = 1 + omega, omega = (1+sqrt(13))/2.
    eps^n = A + B omega (exact integers); x = 2A + B, y = B; n odd, x,y odd.
    Complete: O_K^x = {+-eps^k} (eps fundamental), so norm-(-1) elements are
    exactly +-eps^(odd), i.e. all (x,y) with x^2-13y^2=-4 are (2A+B, B)."""
    sols = []
    A, B = 1, 0  # eps^0 = 1
    n = 0
    while True:
        if n % 2 == 1:
            x, y = 2 * A + B, B
            if y > ymax:
                break
            if x % 2 == 1 and y % 2 == 1 and x * x - 13 * y * y == -4:
                sols.append((x, y))
        # multiply by eps = 1 + omega; omega^2 = 3 + omega
        A, B = A + 3 * B, A + 2 * B
        n += 1
    return [tuple(t) for t in sols]

def py_pellM4(s, ymax):
    if s == 5:
        return py_pellM4_s5(ymax)
    if s == 13:
        return py_pellM4_s13(ymax)
    return py_pellM4_cf(s, ymax)

# ---------------- brute scans ----------------
def brute_m1(s, ymax):
    out = []
    for y in range(1, ymax + 1):
        x2 = s * y * y - 1
        x = isqrt(x2)
        if x * x == x2:
            out.append((x, y))
    return out

def brute_m4(s, ymax):
    out = []
    for y in range(1, ymax + 1, 2):
        x2 = s * y * y - 4
        x = isqrt(x2)
        if x * x == x2 and x % 2 == 1:
            out.append((x, y))
    return out

def main():
    sv = json.load(open(V + "/svalues.json"))
    sB, sA = sv["sB"], sv["sA"]
    fails = 0

    # A1: pellM1 JS vs Python on all famB s at ymax=1e6 (batched)
    print(f"A1: pellM1 JS vs py on {len(sB)} famB s values, ymax=1e6 ...", flush=True)
    Y = 10**6
    BATCH = 200
    for i in range(0, len(sB), BATCH):
        batch = sB[i:i + BATCH]
        jsd = js_many("m1", batch, Y)
        for s in batch:
            pj = sorted(map(tuple, jsd[s]))
            pp = sorted(py_pellM1(s, Y))
            if pj != pp:
                print(f"  FAIL m1 s={s}: js={pj[:5]} py={pp[:5]}")
                fails += 1
        print(f"  ... {min(i + BATCH, len(sB))}/{len(sB)}", flush=True)

    # A2: pellM4 JS vs Python on all famA s at ymax=1e6
    print(f"A2: pellM4 JS vs py on {len(sA)} famA s values, ymax=1e6 ...", flush=True)
    for s in sA:
        pj = sorted(map(tuple, js("m4", s, Y)))
        pp = sorted(py_pellM4(s, Y))
        if pj != pp:
            print(f"  FAIL m4 s={s}: js={pj[:5]} py={pp[:5]}")
            fails += 1

    # B: closed form vs JS at ymax=1e8 for s=5,13
    print("B: closed form vs JS pellM4 at ymax=1e8 (s=5,13) ...", flush=True)
    for s in (5, 13):
        pj = sorted(map(tuple, js("m4", s, 10**8)))
        pp = sorted(py_pellM4(s, 10**8))
        if pj != pp:
            print(f"  FAIL closed s={s}: js n={len(pj)} py n={len(pp)} first-diff...")
            fails += 1
        else:
            print(f"  s={s}: {len(pj)} solutions, identical")

    # C: brute scans on a sample
    rng = random.Random(20261218)
    sample = sorted(set(sA) | {5, 13} | set(rng.sample(sB, 50)))
    print(f"C: brute scans (y<=2e5) on {len(sample)} s values ...", flush=True)
    for s in sample:
        bm1 = sorted(brute_m1(s, 200000))
        bm4 = sorted(brute_m4(s, 200000))
        jm1 = sorted(t for t in map(tuple, js("m1", s, 200000)))
        jm4 = sorted(t for t in map(tuple, js("m4", s, 200000)))
        pm1 = sorted(py_pellM1(s, 200000))
        pm4 = sorted(py_pellM4(s, 200000))
        if bm1 != jm1 or bm1 != pm1:
            print(f"  FAIL brute m1 s={s}: brute={bm1[:4]} js={jm1[:4]} py={pm1[:4]}")
            fails += 1
        if bm4 != jm4 or bm4 != pm4:
            print(f"  FAIL brute m4 s={s}: brute={bm4[:4]} js={jm4[:4]} py={pm4[:4]}")
            fails += 1
    print(f"PELL CHECKS: fails={fails}")
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
