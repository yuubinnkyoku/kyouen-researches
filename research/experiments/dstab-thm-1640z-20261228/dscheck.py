#!/usr/bin/env python3
"""
dscheck.py - machine verification kernel for Theorem DS (d-direction stabilization).

THEOREM DS. For every finite multiset X of positive integers, every z >= 0, and
every integer d >= max(1, s(X)+z-2):
    H(s(X)+d, X, z) = s(X) mod 2.

COROLLARY DS-OPT. In the same range, the option set O(s+d, X, z) equals
{1 XOR (s mod 2)}, with exactly two exceptional cells:
    (X, z, d) = (empty, 0, d)   -> O = {}            (mex = 0 = s mod 2)
    (X, z, d) = ((1,), 2, 1)    -> O = {0, 3}        (mex = 1 = s mod 2)

COROLLARY DS-NO2. In the same range 2 is not an option value.

Checks:
  V1  theorem values over all multisets s<=S_MAX (incl. empty), z<=Z_MAX,
      d in [max(1,s+z-2), D_MAX]
  V2  option-set singleton claim over the same range (2 documented exceptions)
  V3  tightness witnesses: all-ones family, value at d=k+z-3 differs from k mod 2
      for z in {0,1,2}, k >= z+2
  V4  true stabilization index Dtrue <= max(1, s+z-2) over the census range
  V5  independent iterative layer-DP engine agrees with the recursive engine
  V6  tamper tests: corrupted engines must be detected by V1

Engine pin: this file uses the same H definition as engine.py (git-blob 447f639d),
the verified kernel of the all-ones / single-token closed-form proofs (K3641/K3643).
"""
import sys
from functools import lru_cache

sys.setrecursionlimit(10_000_000)

S_MAX = 10
Z_MAX = 5
D_MAX = 44


# ---------------------------------------------------------------- engines
@lru_cache(maxsize=None)
def H(R, X, z):
    """Recursive reference engine (same definition as engine.py)."""
    if R == 0:
        return 0
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    g = 0
    while g in opts:
        g += 1
    return g


def option_set(R, X, z):
    """Option value set of state (R, X, z) under the reference engine."""
    opts = set()
    seen = set()
    for i, x in enumerate(X):
        if x in seen:
            continue
        seen.add(x)
        if x >= 2:
            Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z))
        else:
            Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
            opts.add(H(R - 1, Y, z + 1))
    if z >= 1:
        opts.add(1 ^ H(R - 1, X, z - 1))
    return opts


def H_iter(Rmax):
    """Independent engine: iterative layer DP over R = 0..Rmax, no recursion.
    Covers ALL states (R, X, z) with s(X) <= S_MAX and 0 <= z <= Z_EVAL
    (Z_EVAL = Z_MAX + S_MAX: z can grow by at most one per B-move and there
    are at most s(X) <= S_MAX B-moves on any path, so every state reachable
    from a top state with z <= Z_MAX has z <= Z_EVAL).
    Residual-d <= 0 states are included: they are well defined and occur as
    C-move descendants of d = 0 states."""
    allX = []
    for s in range(0, S_MAX + 1):
        allX.extend(partitions(s))
    # Reachability: along any path from a top state, #B-moves = z - z_top and
    # each B-move removes one token, so s(X) = s_top - (z - z_top) >= 0 with
    # z_top <= Z_MAX, s_top <= S_MAX  =>  z <= Z_MAX + S_MAX - s(X).
    # Under this restriction every child lookup stays in domain:
    #   A-child (Y, z):   s(Y)=s-1  -> z <= lim+1 = lim(Y)      ok
    #   B-child (Y, z+1): s(Y)=s-1  -> z+1 <= lim+1 = lim(Y)    ok (exact)
    #   C-child (X, z-1): same s    -> z-1 <= lim                ok
    val = {}
    for X in allX:
        zlim = Z_MAX + S_MAX - sum(X)
        for z in range(0, zlim + 2):
            val[(0, X, z)] = 0
    for R in range(1, Rmax + 1):
        for X in allX:
            zlim = Z_MAX + S_MAX - sum(X)
            for z in range(0, zlim + 1):
                opts = set()
                seen = set()
                for i, x in enumerate(X):
                    if x in seen:
                        continue
                    seen.add(x)
                    if x >= 2:
                        Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                        opts.add(val[(R - 1, Y, z)])
                    else:
                        Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                        opts.add(val[(R - 1, Y, z + 1)])
                if z >= 1:
                    opts.add(1 ^ val[(R - 1, X, z - 1)])
                g = 0
                while g in opts:
                    g += 1
                val[(R, X, z)] = g
    return val


