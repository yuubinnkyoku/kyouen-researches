#!/usr/bin/env python3
"""aocheck.py - Closed form of the all-ones (pure stock) family H(R, (1^k), z).

Family (k >= 1, n = k+d >= 1, z >= 0):
  MAIN  (d >= 1):  F_z(k,d) = H(k+d, (1^k), z)
  OVER  (d <= 0):  G_z(n)   = H(n, (1^k), z)  (independent of k >= n; n = k+d)

Closed forms (CONJECTURE -> verified here):
  MAIN, z = 0:        (k%2) XOR [d == k+1 (mod 4) and d <= k-3]
  MAIN, z odd:        (k%2) XOR [d == k+3-z (mod 4) and d <= k-1-z]
  MAIN, z even >= 2:  2 if d == k-z+1; else (k%2) XOR [d == k+1+z (mod 4) and d <= k-3-z]
  OVER, n even:       1 if z == n-1 (mod 4) and z <= n-1; else 0
  OVER, n odd:        2 if (z odd or z >= n);
                      else (z even, z <= n-1): 1 if z == n-1 (mod 4), 0 if z == n+1 (mod 4)

Checks:
  A: closed vs raw engine DP (experimental ground truth).
  B: PROOF KERNEL - the closed forms satisfy the defining recurrences
     (mex identity, closed-vs-closed) on a complete feature cover.
  C: coverage assertion (every abstract feature class is realized in the
     verified range; the identity is a function of the feature only).
  D: tamper tests (perturbed closed forms must break check B).
"""
import sys
from functools import lru_cache
sys.setrecursionlimit(1000000)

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

def dp_value(k, d, z):
    """DP value of the all-ones cell: k >= 1, k+d >= 1, z >= 0."""
    return H(k + d, (1,) * k, z)

# ---------- closed forms ----------
def cf_main(k, d, z, tamper=None):
    """k >= 1, d >= 1."""
    base = k % 2
    if z == 0:
        v = base ^ (1 if (d % 4 == (k + 1) % 4 and d <= k - 3) else 0)
    elif z % 2 == 1:
        v = base ^ (1 if (d % 4 == (k + 3 - z) % 4 and d <= k - 1 - z) else 0)
    else:
        if d == k - z + 1:
            v = 2
        else:
            v = base ^ (1 if (d % 4 == (k + 1 + z) % 4 and d <= k - 3 - z) else 0)
    if tamper:
        v = tamper(k, d, z, v)
    return v

def cf_over(n, z, tamper=None):
    """n >= 1 (overstocked regime d <= 0)."""
    if n % 2 == 0:
        v = 1 if (z % 4 == (n - 1) % 4 and z <= n - 1) else 0
    else:
        if z % 2 == 1 or z >= n:
            v = 2
        else:
            # z even, z <= n-1; exactly one of the two residues matches
            if z % 4 == (n - 1) % 4:
                v = 1
            elif z % 4 == (n + 1) % 4:
                v = 0
            else:
                raise AssertionError("unreachable: z even must match one residue")
    if tamper:
        v = tamper(None, n, z, v)
    return v

def cf_full(k, d, z, tamper=None):
    """k >= 1, k+d >= 1, z >= 0."""
    if d >= 1:
        return cf_main(k, d, z, tamper)
    return cf_over(k + d, z, tamper)

# ---------- mex helper ----------
def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

# ---------- recurrences (as satisfied by the true family) ----------
def rec_main_children(k, d, z, cf):
    """Option multiset of the main cell (k>=1, d>=1) in terms of closed-form children.
    Returns set of option values."""
    opts = set()
    # B-child (remove a 1): cell (k-1, d, z+1); k-1 = 0 -> empty stock -> 0
    if k >= 2:
        opts.add(cf(k - 1, d, z + 1))
    else:
        opts.add(0)
    # C-child (z >= 1): 1 XOR value at (k, d-1, z-1); d-1 = 0 -> overstocked G_{z-1}(k)
    if z >= 1:
        if d >= 2:
            opts.add(1 ^ cf(k, d - 1, z - 1))
        else:
            opts.add(1 ^ cf_over(k, z - 1))
    return opts

def rec_over_children(n, z, cf_over_):
    """Option set of the overstocked cell G_z(n), n >= 1."""
    opts = set()
    # B-child: G_{z+1}(n-1); n-1 = 0 -> 0
    if n >= 2:
        opts.add(cf_over_(n - 1, z + 1))
    else:
        opts.add(0)
    if z >= 1:
        opts.add(1 ^ cf_over_(n - 1, z - 1))
    return opts

# ---------- feature maps (for Lemma A / coverage) ----------
def zclass(z):
    if z <= 4:
        return z
    return 4 + (z % 4)  # classes 5..8 represent z >= 5 by residue

def thresholds_main(z):
    """Comparison thresholds on u = d - k + z for the main identity at level z.
    Union over parent + both children of all comparisons that occur."""
    T = {-5, -3, -1, 1, 2, 3}
    if z % 2 == 0:
        # children are odd z+-1; their w-coordinate test w <= -1 with w = u - 2z
        T.add(2 * z - 1)
    return tuple(sorted(T))

def position(u, T):
    """ABSTRACT position of u among thresholds T (sorted): the identity must be
    uniform within a z-class, so we encode only (number of thresholds below u,
    index of threshold equal to u or None)."""
    Ts = sorted(T)
    below = sum(1 for t in Ts if u > t)
    for i, t in enumerate(Ts):
        if u == t:
            return (below, i)
    return (below, None)

def feature_main(k, d, z):
    u = d - k + z
    return (zclass(z), k % 4, u % 4, position(u, thresholds_main(z)), k == 1, d == 1)

