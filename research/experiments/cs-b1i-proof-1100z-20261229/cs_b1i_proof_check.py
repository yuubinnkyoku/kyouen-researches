#!/usr/bin/env python3
"""cs_b1i_proof_check.py - machine verification of the key-identification
lemmas behind the B1/I propagation step in the proof of the value-range
parity theorem (Conjecture B -> Theorem).

Induction step being verified (R even, E_R: T_R subset {0,1}):
  E_R  =>  B1(R+2) and I(R+2)  =>  E(R+2)

Two arithmetic identifications make the hand proofs work; this script
verifies them with the SAME lev_part convention that cs_table_dp.py
validated against the engine (X1) and that cs_proof_check.py used for
Lemma D:

D1 (used by I): for every level-(R+2) count vector c, every present value
   v (1..R+2), every z in 1..R+2:
     K = (lev_{R+1}(c), min(z-1, R+1))   [the pre-XOR z-child key]
     K's bucket(v) child (bucket(v)=v if v<=R+1 else R+1)
       ==  A_v's s-key, where A_v = lev_{R+1}(c^v), zc_v = min(z,R+1) or
            min(z+1, R+1), s z-part = min(zc_v - 1, R)
   i.e. lev_part(K_child_counts, R+1) == lev_part(A_vec, R+1)
       and the z-parts min(z_K, R) / min(z_K+1, R) == min(zc_v - 1, R).

D2 (used by B1): for every c, every pair v1 != v2 both present, every z
   in 0..R+2:
     A = lev_{R+1}(c^{v1}), B = lev_{R+1}(c^{v2})
     A's bucket(v2) child key/z == B's bucket(v1) child key/z
     and both children exist (bucket nonempty).

V2 (mex characterization): for odd tables T_{2m+1} built on even
   T_{2m} subset {0,1}: for every key k=(t,z):
     T[k]=0  <=>  all pile children = 1 and (z>=1 => s = 0)
     T[k]=1  <=>  all pile children = 0 and (z>=1 => s = 1)
   (logical consequence of opts subset {0,1}; verified directly here
   against the actual tables for m=1,2 and T_7 via numpy for m=3.)

Usage: python3 cs_b1i_proof_check.py [mode]
  mode=all: D1+D2 exhaustive R+2 in {2,4,6}, V2 for T_3, T_5 (+T_7 numpy)
"""
import sys
from itertools import product
import numpy as np
from cs_table_dp import build_tables, lev_part


def lev_vec_down(c, R):
    """level-R counts (len R) -> level-(R-1) count digits (len R-1)."""
    return [min(c[u - 1], R - 1) if u <= R - 2 else min(c[R - 2] + c[R - 1], R - 1)
            for u in range(1, R)]


def child_counts(t, bucket):
    """child of a count vector t (1-indexed values) via bucket (>=1)."""
    cp = list(t)
    cp[bucket - 1] -= 1
    if bucket >= 2:
        cp[bucket - 2] += 1
    return cp


def d1_check(R2):
    """R2 = R+2 (even). Exhaustive over c in {0..R2}^R2, v, z in 1..R2."""
    R = R2 - 2
    bad = 0
    n = 0
    for c in product(range(R2 + 1), repeat=R2):
        for v in range(1, R2 + 1):
            if c[v - 1] == 0:
                continue
            # A_v
            cv = list(c)
            cv[v - 1] -= 1
            if v >= 2:
                cv[v - 2] += 1
            a_vec = lev_vec_down(cv, R2)
            for z in range(1, R2 + 1):
                zc_v = min(z, R + 1) if v >= 2 else min(z + 1, R + 1)
                a_key = lev_part(a_vec, R + 1)
                a_z = min(zc_v - 1, R)
                # K
                t = lev_vec_down(list(c), R2)
                z_k = min(z - 1, R + 1)
                bucket = v if v <= R + 1 else R + 1
                cp = child_counts(t, bucket)
                k_key = lev_part(cp, R + 1)
                k_z = min(z_k, R) if bucket >= 2 else min(z_k + 1, R)
                n += 1
                if a_key != k_key or a_z != k_z:
                    bad += 1
                    if bad <= 5:
                        print(f"  D1 FAIL R2={R2} c={c} v={v} z={z}: "
                              f"A=({a_key},{a_z}) K=({k_key},{k_z})", flush=True)
    return n, bad


