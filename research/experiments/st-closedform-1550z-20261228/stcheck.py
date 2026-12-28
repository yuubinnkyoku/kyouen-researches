#!/usr/bin/env python3
"""stcheck.py - closed form of the single-token family H(m+d, (m), z) (Theorem ST).

Family (m >= 1, n = m+d >= 1, z >= 0):
  MAIN  (d >= 1):  ST(m,d,z) = H(m+d, (m), z)
  OVER  (d <= 0):  SG(n,z)   = H(n, (m), z)  (independent of m >= n; n = m+d)

Closed forms:
  MAIN: b = m mod 2; P(z) = { d : 1 <= d <= z-1, d == z-1 (mod 2) }
    m < z   : b
    m == z  : 2 if d in P(z) else b
    m > z   : (1 XOR b) if d in P(z) else b
  OVER: n >= 1
    z <= n-1 : (n+z) mod 2
    z >= n   : 2 if n odd else 0

Checks A (DP agreement), A2 (random), B (proof kernel: closed-vs-closed
recurrence identity on a feature cover), C (coverage), D (tamper).
"""
import sys
import random
from functools import lru_cache
sys.setrecursionlimit(3000000)

# ---------- raw engine (mirror of pinned engine.js, no shortcuts) ----------
@lru_cache(maxsize=None)
def H(R, X, z):
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i+1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- closed forms ----------
def inP(d, z):
    return 1 <= d <= z - 1 and (d - (z - 1)) % 2 == 0

def cf_ST(m, d, z, tamper=None):
    b = m % 2
    if m < z:
        v = b
    elif m == z:
        v = 2 if inP(d, z) else b
    else:
        v = (1 ^ b) if inP(d, z) else b
    if tamper:
        v = tamper(m, d, z, v)
    return v

def cf_SG(n, z, tamper=None):
    if z <= n - 1:
        v = (n + z) % 2
    else:
        v = 2 if n % 2 == 1 else 0
    if tamper:
        v = tamper(None, n, z, v)
    return v

def cf_full(m, d, z, tamper=None):
    if d >= 1:
        return cf_ST(m, d, z, tamper)
    return cf_SG(m + d, z, tamper)

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- recurrences ----------
def rec_main_children(m, d, z, cf):
    opts = set()
    # A-child (m >= 2): (m-1, d, z); m == 1: token is 1 -> B-child: empty stock -> 0
    if m >= 2:
        opts.add(cf(m - 1, d, z))
    else:
        opts.add(0)
    if z >= 1:
        if d >= 2:
            opts.add(1 ^ cf(m, d - 1, z - 1))
        else:
            opts.add(1 ^ cf_SG(m, z - 1))
    return opts

def rec_over_children(n, z, cf_over_):
    opts = set()
    # A-child: (n-1, z) for n >= 2; n == 1: B-child: empty -> 0
    if n >= 2:
        opts.add(cf_over_(n - 1, z))
    else:
        opts.add(0)
    if z >= 1:
        opts.add(1 ^ cf_over_(n - 1, z - 1))
    return opts

# ---------- features ----------
def mpos(m, z):
    if m <= z - 2:
        return 0
    if m == z - 1:
        return 1
    if m == z:
        return 2
    if m == z + 1:
        return 3
    return 4

def feature_main(m, d, z):
    return (mpos(m, z), inP(d, z), m == 1, d == 1, z == 0, m % 2, z % 2)

def zpos_over(z, n):
    if z <= n - 2:
        return 0
    if z == n - 1:
        return 1
    return 2

def feature_over(n, z):
    return (n % 2, zpos_over(z, n), n == 1, z == 0)

