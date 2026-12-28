#!/usr/bin/env python3
"""census6.py - bound-6 diagonal census (d - z = s - 8, z in {0..5}).

Engine pin 447f639d (sha256 952fcdae..., 1042 bytes), identical blob to
mw5-bound5-1728z kit. Raw recursion only, no theorem stack.

Domain: multi-token X (len >= 2), all-ones excluded (AO/K3641 domain),
single excluded (ST/K3643 domain). mixed = 1 in X, no-1s = 1 not in X.
d = s - 8 + z >= 1, z in {0,1,2,3,4,5}. sig = s mod 2.

Output: every cell whose engine value differs from sig, grouped by
composition, plus per-s totals. Computational observation only - NOT a
theorem. Companion checks: checks6.py / check_t32.py / check_offdiag.py.
"""
import sys
sys.setrecursionlimit(1000000)
from engine import H, partitions

def sig(X):
    return sum(X) % 2

def mixed(X):
    return 1 in X and max(X) >= 2

def allones(X):
    return max(X) == 1

ZS = (0, 1, 2, 3, 4, 5)

total = 0
tot_mixed = 0
tot_no1s = 0
nonsig = {}
nonsig_mixed = 0
nonsig_no1s = 0
per_s = {}

for s in range(4, 18):
    cells = 0
    ns = 0
    for X in partitions(s):
        if len(X) == 1 or allones(X):
            continue
        is_mixed = mixed(X)
        for z in ZS:
            d = s - 8 + z
            if d < 1:
                continue
            v = H(s + d, X, z)
            cells += 1
            total += 1
            if v != sig(X):
                ns += 1
                nonsig_mixed += 1 if is_mixed else 0
                nonsig_no1s += 0 if is_mixed else 1
                nonsig.setdefault(X, []).append((z, v))
        tot_mixed += 1 if is_mixed else 0
        tot_no1s += 0 if is_mixed else 1
    per_s[s] = (cells, ns)

out = []
out.append("bound-6 diagonal census (d - z = s - 8, z in {0..5}, d >= 1)")
out.append("domain: multi-token X, all-ones/single excluded; mixed + no-1s")
out.append(f"engine pin 447f639d; raw recursion H only")
out.append("")
out.append("per-s totals (cells, non-sigma):")
for s in range(4, 18):
    c, n = per_s[s]
    out.append(f"  s={s:2d}: {c:5d} cells, {n:3d} non-sigma")
out.append("")
out.append(f"TOTAL cells = {total} (mixed comps {tot_mixed}, no-1s comps {tot_no1s})")
out.append(f"TOTAL non-sigma = {nonsig_mixed + nonsig_no1s} (mixed {nonsig_mixed}, no-1s {nonsig_no1s})")
out.append(f"distinct non-sigma compositions = {len(nonsig)}")
out.append("")
out.append("non-sigma cells by composition (z, value):")
for X in sorted(nonsig, key=lambda t: (sum(t), t)):
    s = sum(X)
    dom = "mixed" if mixed(X) else "no-1s"
    cells = " ".join(f"z{z}={v}" for z, v in nonsig[X])
    out.append(f"  {str(X):24s} s={s:2d} {dom:5s} sig={s%2}: {cells}")

with open("output/census6_scan.txt", "w") as f:
    f.write("\n".join(out) + "\n")
print("\n".join(out[:14]))
print("...")
print(f"TOTAL cells = {total}, non-sigma = {nonsig_mixed + nonsig_no1s} (mixed {nonsig_mixed} / no-1s {nonsig_no1s})")