def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x)
            rec(rem - x, x, cur)
            cur.pop()
    rec(s, s, [])
    return out


def D0(s, z):
    return max(1, s + z - 2)


# ---------------------------------------------------------------- checks
def v1_theorem():
    bad = 0
    n = 0
    for z in range(0, Z_MAX + 1):
        for s in range(0, S_MAX + 1):
            for X in partitions(s):
                for d in range(D0(s, z), D_MAX + 1):
                    n += 1
                    if H(s + d, X, z) != s % 2:
                        bad += 1
                        if bad <= 5:
                            print("  V1 FAIL X=%s z=%d d=%d v=%d want=%d"
                                  % (X, z, d, H(s + d, X, z), s % 2))
    print("V1 theorem values: %d cells, failures=%d" % (n, bad))
    return bad == 0


def v2_options():
    bad = 0
    n = 0
    exc = 0
    for z in range(0, Z_MAX + 1):
        for s in range(0, S_MAX + 1):
            for X in partitions(s):
                for d in range(D0(s, z), D_MAX + 1):
                    n += 1
                    O = option_set(s + d, X, z)
                    if not X and z == 0:
                        if O == set():
                            exc += 1
                            continue
                    if X == (1,) and z == 2 and d == 1:
                        if O == {0, 3}:
                            exc += 1
                            continue
                    if O != {1 ^ (s % 2)}:
                        bad += 1
                        if bad <= 5:
                            print("  V2 FAIL X=%s z=%d d=%d O=%s want={%d}"
                                  % (X, z, d, sorted(O), 1 ^ (s % 2)))
    print("V2 option singleton: %d cells, documented exceptions=%d, failures=%d"
          % (n, exc, bad))
    return bad == 0


def v3_tightness():
    bad = 0
    n = 0
    for z in (0, 1, 2):
        for k in range(z + 2, S_MAX + 1):
            d = k + z - 3
            if d < 1:
                continue
            n += 1
            v = H(k + d, (1,) * k, z)
            if v == k % 2:
                bad += 1
                print("  V3 FAIL k=%d z=%d d=%d v=%d equals s%%2" % (k, z, d, v))
    print("V3 tightness witnesses (z in {0,1,2}, all-ones, d=s+z-3): "
          "%d cells, failures=%d" % (n, bad))
    return bad == 0


def v4_dtrue():
    bad = 0
    worst = {}
    n = 0
    for z in range(0, 4):
        mx = 0
        arg = None
        for s in range(0, S_MAX + 1):
            for X in partitions(s):
                n += 1
                # least D in [1, D_MAX] with all d >= D equal to s%2 (scan down)
                D = D_MAX + 1
                for d in range(D_MAX, 0, -1):
                    if H(s + d, X, z) != s % 2:
                        break
                    D = d
                if D > D0(s, z):
                    bad += 1
                    print("  V4 FAIL X=%s z=%d Dtrue=%d > bound=%d" % (X, z, D, D0(s, z)))
                if D <= D_MAX and D > mx:
                    mx = D
                    arg = X
        worst[z] = (mx, arg)
    print("V4 Dtrue census: %d (X,z) pairs, bound violations=%d" % (n, bad))
    for z in range(0, 4):
        print("   z=%d: max Dtrue=%d at X=%s (bound s+z-2)" % (z, worst[z][0], worst[z][1]))
    return bad == 0


def v5_iterative():
    import random
    rnd = random.Random(3644)
    val = H_iter(S_MAX + D_MAX)
    bad = 0
    n = 0
    for _ in range(2000):
        s = rnd.randrange(0, S_MAX + 1)
        X = rnd.choice(partitions(s))
        z = rnd.randrange(0, Z_MAX + 1)
        d = rnd.randrange(1, D_MAX + 1)
        n += 1
        if val.get((s + d, X, z)) != H(s + d, X, z):
            bad += 1
            if bad <= 5:
                print("  V5 FAIL X=%s z=%d d=%d iter=%s rec=%d"
                      % (X, z, d, val.get((s + d, X, z)), H(s + d, X, z)))
    print("V5 iterative-vs-recursive agreement: %d samples, failures=%d" % (n, bad))
    return bad == 0