# ---------- checks ----------
def check_A():
    bad = 0
    tot = 0
    for m in range(1, 41):
        for d in range(1, 41):
            for z in range(0, 13):
                tot += 1
                if cf_ST(m, d, z) != H(m + d, (m,), z):
                    bad += 1
    for m in range(1, 41):
        for d in range(1 - m, 1):
            for z in range(0, 13):
                tot += 1
                if cf_SG(m + d, z) != H(m + d, (m,), z):
                    bad += 1
    # R-determination of the overstocked value
    indep_bad = 0
    for n in range(1, 17):
        for z in range(0, 13):
            vals = set(H(n, (m,), z) for m in range(n, n + 4))
            if len(vals) != 1:
                indep_bad += 1
    print("CHECK A (closed vs DP): %d cells, %d mismatches; R-independence bad=%d"
          % (tot, bad, indep_bad))
    return bad == 0 and indep_bad == 0

def check_A2():
    rng = random.Random(20261228)
    bad = 0
    for _ in range(4000):
        m = rng.randint(1, 100)
        d = rng.randint(1 - m, 160)
        z = rng.randint(0, 40)
        if m + d < 1:
            continue
        if cf_full(m, d, z) != H(m + d, (m,), z):
            bad += 1
            if bad <= 10:
                print("  A2 MISMATCH m=%d d=%d z=%d" % (m, d, z))
    print("CHECK A2 (random, m<=100, d in [1-m,160], z<=40): %d mismatches" % bad)
    return bad == 0

def check_B():
    bad = 0
    tot = 0
    feats = set()
    for m in range(1, 61):
        for d in range(1, 61):
            for z in range(0, 13):
                tot += 1
                feats.add(feature_main(m, d, z))
                v = cf_ST(m, d, z)
                mv = mex(rec_main_children(m, d, z, lambda a, b, c: cf_full(a, b, c)))
                if v != mv:
                    bad += 1
                    if bad <= 10:
                        print("  B MAIN MISMATCH m=%d d=%d z=%d cf=%d mex=%d" % (m, d, z, v, mv))
    for n in range(1, 61):
        for z in range(0, 25):
            tot += 1
            feats.add(feature_over(n, z))
            v = cf_SG(n, z)
            mv = mex(rec_over_children(n, z, cf_SG))
            if v != mv:
                bad += 1
                if bad <= 10:
                    print("  B OVER MISMATCH n=%d z=%d cf=%d mex=%d" % (n, z, v, mv))
    print("CHECK B (recurrence identity, proof kernel): %d cells, %d mismatches; "
          "%d distinct features seen" % (tot, bad, len(feats)))
    return bad == 0, feats

def check_C(feats):
    missing = set()
    for z in list(range(0, 13)) + [17, 23, 31, 40]:
        for m in range(1, 200):
            for d in range(1, 200):
                f = feature_main(m, d, z)
                if f not in feats:
                    missing.add(("main", f))
    for n in range(1, 200):
        for z in range(0, 100):
            f = feature_over(n, z)
            if f not in feats:
                missing.add(("over", f))
    print("CHECK C (feature coverage): %d probe features missing from verified range"
          % len(missing))
    for f in sorted(missing)[:10]:
        print("   missing:", f)
    return len(missing) == 0

def check_D():
    def t1(m, d, z, v):
        return (v + 1) % 3 if (m == 6 and d == 3 and z == 4) else v
    found = False
    for m in range(1, 61):
        for d in range(1, 61):
            for z in range(0, 13):
                v = cf_ST(m, d, z, t1)
                mv = mex(rec_main_children(m, d, z, lambda a, b, c: cf_full(a, b, c, t1)))
                if v != mv:
                    found = True
    print("CHECK D (tamper detection): %s" % ("OK (perturbation detected)" if found else "FAILED"))
    return found

def main():
    okA = check_A() and check_A2()
    okB, feats = check_B()
    okC = check_C(feats)
    okD = check_D()
    print()
    if okA and okB and okC and okD:
        print("ALL CHECKS PASS: the single-token family is closed-form "
              "(Theorem ST), proof kernel verified on a complete feature cover.")
        return 0
    print("SOME CHECK FAILED")
    return 1

if __name__ == "__main__":
    sys.exit(main())
