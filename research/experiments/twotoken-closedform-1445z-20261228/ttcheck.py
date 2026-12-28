#!/usr/bin/env python3
"""ttcheck.py - verification suite for Theorem DT (two-token closed form).

CHECK B (proof kernel): the closed form satisfies the mex recursion at every
swept cell, with all child values taken from closed forms only
(single-token children use Theorem ST, K3643). Feature vectors are collected;
the identity is feature-determined (Lemma F, PROOF-DT.md), so kernel coverage
of all realizable feature vectors + CHECK C coverage probe = full proof.
CHECK C: wide probe finds no new feature vectors.
CHECK A/A2: closed form vs raw engine (independent).
CHECK D: tamper detection.
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

# ---------------- raw engine (mirror of pinned engine.js) ----------------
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

# ---------------- closed forms ----------------
def STv(m, d, z):
    """Single-token closed form (Theorem ST, K3643). m>=1, m+d>=1, z>=0."""
    b = m % 2
    if d <= 0:
        n = m + d
        if z <= n - 1: return (n + z) % 2
        return 2 if n % 2 == 1 else 0
    P = (1 <= d <= z - 1) and (d - (z - 1)) % 2 == 0
    if m < z: return b
    if m == z: return 2 if P else b
    return (1 ^ b) if P else b

def W(n, z, b):
    """Overstocked two-token: H(n,(a,b),z), any a>=b>=1, a+b>=n. (n,z,b) only."""
    k = min(z // 2, (n - 1) // 2)
    n2 = n - 2 * k; z2 = z - 2 * k
    if n2 == 1: return 1 if z2 == 0 else 2
    if n2 == 2: return z2 if z2 == 1 else 0
    if n2 % 2 == 1:
        m = (n2 - 1) // 2
        if b < m: return z2
        if b == m: return 2
        return 1 - z2
    m = n2 // 2
    if b < m: return 1 - z2
    return z2

def V(a, b, d, z):
    """Two-token closed form (Theorem DT). a>=b>=1, a+b+d>=1, z>=0."""
    if d >= 1:
        e = a - b; p = e % 2
        gen = p
        if d <= z and d % 2 == z % 2:
            if e == z + 1: gen = 2
            elif e > z + 1: gen = 1 - p
        elif d % 2 == (z + 1) % 2:
            t = z - 2 * d
            if e == t: gen = 2
            elif e < t: gen = 1 - p
        if a < z - d:
            s = a + b
            if s < z: return p
            if s == z:
                return 2 if d % 2 == (z + 1) % 2 else p
            return gen
        return gen
    return W(a + b + d, z, b)

def cf2(a, b, d, z):
    """Closed-form value of a two-token cell with R=a+b+d>=1."""
    return V(a, b, d, z)

# ---------------- kernel: option set from closed forms ----------------
def opts_cf(a, b, d, z):
    """Option multiset values at two-token cell (a,b,d,z), R>=1, closed forms only."""
    R = a + b + d
    o = []
    # A-child on token value a (and on b if b<a); dedup by token value
    # A on a (a>=2):
    if a >= 2:
        if a == b:
            ch = (a, a - 1)          # e=0 -> child (a, a-1)
        elif a - b == 1:
            ch = (b, b)              # e=1 -> child (b,b)
        else:
            ch = (a - 1, b)
        o.append(cf2(max(ch), min(ch), d, z))
    # A on b (b>=2, b<a): child (a, b-1)
    if b >= 2 and a != b:
        o.append(cf2(a, b - 1, d, z))
    # B on b==1: single token (a), z+1
    if b == 1:
        Rp = R - 1
        o.append(0 if Rp == 0 else STv(a, Rp - a, z + 1))
    # C
    if z >= 1:
        Rp = R - 1
        if d >= 2:
            o.append(1 ^ cf2(a, b, d - 1, z - 1))
        elif d == 1:
            o.append(1 ^ W(a + b, z - 1, b))   # child overstocked n=a+b
        else:
            o.append(1 if Rp == 0 else 1 ^ W(Rp, z - 1, b))
    return o

def mex(vals):
    s = set(vals); g = 0
    while g in s: g += 1
    return g

# ---------------- features ----------------
def buck(x, lo, hi):
    if x < lo: return 0
    if x > hi: return hi - lo + 2
    return x - lo + 1

def feats_main(a, b, d, z):
    e = a - b; s = a + b; t = z - 2 * d; q = z - d
    return (
      e % 2, (d - z) % 2,
      buck(d - z, 0, 0),          # dz 3
      buck(e - (z - 4), 0, 6),     # ez 9: e vs z-4..z+2
      buck(e - (t - 1), 0, 3),     # et 6: e vs t-1..t+2
      buck(t, -2, 3),              # t# 8
      buck(a - (q - 1), 0, 2),     # azd 5
      buck(b - (q - 1), 0, 2),     # bzd 5
      buck(s - (z - 1), 0, 3),     # sz 6
      buck(z - (s - 1), 0, 1),     # zs 4
      buck(a - z, 0, 1),            # azB 4
      z >= 1, b == 1, a >= 2, d == 1, e == 0, e == 1,
    )

def feats_ovs(a, b, n, z):
    """Overstocked identity features: cell (a,b) with R=n>=1, d=n-a-b<=0."""
    e = a - b
    return (
      n == 1, n % 2, z % 2,
      buck(e - (z - 4), 0, 6),     # ez 9
      buck(z - (n - 3), 0, 3),     # zn 5: z vs n-3..n
      buck(b, 1, 3),                # b# 4
      (0 if e == 0 else (1 if e == 1 else 2)),  # eclass
      z >= 1, b == 1, a >= 2,
    )

def check_identity_main(a, b, d, z):
    want = cf2(a, b, d, z)
    got = mex(opts_cf(a, b, d, z))
    return want, got

def check_identity_ovs(a, b, n, z):
    d = n - a - b
    assert d <= 0 and n >= 1
    want = cf2(a, b, d, z)
    got = mex(opts_cf(a, b, d, z))
    return want, got

def main():
    print("== CHECK B (proof kernel) ==")
    fmain = {}; bad = 0; nmain = 0
    Z1, D1, A1 = 36, 56, 48
    for z in range(0, Z1 + 1):
        for d in range(1, D1 + 1):
            for a in range(1, A1 + 1):
                for b in range(1, a + 1):
                    want, got = check_identity_main(a, b, d, z)
                    f = feats_main(a, b, d, z)
                    fmain[f] = fmain.get(f, 0) + 1
                    nmain += 1
                    if want != got:
                        bad += 1
                        if bad <= 10:
                            print("  MAIN MISMATCH", a, b, d, z, "want", want, "got", got)
    print(f"  main cells: {nmain}, distinct features: {len(fmain)}, mismatches: {bad}")
    fovs = {}; bad2 = 0; novs = 0
    N1, Z2, B1 = 40, 40, 14
    for n in range(1, N1 + 1):
        for z in range(0, Z2 + 1):
            for b in range(1, B1 + 1):
                for e in (0, 1, 2, 3, 4, 6, 9, 14):
                    a = b + e
                    if a + b < n:  # need d<=0 i.e. a+b>=n
                        continue
                    want, got = check_identity_ovs(a, b, n, z)
                    f = feats_ovs(a, b, n, z)
                    fovs[f] = fovs.get(f, 0) + 1
                    novs += 1
                    if want != got:
                        bad2 += 1
                        if bad2 <= 10:
                            print("  OVS MISMATCH", a, b, n, z, "want", want, "got", got)
    print(f"  ovs cells: {novs}, distinct features: {len(fovs)}, mismatches: {bad2}")

    print("== CHECK C (coverage probe) ==")
    newf = 0; bad3 = 0; nprobe = 0; newm = 0; newo = 0
    import random
    random.seed(12345)
    # wide structured probe
    for z in range(0, 72, 3):
        for d in range(1, 112, 3):
            for a in range(1, 140, 3):
                for b in range(1, a + 1, 3):
                    want, got = check_identity_main(a, b, d, z)
                    f = feats_main(a, b, d, z)
                    nprobe += 1
                    if f not in fmain: newf += 1; newm += 1
                    if want != got:
                        bad3 += 1
                        if bad3 <= 5: print("  PROBE MAIN MISMATCH", a, b, d, z, want, got)
    for n in range(1, 84, 4):
        for z in range(0, 84, 4):
            for b in range(1, 34, 2):
                for e in (0, 1, 2, 6, 13, 23):
                    a = b + e
                    if a + b < n: continue
                    want, got = check_identity_ovs(a, b, n, z)
                    f = feats_ovs(a, b, n, z)
                    nprobe += 1
                    if f not in fovs: newf += 1; newo += 1
                    if want != got:
                        bad3 += 1
                        if bad3 <= 5: print("  PROBE OVS MISMATCH", a, b, n, z, want, got)
    # random probe
    for _ in range(20000):
        b = random.randint(1, 150); a = b + random.randint(0, 150)
        z = random.randint(0, 120); d = random.randint(1, 220)
        want, got = check_identity_main(a, b, d, z)
        f = feats_main(a, b, d, z)
        nprobe += 1
        if f not in fmain: newf += 1; newm += 1
        if want != got:
            bad3 += 1
            if bad3 <= 5: print("  RANDMAIN MISMATCH", a, b, d, z, want, got)
    for _ in range(20000):
        b = random.randint(1, 90); e = random.randint(0, 90); a = b + e
        n = random.randint(1, 160); z = random.randint(0, 140)
        if a + b < n: continue
        want, got = check_identity_ovs(a, b, n, z)
        f = feats_ovs(a, b, n, z)
        nprobe += 1
        if f not in fovs: newf += 1; newo += 1
        if want != got:
            bad3 += 1
            if bad3 <= 5: print("  RANDOVS MISMATCH", a, b, n, z, want, got)
    print(f"  probe cells: {nprobe}, new feature vectors: {newf} (main {newm}, ovs {newo}), mismatches: {bad3}")

    print("== CHECK A (engine cross-check, closed form vs raw recursion) ==")
    bade = 0; neng = 0
    for z in range(0, 13):
        for d in range(-6, 18):
            for a in range(1, 13):
                for b in range(1, a + 1):
                    if a + b + d < 1: continue
                    v = H(a + b + d, (a, b), z)
                    c = V(a, b, d, z)
                    neng += 1
                    if v != c:
                        bade += 1
                        if bade <= 10: print("  ENG MISMATCH", a, b, d, z, v, c)
        H.cache_clear()
    print(f"  engine cells: {neng}, mismatches: {bade}")

    print("== CHECK D (tamper) ==")
    global W
    W0 = W
    def W_tampered(n, z, b):
        k = min(z // 2, (n - 1) // 2)
        n2 = n - 2 * k; z2 = z - 2 * k
        if n2 == 1: return 1 if z2 == 0 else 2
        if n2 == 2: return z2 if z2 == 1 else 0
        if n2 % 2 == 1:
            m = (n2 - 1) // 2
            if b < m: return z2
            if b == m: return 2
            return z2        # TAMPER: was 1-z2
        m = n2 // 2
        if b < m: return 1 - z2
        return z2
    W = W_tampered
    tam = 0
    for n in range(1, 20):
        for z in range(0, 20):
            for b in range(1, 6):
                for e in (0, 1, 2, 3):
                    a = b + e
                    if a + b < n: continue
                    want, got = check_identity_ovs(a, b, n, z)
                    if want != got: tam += 1
    print(f"  tamper detections (ovs kernel): {tam} (expect > 0)")
    W = W0
    # tamper main: flip corner s==z rule
    V0 = V
    def V_tampered(a, b, d, z):
        if d >= 1:
            e = a - b; p = e % 2
            gen = p
            if d <= z and d % 2 == z % 2:
                if e == z + 1: gen = 2
                elif e > z + 1: gen = 1 - p
            elif d % 2 == (z + 1) % 2:
                t = z - 2 * d
                if e == t: gen = 2
                elif e < t: gen = 1 - p
            if a < z - d:
                s = a + b
                if s < z: return p
                if s == z:
                    return p      # TAMPER: was 2-if-smallE
                return gen
            return gen
        return W(a + b + d, z, b)
    g = globals()
    g['V'] = V_tampered
    tam2 = 0
    for z in range(0, 14):
        for d in range(1, 20):
            for a in range(1, 14):
                for b in range(1, a + 1):
                    want, got = check_identity_main(a, b, d, z)
                    if want != got: tam2 += 1
    g['V'] = V0
    print(f"  tamper detections (main kernel): {tam2} (expect > 0)")

    ok = (bad == 0 and bad2 == 0 and newf == 0 and bad3 == 0 and bade == 0 and tam > 0 and tam2 > 0)
    print("RESULT:", "ALL PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
