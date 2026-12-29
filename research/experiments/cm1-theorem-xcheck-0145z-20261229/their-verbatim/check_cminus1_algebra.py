#!/usr/bin/env python3
"""check_cminus1_algebra.py - MASTER THEOREM for (m,b,1^j) on the c=j-1 line.

Family: G_b(m,j,z) := H(m+b+2j+z-1, (m,b,1^j), z) with d=j-1+z, c=d-z=j-1,
for b>=1, m>=b (m=b is the double-b composition), j>=0, z>=0.

MASTER CLAIM: G_b(m,j,z) = sandwich(z; b+2-m, (m+j+2-b) mod 2)
for ALL b>=1, m>=b, j>=0, z>=0. Zero exceptions.

Instances: b=1 -> GU (K3686: (m,1^{j+1}) on c=j-1 = c=k-2 with k=j+1:
z*=3-m, sigma=(m+k) mod 2=(m+j+1) mod 2 - EXACT MATCH). b=2, b=3 probed
this session (z*=4-m / 5-m, j-independent). b>=4 new.

Closure (engine moves only: x->x-1, 1-removal, flip):
  A (m->m-1, m>=b+1): (m-1,b,1^j)@(d,z)   c=j-1 -> self row m-1 (z*+1)
  D (b->b-1, b>=2):   (m,b-1,1^j)@(d,z)   c=j-1 -> G_{b-1}(m,j,z) (z*-1)
     (m=b: A and D coincide: (b,b-1,1^j) = G_{b-1}(b,j,z) = sandwich(z;1,1^sigma))
  B (remove a 1, j>=1): (m,b,1^{j-1})@(d,z+1) c=j-2 -> self row j-1
     (z* is m-only: SAME z*, sigma flips)
  C (flip, z>=1): same row z-1
Base: b=1 = GU universal theorem (K3686, proven). NOTE: the j=0 row
(m,b) on c=-1 closes INSIDE the family (A: self m-1, D: G_{b-1}(m,0,z),
C) - no external boundary family needed (unlike GU's singles c=-2,
which entered as the k=1 B-child; here B at j=0 does not exist).

Children values (m>=b+1, j>=1), z* := b+2-m, sigma := (m+j+2-b) mod 2:
  A = sandwich(z; z*+1, 1^sigma), D = sandwich(z; z*-1, 1^sigma),
  B = sandwich(z+1; z*, 1^sigma), C = 1^sandwich(z-1; z*, sigma).
Case table (closes, see NOTES):
  z<=z*-2: mex{sigma,sigma,sigma,sigma} = 1^sigma
  z=z*-1:  mex{sigma,2,2,sigma} = 1^sigma
  z=z*:    mex{sigma,1^sigma,1^sigma,sigma} = 2
  z=z*+1:  mex{2,1^sigma,1^sigma,3} = sigma
  z>=z*+2: mex{1^sigma,...} = sigma
Row m=b (z*=2, sigma=j mod 2): A=D=sandwich(z;1,1^sigma),
  B=sandwich(z+1;2,1^sigma), C=1^sandwich(z-1;2,sigma) - closes.
Row j=0: no B - closes.

This check: fhat (b=1 base = GU claim formula) vs engine over
b in [1,6], m in [b,16], j in [0,12], z in [0,16];
large-b spot b in [7,10]; b=2 wide; b=3 wide.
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

def gu_claim(m, k, z):
    """GU universal theorem (K3686): (m,1^k) on c=k-2."""
    return sandwich(z, 3 - m, (m + k) % 2)

@lru_cache(maxsize=None)
def ghat(b, m, j, z):
    """Claim-only recursion. b=1 base = GU claim (K3686 theorem)."""
    if b == 1:
        return gu_claim(m, j + 1, z)
    opts = set()
    if m >= b + 1:
        opts.add(ghat(b, m - 1, j, z))
    opts.add(ghat(b - 1, m, j, z))
    if j >= 1:
        opts.add(ghat(b, m, j - 1, z + 1))
    if z >= 1:
        opts.add(1 ^ ghat(b, m, j, z - 1))
    return mex(opts)

def master_claim(b, m, j, z):
    return sandwich(z, b + 2 - m, (m + j + 2 - b) % 2)

def G_engine(b, m, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    R = m + b + 2 * j + z - 1
    return H(R, X, z)

def run_range(b_lo, b_hi, m_hi, j_hi, z_hi, label):
    bad_hat = 0
    bad_claim = 0
    cnt = 0
    for b in range(b_lo, b_hi + 1):
        for m in range(b, m_hi + 1):
            for j in range(0, j_hi + 1):
                for z in range(0, z_hi + 1):
                    ve = G_engine(b, m, j, z)
                    vh = ghat(b, m, j, z)
                    vc = master_claim(b, m, j, z)
                    cnt += 1
                    if ve != vh:
                        bad_hat += 1
                        if bad_hat <= 10:
                            print(f"  BAD ghat  b={b} m={m} j={j} z={z}: engine={ve} ghat={vh}")
                    if ve != vc:
                        bad_claim += 1
                        if bad_claim <= 10:
                            print(f"  BAD claim b={b} m={m} j={j} z={z}: engine={ve} claim={vc}")
    print(f"{label}: {cnt} cells, ghat BAD = {bad_hat}, claim BAD = {bad_claim}")
    return bad_hat + bad_claim

total = 0
total += run_range(1, 6, 16, 12, 16, "(1) b in [1,6], m in [b,16], j in [0,12], z in [0,16]")
total += run_range(7, 10, 12, 6, 10, "(2) large-b spot: b in [7,10], m in [b,12], j in [0,6], z in [0,10]")

bad2 = 0
cnt2 = 0
for m in range(2, 21):
    for j in range(0, 16):
        for z in range(0, 21):
            ve = G_engine(2, m, j, z)
            vc = master_claim(2, m, j, z)
            cnt2 += 1
            if ve != vc:
                bad2 += 1
                if bad2 <= 10:
                    print(f"  BAD b=2 m={m} j={j} z={z}: engine={ve} claim={vc}")
print(f"(3) b=2 wide: m in [2,20], j in [0,15], z in [0,20]: {cnt2} cells, BAD = {bad2}")
total += bad2

bad3 = 0
cnt3 = 0
for m in range(3, 21):
    for j in range(0, 16):
        for z in range(0, 21):
            ve = G_engine(3, m, j, z)
            vc = master_claim(3, m, j, z)
            cnt3 += 1
            if ve != vc:
                bad3 += 1
                if bad3 <= 10:
                    print(f"  BAD b=3 m={m} j={j} z={z}: engine={ve} claim={vc}")
print(f"(4) b=3 wide: m in [3,20], j in [0,15], z in [0,20]: {cnt3} cells, BAD = {bad3}")
total += bad3

print(f"TOTAL BAD = {total}")
print("ALL PASS" if total == 0 else "FAILED")
