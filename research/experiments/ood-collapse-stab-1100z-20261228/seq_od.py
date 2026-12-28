#!/usr/bin/env python3
"""seq_od.py - full out-of-domain sequences v_d = H(s+d, X, z), stable value sigma, true threshold."""
import sys
from engine import H, partitions

S_MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12
Z_MAX = int(sys.argv[2]) if len(sys.argv) > 2 else 10
D_MAX = int(sys.argv[3]) if len(sys.argv) > 3 else 14

# stable value: R = s + n + z + 2 > L_max = s+n+z
def sigma(X, z):
    s = sum(X); n = len(X)
    return H(s + n + z + 2, X, z)

sig_eq_p_bad = []
sig_z_dep = []   # (X, z1, z2, sig1, sig2) where sigma differs across z
thresh_hist = {} # d* -> count
thresh_gt_dmax = []
seqs = {}
for s_ in range(1, S_MAX + 1):
    for X in partitions(s_):
        p = s_ % 2
        sigs = []
        for z in range(0, Z_MAX + 1):
            sg = sigma(X, z)
            sigs.append(sg)
            if sg != p:
                sig_eq_p_bad.append((X, z, sg, p))
        # z-independence of sigma
        if len(set(sigs)) > 1:
            sig_z_dep.append((X, sigs))
        # threshold: min d such that v_d = sigma and stays (check up to D_MAX)
        for z in range(0, min(Z_MAX, 6) + 1):
            sg = sigs[z]
            seq = [H(s_ + d, X, z) for d in range(1, D_MAX + 1)]
            seqs[(X, z)] = (sg, seq)
            # find d* = min d such that seq[d-1] == sg for all d' >= d within range AND seq stabilizes
            dstar = None
            for d in range(1, D_MAX + 1):
                if all(seq[k-1] == sg for k in range(d, D_MAX + 1)):
                    dstar = d
                    break
            if dstar is None:
                thresh_gt_dmax.append((X, z, sg, seq))
            else:
                thresh_hist[dstar] = thresh_hist.get(dstar, 0) + 1

print(f"sigma != s mod 2 cases: {len(sig_eq_p_bad)}", sig_eq_p_bad[:15])
print(f"sigma z-dependent X: {len(sig_z_dep)}", sig_z_dep[:10])
print(f"threshold d* histogram: {sorted(thresh_hist.items())}")
print(f"no stabilization within D_MAX={D_MAX}: {len(thresh_gt_dmax)}", thresh_gt_dmax[:10])
# print some interesting sequences
print("\nSample sequences (X, z): sigma, [v_1..v_14]")
for key in [((1,),0),((2,),2),((3,),3),((3,),2),((4,),3),((5,),5),((1,1,1),2),((2,2),4),((3,2),4),((4,1),1)]:
    if key in seqs:
        sg, seq = seqs[key]
        print(f"  {key}: sig={sg} seq={seq}")
