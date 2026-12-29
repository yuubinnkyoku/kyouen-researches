#!/usr/bin/env python3
"""cs_table_dp.py - bottom-up CS-table DP for H(R,X,z) and the value-bound study.

By the CS THEOREM (K3769, proved by induction on R):
  H(R,X,z) = T_R[(min(cs_1,R),...,min(cs_R,R), min(z,R))]
where T_R is a finite table over counts c_i in {0..R} and z in {0..R}
((R+1)^(R+1) entries), computed bottom-up from T_{R-1}:

  T_R[(c,z)] = mex(opts),  X_c = composition with c_i piles of value i
    for each distinct v with c_v >= 1:
      v >= 2: child counts c' = c with c_v -= 1, c_{v-1} += 1, z' = z
      v == 1: child counts c' = c with c_1 -= 1,            z' = z + 1
        (c = e_1 gives the empty child: all-zero level-(R-1) counts)
      child level-(R-1) truncated counts:
        t_u = min(c'_u, R-1)  for u <= R-2
        t_{R-1} = min(c'_{R-1} + c'_R, R-1)   (value-R piles bucket to R-1)
      opts += { T_{R-1}[(t, min(z', R-1))] }
    if z >= 1: opts += { 1 XOR T_{R-1}[(level_{R-1}(c), min(z-1, R-1))] }

Index layout: idx(c_1..c_R, z) = z + rad*(c_1 + rad*(c_2 + ... + rad*c_R)),
rad = R+1 (z least significant digit).

Checks:
  X1: T_R == engine H on the full truncated space, R=1..5 (all keys).
  X2: T_R lookup == engine H on random raw compositions, R=1..Rmax
      (tests the CS reduction end-to-end, piles/counts beyond truncation).
  X3: value distribution of T_R for R=0..Rmax (exhaustive); max value per R.
      Conjecture under test: max_R H = 1 + [R odd]  (R<=5: 2,1,2,1,2).
"""
import sys
from itertools import product
from collections import Counter
from engine import H as Heng

sys.setrecursionlimit(1000000)


def lev_part(c, R):
    """c-part of the prev-table index of the level-(R-1) truncation of c.
    Digits (t_1..t_{R-1}) with radix R, t_1 most significant."""
    prad = R
    t = [min(c[u - 1], R - 1) if u <= R - 2 else min(c[R - 2] + c[R - 1], R - 1)
         for u in range(1, R)]
    idx = 0
    for u in range(1, R):
        idx = idx * prad + t[u - 1]
    return idx


def build_tables(Rmax, verbose=True):
    tables = [bytes([0])]  # R=0
    for R in range(1, Rmax + 1):
        rad = R + 1
        size = rad ** (R + 1)
        prev = tables[R - 1]
        prad = R
        zcapdn = [min(z - 1, R - 1) if z >= 1 else -1 for z in range(rad)]
        zcapup = [min(z + 1, R - 1) for z in range(rad)]
        T = bytearray(size)
        for c in product(range(rad), repeat=R):
            # c-part of this table's index: digits c_1..c_R, radix rad, c_1 most significant
            cidx = 0
            for i in range(R):
                cidx = cidx * rad + c[i]
            base = cidx * rad  # z is the least significant digit
            lc = lev_part(c, R)
            cl = []
            for v in range(1, R + 1):
                if c[v - 1] == 0:
                    continue
                cp = list(c)
                cp[v - 1] -= 1
                if v >= 2:
                    cp[v - 2] += 1
                cl.append((v, lev_part(cp, R)))
            for z in range(rad):
                opts = 0
                for v, tidx in cl:
                    zc = min(z, R - 1) if v >= 2 else zcapup[z]
                    opts |= 1 << prev[tidx * prad + zc]
                if z >= 1:
                    opts |= 1 << (prev[lc * prad + zcapdn[z]] ^ 1)
                g = 0
                while opts >> g & 1:
                    g += 1
                T[base + z] = g
        tables.append(bytes(T))
        if verbose:
            print(f"built T_{R}: {size} entries", flush=True)
    return tables


def t_index(tables, R, cs, z):
    """index into T_R for count vector cs (any ints) and z."""
    rad = R + 1
    cidx = 0
    for i in range(R):
        cidx = cidx * rad + min(cs[i], R)
    return cidx * rad + min(z, R)


def comp_from_counts(c):
    X = []
    for i, k in enumerate(c):
        X.extend([i + 1] * k)
    return tuple(sorted(X, reverse=True))


if __name__ == "__main__":
    Rmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    tables = build_tables(Rmax)
    ok = True
    # X1: cross-check vs engine on the truncated space, R=1..5
    for R in range(1, min(Rmax, 5) + 1):
        rad = R + 1
        T = tables[R]
        bad = 0
        n = 0
        for c in product(range(rad), repeat=R):
            X = comp_from_counts(c)
            base = t_index(tables, R, c, 0)
            for z in range(rad):
                n += 1
                if T[base + z] != Heng(R, X, z):
                    bad += 1
        print(f"X1 R={R}: {n} keys vs engine, BAD={bad}", flush=True)
        ok &= bad == 0
    # X2: random raw compositions vs table lookup
    import random
    random.seed(42)
    for R in range(1, Rmax + 1):
        T = tables[R]
        bad = 0
        for _ in range(3000):
            k = random.randint(0, min(10, R + 2))
            X = tuple(sorted((random.randint(1, min(25, R + 2)) for _ in range(k)), reverse=True))
            z = random.randint(0, R + 3)
            cs = [0] * R
            for x in X:
                cs[min(x, R) - 1] += 1
            tv = T[t_index(tables, R, cs, z)]
            if tv != Heng(R, X, z):
                bad += 1
        print(f"X2 R={R}: 3000 random raw comps, BAD={bad}", flush=True)
        ok &= bad == 0
    # X3: value distributions
    for R in range(0, Rmax + 1):
        T = tables[R]
        cnt = Counter(T)
        print(f"X3 R={R}: {len(T)} keys, distribution {dict(sorted(cnt.items()))}, max={max(cnt)}", flush=True)
    print("RESULT:", "ALL PASS" if ok else "FAIL")
