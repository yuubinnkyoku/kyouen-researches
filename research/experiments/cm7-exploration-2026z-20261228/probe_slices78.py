#!/usr/bin/env python3
"""probe_slices78.py - A9 (all-ones, c=k-9) and S8 (single, c=-8) slices. EMPIRICAL."""
import sys
sys.setrecursionlimit(1000000)
from engine import H

def rowvals_A9(k, zmax):
    return {z: H(2*k+z-9, (1,)*k, z) for z in range(0, zmax+1) if 2*k+z-9 >= 0}

def rowvals_S8(m, zmax):
    return {z: H(m+z-8, (m,), z) for z in range(0, zmax+1) if m+z-8 >= 0}

def show(vals, tag):
    zs = sorted(vals)
    # classify: pure parity / sandwich / echo chain / other
    print(tag, " ".join(f"{z}:{v}" for z, v in vals.items()))

print("=== A9 (all-ones, R=2k+z-9) ===")
for k in range(0, 16):
    show(rowvals_A9(k, 30), f"k={k:2d}")
print("=== S8 (single, R=m+z-8) ===")
for m in range(0, 16):
    show(rowvals_S8(m, 30), f"m={m:2d}")
