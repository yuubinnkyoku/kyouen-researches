#!/usr/bin/env python3
"""sweep_od.py - out-of-domain (R > s(X)) structure sweep.
Checks:
  OD1: H(s+d, X, z) == s mod 2 for all d >= 2  (deficit-d collapse to parity)
  D1:  d=1 layer value statistics + spike condition vs tau(z-1)=H(s,X,z-1)
  TSI-B: TSI failure classification for R > s
"""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 14
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 6

od1_bad = []
d1_vals = {}     # value -> count
d1_examples = {} # value -> (X, z)
spike_bad = []   # (X,z): H(s+1,X,z)==2 but tau(z-1)!=u, or H!=2 but tau==u and ...
tsi_fail_R = {}  # (R-s) -> count of TSI failures for R > s
tsi_checks = 0
d1_bad_u = []    # d=1 layer taking value u (would break OD1 proof)
tot_states = 0

for s in range(1, S_MAX + 1):
    p = s % 2
    u = 1 - p
    for X in partitions(s):
        for z in range(0, Z_MAX + 1):
            tot_states += 1
            # OD1
            for d in range(2, D_MAX + 1):
                v = H(s + d, X, z)
                if v != p:
                    od1_bad.append((X, z, d, v))
            # d=1 layer
            v1 = H(s + 1, X, z)
            d1_vals[v1] = d1_vals.get(v1, 0) + 1
            if v1 not in d1_examples:
                d1_examples[v1] = (X, z)
            if v1 == u:
                d1_bad_u.append((X, z, v1))
            # spike condition: v1 == 2  <=>  tau(z-1) == u ?  (z>=1)
            if z >= 1:
                tau = H(s, X, z - 1)
                if v1 == 2 and tau != u:
                    spike_bad.append((X, z, 'v1=2,tau!=u', tau))
                if v1 != 2 and tau == u:
                    spike_bad.append((X, z, 'v1!=2,tau=u', v1, tau))
            # TSI for R > s
            for d in range(1, D_MAX + 1):
                R = s + d
                if z >= 2:
                    tsi_checks += 1
                    if H(R, X, z) != H(R - 2, X, z - 2):
                        tsi_fail_R[d] = tsi_fail_R.get(d, 0) + 1

print(f"S_MAX={S_MAX} Z_MAX={Z_MAX} D_MAX={D_MAX} states(X,z)={tot_states} tsi_checks={tsi_checks}")
print(f"OD1 (d>=2 -> s mod 2) violations: {len(od1_bad)}", od1_bad[:10])
print(f"d=1 layer value histogram: {sorted(d1_vals.items())}")
print(f"d=1 examples per value: { {k: d1_examples[k] for k in sorted(d1_examples)} }")
print(f"d=1 layer == u (breaks OD1 proof): {len(d1_bad_u)}", d1_bad_u[:10])
print(f"spike-condition violations (v1=2 <=> tau=u): {len(spike_bad)}", spike_bad[:10])
print(f"TSI failures by deficit d=R-s: {sorted(tsi_fail_R.items())}")