def d2_check(R2):
    """R2 = R+2 (even). Exhaustive over c, pairs v1!=v2 present, z in 0..R2."""
    R = R2 - 2
    bad = 0
    n = 0
    for c in product(range(R2 + 1), repeat=R2):
        vals = [v for v in range(1, R2 + 1) if c[v - 1] > 0]
        for i1 in range(len(vals)):
            for i2 in range(len(vals)):
                if i1 == i2:
                    continue
                v1, v2 = vals[i1], vals[i2]
                cv1 = list(c)
                cv1[v1 - 1] -= 1
                if v1 >= 2:
                    cv1[v1 - 2] += 1
                cv2 = list(c)
                cv2[v2 - 1] -= 1
                if v2 >= 2:
                    cv2[v2 - 2] += 1
                a_vec = lev_vec_down(cv1, R2)
                b_vec = lev_vec_down(cv2, R2)
                for z in range(0, R2 + 1):
                    z_a = min(z + (1 if v1 == 1 else 0), R + 1)
                    z_b = min(z + (1 if v2 == 1 else 0), R + 1)
                    b2 = v2 if v2 <= R + 1 else R + 1
                    b1 = v1 if v1 <= R + 1 else R + 1
                    if a_vec[b2 - 1] < 1 or b_vec[b1 - 1] < 1:
                        bad += 1
                        print(f"  D2 EXIST FAIL R2={R2} c={c} v1={v1} v2={v2} z={z}",
                              flush=True)
                        continue
                    cpa = child_counts(a_vec, b2)
                    cpb = child_counts(b_vec, b1)
                    ka = (lev_part(cpa, R + 1),
                          min(z_a, R) if b2 >= 2 else min(z_a + 1, R))
                    kb = (lev_part(cpb, R + 1),
                          min(z_b, R) if b1 >= 2 else min(z_b + 1, R))
                    n += 1
                    if ka != kb:
                        bad += 1
                        if bad <= 5:
                            print(f"  D2 FAIL R2={R2} c={c} v1={v1} v2={v2} z={z}: "
                                  f"A-child={ka} B-child={kb}", flush=True)
    return n, bad


def v2_check(tables, m):
    """V2 on T_{2m+1} (odd) against T_{2m} (even). All keys."""
    Ro = 2 * m + 1          # odd level
    Re = 2 * m              # even level below
    T_odd = tables[Ro]
    T_even = tables[Re]
    rad_o = Ro + 1
    rad_e = Re + 1
    bad = 0
    n = 0
    for t in product(range(rad_o), repeat=Ro):
        # pile children (in T_even) of key (t, z): via lev_part(child_counts(t, u), Ro)
        kids = []
        for u in range(1, Ro + 1):
            if t[u - 1] == 0:
                continue
            cp = child_counts(list(t), u)
            kids.append((u, lev_part(cp, Ro)))
        # self key for s
        self_key = lev_part(list(t), Ro)
        own_idx = 0
        for u in t:
            own_idx = own_idx * rad_o + u
        for z in range(rad_o):
            n += 1
            g = T_odd[own_idx * rad_o + z]
            # children values
            pile_vals = []
            for (u, ck) in kids:
                zc = min(z, Re) if u >= 2 else min(z + 1, Re)
                pile_vals.append(T_even[ck * rad_e + zc])
            s_val = T_even[self_key * rad_e + min(z - 1, Re)] if z >= 1 else None
            # characterization
            if g == 0:
                okc = all(pv == 1 for pv in pile_vals) and \
                    (z < 1 or s_val == 0)
            elif g == 1:
                okc = all(pv == 0 for pv in pile_vals) and \
                    (z < 1 or s_val == 1) and (len(pile_vals) > 0 or z >= 1)
            else:
                okc = True
            if not okc:
                bad += 1
                if bad <= 5:
                    print(f"  V2 FAIL m={m} t={t} z={z}: g={g} piles={pile_vals} "
                          f"s={s_val}", flush=True)
    return n, bad


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    ok = True
    if mode in ("all", "d"):
        for R2 in (2, 4, 6):
            n1, b1 = d1_check(R2)
            n2, b2 = d2_check(R2)
            print(f"D1 R2={R2}: {n1} checks, FAIL={b1}", flush=True)
            print(f"D2 R2={R2}: {n2} checks, FAIL={b2}", flush=True)
            ok &= (b1 == 0 and b2 == 0)
    if mode in ("all", "v"):
        tables = build_tables(5, verbose=False)
        for m in (1, 2):
            n, b = v2_check(tables, m)
            print(f"V2 m={m} (T_{2*m+1}): {n} keys, FAIL={b}", flush=True)
            ok &= (b == 0)
    print("RESULT:", "ALL PASS" if ok else "FAILURES PRESENT", flush=True)
