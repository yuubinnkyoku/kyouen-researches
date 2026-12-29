#!/usr/bin/env python3
"""probe_stab.py (v2) - count-vector stabilization of the low-R domain.

Correct parameterization (by Theorem L, H(R,X,z) = H(R,trunc_R(X),z)):
the state is the count vector cs_i = #{piles with min(x,R) = i},
i = 1..R (cs_R = piles >= R). Hypothesis CS(R): H(R,X,z) depends only
on (min(cs_1,R), ..., min(cs_R,R), min(z,R)).

Layer: build the full table over cs_i in 0..R (parts 1..R, where a
part of value R represents any pile >= R), then test random
compositions (s<=40) after truncating their count vectors at R.
"""
import sys
import itertools
import random
from collections import Counter
sys.path.insert(0, '/home/user/work/kyouen/t20')
from engine import H

out = open('/home/user/work/kyouen/t20/output/probe_stab.txt', 'w',
           buffering=1)


def rand_comp(rng, smax=40, kmax=12):
    k = rng.randint(1, kmax)
    s = rng.randint(k, smax)
    cuts = sorted(rng.sample(range(1, s), k - 1)) if k > 1 else []
    parts = []
    prev = 0
    for cpt in cuts + [s]:
        parts.append(cpt - prev)
        prev = cpt
    return tuple(sorted(parts, reverse=True))


def trunc(X, R):
    return tuple(sorted((min(x, R) for x in X), reverse=True))


def cs_of(X, R):
    cnt = Counter(min(x, R) for x in X)
    return tuple(min(cnt.get(i, 0), R) for i in range(1, R + 1))


def probe_cs(R, ntrial=250):
    zhi = R  # z-stabilized at R (Theorem Z); test z in 0..R
    tab = {}
    for cs in itertools.product(range(0, R + 1), repeat=R):
        if sum(cs) == 0:
            continue
        X = tuple(sorted(sum(([i] * cs[i - 1] for i in range(1, R + 1)),
                             []), reverse=True))
        for z in range(0, zhi + 1):
            tab[(cs, z)] = H(R, X, z)
        H.cache_clear()
    rng = random.Random(1)
    bad = 0
    checks = 0
    for _ in range(ntrial):
        X = rand_comp(rng)
        cs = cs_of(X, R)
        if sum(cs) == 0:
            continue
        for z in range(0, zhi + 1):
            checks += 1
            if H(R, X, z) != tab[(cs, z)]:
                bad += 1
                if bad <= 5:
                    print(f"  CS({R}) FAIL X={X} z={z}: {H(R, X, z)} vs "
                          f"{tab[(cs, z)]} (cs={cs})", file=out)
        H.cache_clear()
    print(f"CS({R}): table {len(tab)} entries (cs_i<=R, z<=R); "
          f"{checks} random checks: FAIL={bad}", file=out)
    return bad == 0


if __name__ == "__main__":
    ok = True
    # Probe B: z-stabilization point (Theorem Z says constant for z>=R;
    # report the max stabilization point over random comps - should be R)
    for R in range(1, 7):
        zmax_needed = 0
        rng = random.Random(2)
        for _ in range(150):
            X = rand_comp(rng, smax=30, kmax=10)
            vals = [H(R, X, z) for z in range(0, 40)]
            H.cache_clear()
            z0 = None
            for zz in range(0, 35):
                if all(vals[zz2] == vals[zz] for zz2 in range(zz, 40)):
                    z0 = zz
                    break
            zmax_needed = max(zmax_needed, z0 if z0 is not None else 99)
        print(f"Probe B R={R}: max z-stabilization point over 150 "
              f"random comps: {zmax_needed}", file=out)
    for R in (3, 4, 5):
        ok &= probe_cs(R)
    # z-stabilization sharpness: for R=3,4 find an X where z=R-1 differs
    for R in (3, 4):
        found = None
        rng = random.Random(5)
        for _ in range(200):
            X = rand_comp(rng, smax=25, kmax=8)
            v1 = H(R, X, R - 1)
            v2 = H(R, X, R)
            H.cache_clear()
            if v1 != v2:
                found = (X, v1, v2)
                break
        print(f"z-sharpness R={R}: stabilization at z=R is sharp: "
              f"{found}", file=out)
    print("DONE", file=out)
