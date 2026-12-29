#!/usr/bin/env python3
"""check_master_algebra.py - MASTER THEOREM for (m,b,1^j) on the c=j line.

Family: F_b(m,j,z) := H(m+b+2j+z, (m,b,1^j), z) with d=j+z, c=d-z=j,
for b>=1, m>=b (m=b is the double-b composition (b,b,1^j)), j>=0, z>=0.

MASTER CLAIM: F_b(m,j,z) = sandwich(z; m-b-1-2j, (m+j+b) mod 2)
for ALL b>=1, m>=b, j>=0, z>=0. Zero exceptions.

Instances: b=1 -> BMK (K3684: (m,1^k) on c=k-1 with k=j+1: z*=m-2k=m-2j-2,
sigma=(m+k) mod 2=(m+j+1) mod 2 - EXACT MATCH). b=2 -> TT (K3685:
z*=m-3-2j, sigma=(m+j+2) mod 2 - EXACT MATCH). b=3 -> T3 (this session:
z*=m-4-2j, sigma=(m+j+3) mod 2 - EXACT MATCH). b>=4 -> new.

Closure (engine moves only: x->x-1 for x>=2, 1-removal, flip):
  A (m->m-1, m>=b+1): (m-1,b,1^j)@(d,z)  c=j   -> self row m-1
  D (b->b-1, b>=2):   (m,b-1,1^j)@(d,z) c=j   -> F_{b-1}(m,j,z) [b-1 family]
     (m=b: A and D coincide: (b,b-1,1^j) = F_{b-1}(b,j,z))
  B (remove a 1, j>=1): (m,b,1^{j-1})@(d,z+1) c=j-1 -> self row j-1
  C (flip, z>=1): same row z-1
Base: b=1 = BMK universal theorem (K3684, proven).

Proof skeleton (induction on b, then rows):
  row m=b: children A=D=F_{b-1}(b,j,z)=sandwich(z; -2j, 1^sigma),
    B=sandwich(z+1; 1-2j, 1^sigma), C; claim z*=-1-2j<0 pure sigma=j mod 2.
  row j=0 (m>=b+1): A(z*-1), D(z*+1), C - closes (edge z=0 case table).
  general (m>=b+1, j>=1): A=sandwich(z; z*-1, 1^sigma),
    D=sandwich(z; z*+1, 1^sigma), B=sandwich(z+1; z*+2, 1^sigma),
    C=1^sandwich(z-1; z*, sigma) - the TT case table (K3685), b-independent.

This check: (1) claim-only recursion Fhat (b=1 base = BMK claim formula)
vs engine over b in [1,6], m in [b,16], j in [0,12], z in [0,16];
(2) master claim formula vs engine, same range;
(3) large-b spot check: b in [7,10], m in [b,12], j in [0,6], z in [0,10];
(4) b=3 wide check: m in [3,20], j in [0,15], z in [0,20].
"""
import sys
sys.setrecursionlimit(1000000)
from functools import lru_cache
from engine import H

def sandwich(z, zstar, sig):
    if z == zstar:
        return 2
    return (1 ^ sig) if z < zstar else sig

def mex(opts):
    g = 0
    while g in opts:
        g += 1
    return g

def bmk_claim(m, k, z):
    """BMK universal theorem (K3684): (m,1^k) on c=k-1."""
    return sandwich(z, m - 2 * k, (m + k) % 2)

@lru_cache(maxsize=None)
def fhat(b, m, j, z):
    """Claim-only recursion. b=1 base = BMK claim (K3684 theorem)."""
    if b == 1:
        return bmk_claim(m, j + 1, z)
    opts = set()
    # A (m>=b+1) / D: for m=b they coincide as F_{b-1}(b,j,z)
    if m >= b + 1:
        opts.add(fhat(b, m - 1, j, z))
    opts.add(fhat(b - 1, m, j, z))
    if j >= 1:
        opts.add(fhat(b, m, j - 1, z + 1))
    if z >= 1:
        opts.add(1 ^ fhat(b, m, j, z - 1))
    return mex(opts)

def master_claim(b, m, j, z):
    return sandwich(z, m - b - 1 - 2 * j, (m + j + b) % 2)

def F_engine(b, m, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    R = m + b + 2 * j + z
    return H(R, X, z)

def run_range(b_lo, b_hi, m_hi, j_hi, z_hi, label):
    bad_hat = 0
    bad_claim = 0
    cnt = 0
    for b in range(b_lo, b_hi + 1):
        for m in range(b, m_hi + 1):
            for j in range(0, j_hi + 1):
                for z in range(0, z_hi + 1):
                    ve = F_engine(b, m, j, z)
                    vh = fhat(b, m, j, z)
                    vc = master_claim(b, m, j, z)
                    cnt += 1
                    if ve != vh:
                        bad_hat += 1
                        if bad_hat <= 10:
                            print(f"  BAD fhat  b={b} m={m} j={j} z={z}: engine={ve} fhat={vh}")
                    if ve != vc:
                        bad_claim += 1
                        if bad_claim <= 10:
                            print(f"  BAD claim b={b} m={m} j={j} z={z}: engine={ve} claim={vc}")
    print(f"{label}: {cnt} cells, fhat BAD = {bad_hat}, claim BAD = {bad_claim}")
    return bad_hat, bad_claim

total_bad = 0
b1, c1 = run_range(1, 6, 16, 12, 16, "(1) b in [1,6], m in [b,16], j in [0,12], z in [0,16]")
b2, c2 = run_range(7, 10, 12, 6, 10, "(2) large-b spot: b in [7,10], m in [b,12], j in [0,6], z in [0,10]")
total_bad = b1 + c1 + b2 + c2

# (4) b=3 wide
bad3 = 0
cnt3 = 0
for m in range(3, 21):
    for j in range(0, 16):
        for z in range(0, 21):
            ve = F_engine(3, m, j, z)
            vc = master_claim(3, m, j, z)
            cnt3 += 1
            if ve != vc:
                bad3 += 1
                if bad3 <= 10:
                    print(f"  BAD b=3 m={m} j={j} z={z}: engine={ve} claim={vc}")
print(f"(4) b=3 wide: m in [3,20], j in [0,15], z in [0,20]: {cnt3} cells, BAD = {bad3}")
total_bad += bad3

print(f"TOTAL BAD = {total_bad}")
print("ALL PASS" if total_bad == 0 else "FAILED")