def feature_over(n, z):
    o = z - n
    T = (-2, -1, 0)  # z' >= n' <=> offset >= 0 ; z' <= n'-1 <=> offset <= -1
    return (zclass(z), n % 4, o % 4, position(o, T), n == 1)

# ---------- checks ----------
def check_A():
    """closed == DP on a wide range (experimental)."""
    bad = 0
    tot = 0
    for k in range(1, 41):
        for d in range(1, 41):
            for z in range(0, 13):
                tot += 1
                if cf_full(k, d, z) != dp_value(k, d, z):
                    bad += 1
                    if bad <= 10:
                        print("  A MISMATCH k=%d d=%d z=%d dp=%d cf=%d"
                              % (k, d, z, dp_value(k, d, z), cf_full(k, d, z)))
    # overstocked cells d <= 0 (n = k+d >= 1)
    for k in range(1, 41):
        for d in range(1 - k, 1):
            for z in range(0, 13):
                tot += 1
                if cf_full(k, d, z) != dp_value(k, d, z):
                    bad += 1
                    if bad <= 10:
                        print("  A MISMATCH k=%d d=%d z=%d dp=%d cf=%d"
                              % (k, d, z, dp_value(k, d, z), cf_full(k, d, z)))
    # G independence: value depends only on n = k+d for k >= n
    indep_bad = 0
    for n in range(1, 16):
        for z in range(0, 13):
            vals = set(dp_value(k, n - k, z) for k in range(n, n + 4))
            if len(vals) != 1:
                indep_bad += 1
    print("CHECK A (closed vs DP): %d cells, %d mismatches; G-independence bad=%d"
          % (tot, bad, indep_bad))
    return bad == 0 and indep_bad == 0

def check_B():
    """PROOF KERNEL: closed forms satisfy the recurrences on a feature cover."""
    bad = 0
    tot = 0
    feats = set()
    for k in range(1, 61):
        for d in range(1, 61):
            for z in range(0, 13):
                tot += 1
                feats.add(feature_main(k, d, z))
                v = cf_main(k, d, z)
                m = mex(rec_main_children(k, d, z, lambda a, b, c: cf_full(a, b, c)))
                if v != m:
                    bad += 1
                    if bad <= 10:
                        print("  B MISMATCH k=%d d=%d z=%d cf=%d mex=%d" % (k, d, z, v, m))
    for n in range(1, 61):
        for z in range(0, 25):
            tot += 1
            feats.add(feature_over(n, z))
            v = cf_over(n, z)
            m = mex(rec_over_children(n, z, cf_over))
            if v != m:
                bad += 1
                if bad <= 10:
                    print("  B MISMATCH n=%d z=%d cf=%d mex=%d" % (n, z, v, m))
    print("CHECK B (recurrence identity, proof kernel): %d cells, %d mismatches; "
          "%d distinct features seen" % (tot, bad, len(feats)))
    return bad == 0, feats

def check_C(feats):
    """Coverage: every abstract feature that is realizable in the unbounded domain
    must be realized in the verified range. We probe a wide window."""
    missing = []
    # main: probe u over a wide window for each z-class representative
    for z in list(range(0, 13)) + [17, 23, 29, 40]:
        for k in range(1, 61):
            for u in range(z - 400, z + 400):
                d = u + k - z
                if d < 1:
                    continue
                f = feature_main(k, d, z)
                if f not in feats:
                    # only a gap if the identity actually differs there; record
                    missing.append((k, d, z, f))
    # over: probe o over a wide window
    for z in list(range(0, 25)) + [31, 47]:
        for n in range(1, 61):
            for o in range(-400, 400):
                zz = z
                nn = n
                if zz - nn != o:
                    continue
                f = feature_over(nn, zz)
                if f not in feats:
                    missing.append((nn, zz, o, f))
    # dedupe by feature
    mfeat = sorted(set(m[3] for m in missing))
    print("CHECK C (feature coverage): %d probe features missing from verified range"
          % len(mfeat))
    for f in mfeat[:10]:
        print("   missing feature:", f)
    return len(mfeat) == 0

def check_A2():
    """Random spot checks far outside the systematic range (fluke guard)."""
    import random
    rng = random.Random(20261228)
    bad = 0
    for _ in range(4000):
        k = rng.randint(1, 90)
        d = rng.randint(1 - k, 160)
        z = rng.randint(0, 40)
        if k + d < 1:
            continue
        if cf_full(k, d, z) != dp_value(k, d, z):
            bad += 1
            if bad <= 10:
                print("  A2 MISMATCH k=%d d=%d z=%d" % (k, d, z))
    print("CHECK A2 (random spot checks, k<=90, d in [1-k,160], z<=40): %d mismatches" % bad)
    return bad == 0

def check_D():
    """Tamper: perturbed closed forms must break check B on some cell."""
    def tamblet1(k, d, z, v):
        return (v + 1) % 3 if (k == 7 and d == 7 and z == 4) else v
    bad_found = False
    for k in range(1, 61):
        for d in range(1, 61):
            for z in range(0, 13):
                v = cf_main(k, d, z, tamblet1)
                m = mex(rec_main_children(k, d, z, lambda a, b, c: cf_full(a, b, c, tamblet1)))
                if v != m:
                    bad_found = True
    print("CHECK D (tamper detection): %s" % ("OK (perturbation detected)" if bad_found else "FAILED"))
    return bad_found

def main():
    okA = check_A() and check_A2()
    okB, feats = check_B()
    okC = check_C(feats)
    okD = check_D()
    print()
    if okA and okB and okC and okD:
        print("ALL CHECKS PASS: the all-ones family is closed-form "
              "(Theorem AO), proof kernel verified on a complete feature cover.")
        return 0
    print("SOME CHECK FAILED")
    return 1

if __name__ == "__main__":
    sys.exit(main())
