#!/usr/bin/env python3
"""check_cm2_algebra.py - MASTER THEOREM for (m,b,1^j) on the c=j-2 line.

Family: C_b(m,j,z) := H(m+b+2j+z-2, (m,b,1^j), z) with d=j-2+z,
c=d-z=j-2, for b>=1, m>=max(b,2) (m=b>=2 is the double-b composition;
b=1,m=1 is all-ones and OUT OF SCOPE), j>=0, z>=0.

MASTER CLAIM: C_b(m,j,z) = sandwich(z; z*, sigma) with
  z* = m-b-1   if j=0
  z* = m-b+1-2j if j>=1
  sigma = (m+j+2-b) mod 2
EXCEPT exactly three cells per b (all at j=0, z=0):
  (m,j,z)=(b+1,0,0) -> 1   (missing spike: sandwich predicts 2)
  (m,j,z)=(b+2,0,0) -> 0   (sandwich predicts 1)
  (m,j,z)=(b+3,0,0) -> 2   (extra spike: sandwich predicts 0)
Zero other exceptions.

Instances: b=1 -> CK3 (K3683): (m,1^{j+1}) on c=j-2 = c=k-3 (k=j+1):
z*=m-2 (k=1) / m+2-2k=m-2j (k>=2), sigma=(m+k) mod 2, and the 3
documented exceptions V(2,1,0)=1, V(3,1,0)=0, V(4,1,0)=2 are EXACTLY
the universal (b+1,b+2,b+3) pattern. b=2, b=3 probed this session.
b>=4 new.

Closure (engine moves: x->x-1, 1-removal, flip):
  A (m->m-1, m>=b+1): same line, row m-1        (z*-1 for j>=1, z*-1 for j=0)
  D (b->b-1, b>=2):   (m,b-1,1^j) on c=j-2 = (b-1)-family same line (z*+1)
     (m=b: A=D coincide -> ehat(b-1,b,j,z))
  B (j>=1): (m,b,1^{j-1})@(d,z+1) on c=j-3 = row j-1 of same line
     j>=2: z*+2 (regular);  j=1: lands on the SPECIAL j=0 row: z* SAME
  C (flip): same row z-1
Base: b=1 = CK3 theorem (K3683) WITH its 3 exceptions.

Case tables (all b-independent):
  j>=2 rows: K3687-identical (A: z*-1, D: z*+1, B: z*+2, C).
  j=1 rows: A: z*-1, D: z*+1, B: sandwich(z+1; z*, 1^sigma) [z* SAME],
    C - closes (see NOTES).
  j=0 rows, m>=b+5: K3687 row-j=0 table (A: z*-1, D: z*+1, C).
  j=0 rows, m in {b+1..b+4}, z in {0,1} + the 3 exception cells:
    b-independent finite verification (values depend only on
    z* in {0..3}, sigma, and the exception values {1,0,2}).
  Row m=b: closes (D = ehat(b-1,b,j,z); j=0: D=1 uniformly because of
    the (b-1)-family exception at m=b; j>=1: explicit).

The exceptions propagate upward in b via the D child: the (b-1)-family
exception at m=(b-1)+2=b (value 0) is the D-child of family-b row m=b+1
at z=0, etc. CK3's 3 exceptions are the b=1 seed of a universal pattern.

This check: fhat (b=1 base = CK3 claim WITH exceptions) vs engine, and
ehat (master claim with exceptions) vs engine, over
b in [1,6], m in [max(b,2),16], j in [0,12], z in [0,16];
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

def ehat(b, m, j, z):
    """Master claim with the 3 universal exceptions."""
    if j == 0 and z == 0:
        if m == b + 1:
            return 1
        if m == b + 2:
            return 0
        if m == b + 3:
            return 2
    if j == 0:
        zstar = m - b - 1
    else:
        zstar = m - b + 1 - 2 * j
    return sandwich(z, zstar, (m + j + 2 - b) % 2)

def ck3_claim(m, k, z):
    """CK3 (K3683) claim with its 3 exceptions: (m,1^k) on c=k-3."""
    if k == 1 and z == 0 and m in (2, 3, 4):
        return {2: 1, 3: 0, 4: 2}[m]
    if k == 1:
        return sandwich(z, m - 2, (m + k) % 2)
    return sandwich(z, m + 2 - 2 * k, (m + k) % 2)

@lru_cache(maxsize=None)
def fhat(b, m, j, z):
    """Claim-only recursion. b=1 base = CK3 claim (K3683) with exceptions."""
    if b == 1:
        return ck3_claim(m, j + 1, z)
    opts = set()
    if m >= b + 1:
        opts.add(fhat(b, m - 1, j, z))
    opts.add(ehat(b - 1, m, j, z))
    if j >= 1:
        opts.add(fhat(b, m, j - 1, z + 1))
    if z >= 1:
        opts.add(1 ^ fhat(b, m, j, z - 1))
    return mex(opts)

def C_engine(b, m, j, z):
    X = tuple(sorted((m, b) + (1,) * j, reverse=True))
    R = m + b + 2 * j + z - 2
    return H(R, X, z)

def run_range(b_lo, b_hi, m_hi, j_hi, z_hi, label):
    bad_hat = 0
    bad_claim = 0
    cnt = 0
    for b in range(b_lo, b_hi + 1):
        for m in range(max(b, 2), m_hi + 1):
            for j in range(0, j_hi + 1):
                for z in range(0, z_hi + 1):
                    ve = C_engine(b, m, j, z)
                    vh = fhat(b, m, j, z)
                    vc = ehat(b, m, j, z)
                    cnt += 1
                    if ve != vh:
                        bad_hat += 1
                        if bad_hat <= 10:
                            print(f"  BAD fhat  b={b} m={m} j={j} z={z}: engine={ve} fhat={vh}")
                    if ve != vc:
                        bad_claim += 1
                        if bad_claim <= 15:
                            print(f"  BAD claim b={b} m={m} j={j} z={z}: engine={ve} claim={vc}")
    print(f"{label}: {cnt} cells, fhat BAD = {bad_hat}, claim BAD = {bad_claim}")
    return bad_hat + bad_claim

total = 0
total += run_range(1, 6, 16, 12, 16, "(1) b in [1,6], m in [max(b,2),16], j in [0,12], z in [0,16]")
total += run_range(7, 10, 12, 6, 10, "(2) large-b spot: b in [7,10], m in [b,12], j in [0,6], z in [0,10]")

for bb, mlo in ((2, 2), (3, 3)):
    bad = 0
    cnt = 0
    for m in range(mlo, 21):
        for j in range(0, 16):
            for z in range(0, 21):
                ve = C_engine(bb, m, j, z)
                vc = ehat(bb, m, j, z)
                cnt += 1
                if ve != vc:
                    bad += 1
                    if bad <= 10:
                        print(f"  BAD b={bb} m={m} j={j} z={z}: engine={ve} claim={vc}")
    print(f"({3 if bb == 3 else 4}) b={bb} wide: m in [{mlo},20], j in [0,15], z in [0,20]: {cnt} cells, BAD = {bad}")
    total += bad

print(f"TOTAL BAD = {total}")
print("ALL PASS" if total == 0 else "FAILED")