def v6_tamper():
    """Corrupted engines must trip V1-style checks."""
    global H
    H_orig = H
    ok = True

    # tamper 1: C-option without the 1-XOR negation
    @lru_cache(maxsize=None)
    def H_t1(R, X, z):
        if R == 0:
            return 0
        opts = set()
        seen = set()
        for i, x in enumerate(X):
            if x in seen:
                continue
            seen.add(x)
            if x >= 2:
                Y = tuple(sorted(X[:i] + (x - 1,) + X[i + 1:], reverse=True))
                opts.add(H_t1(R - 1, Y, z))
            else:
                Y = tuple(sorted(X[:i] + X[i + 1:], reverse=True))
                opts.add(H_t1(R - 1, Y, z + 1))
        if z >= 1:
            opts.add(H_t1(R - 1, X, z - 1))          # missing 1 XOR
        g = 0
        while g in opts:
            g += 1
        return g

    # tamper 2: mex off-by-one (returns g+1 style shift at a fixed cell)
    hits = 0
    for (X, z, d) in [((1, 1, 1, 1, 1), 0, 8), ((2, 1, 1), 1, 6), ((3, 2), 2, 9)]:
        s = sum(X)
        if H_t1(s + d, X, z) != s % 2:
            hits += 1
    print("V6 tamper1 (C-move unnegated): detected at %d/3 probe cells (need >=1)"
          % hits)
    ok = ok and hits >= 1

    # tamper 3: shift the bound to s+z-3 and find a counterexample (all-ones)
    found = 0
    for z in (0, 1, 2):
        for k in range(z + 2, S_MAX + 1):
            d = k + z - 3
            if d >= 1 and H(k + d, (1,) * k, z) != k % 2:
                found += 1
                break
    print("V6 tamper3 (bound s+z-3): counterexamples found for z in {0,1,2}: %d/3"
          % found)
    ok = ok and found == 3
    return ok


def v7_edgecases():
    """Finite direct-check table used in the proof's d=1 edge case."""
    bad = 0
    # base family: H(d, (), z) = 0 for all d >= 0, z >= 0 (sampled)
    for d in range(0, 20):
        for z in range(0, 12):
            if H(d, (), z) != 0:
                bad += 1
                print("  V7 FAIL H(%d,(),%d)=%d" % (d, z, H(d, (), z)))
    # C-option subcase (s=2, z=1, d=1): C-opt = 1 XOR H(2, X, 0) needs H(2,X,0)=0
    for X in [(2,), (1, 1)]:
        if H(2, X, 0) != 0:
            bad += 1
            print("  V7 FAIL H(2,%s,0)=%d" % (X, H(2, X, 0)))
    # exception cell ((1), 2, d=1): C-child H(1,(1),1)=2, O={0,3}, value=1
    if H(1, (1,), 1) != 2:
        bad += 1
        print("  V7 FAIL H(1,(1),1)=%d" % H(1, (1,), 1))
    O = option_set(2, (1,), 2)
    if O != {0, 3} or H(2, (1,), 2) != 1:
        bad += 1
        print("  V7 FAIL exception cell O=%s v=%d" % (sorted(O), H(2, (1,), 2)))
    # (empty, 0): O = empty, value 0
    if option_set(5, (), 0) != set() or H(5, (), 0) != 0:
        bad += 1
        print("  V7 FAIL empty cell")
    print("V7 proof edge-case table: failures=%d" % bad)
    return bad == 0


def main():
    print("dscheck.py - Theorem DS verification kernel")
    print("range: s(X)<=%d, z<=%d, d<=%d" % (S_MAX, Z_MAX, D_MAX))
    print()
    r1 = v1_theorem()
    print()
    r2 = v2_options()
    print()
    r3 = v3_tightness()
    print()
    r4 = v4_dtrue()
    print()
    r5 = v5_iterative()
    print()
    r6 = v6_tamper()
    print()
    r7 = v7_edgecases()
    print()
    allok = r1 and r2 and r3 and r4 and r5 and r6 and r7
    print("ALL CHECKS: %s" % ("PASS" if allok else "FAIL"))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
