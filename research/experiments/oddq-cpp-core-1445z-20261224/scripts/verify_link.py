#!/usr/bin/env python3
"""Link checks to K3193/K3194 results:
 (P) kappa=1: [Q<h] XOR [(d-Q)%ncls<h] XOR xi(Q) == 1  (== K3194 SAME-HALF form)
 (U) U-SWAP vs PAIR-UW: (-1)^{xi(Q)} == chN * (-1)^{Q+sQ}
 (R) xi(Q) == 1 XOR [Q<h] XOR [(d-Q)%ncls<h]   (SAME-HALF explicit)
"""
import sys
sys.path.insert(0, '.')
from anchor_full import extract

for q in [5, 7, 11, 13, 17, 19, 23]:
    r = extract(q)
    ncls = r['ncls']; d = r['d']; h = r['h']
    pairs = r['pair_reps']; xi = r['xi']; u = r['u_full']
    chN = r['chN']
    def s_map(P):
        i1 = (P + h) % ncls; i2 = (d - P - h) % ncls
        return min(i1, i2)
    badP = badU = badR = 0
    for Q in pairs:
        sQ = s_map(Q)
        b1 = 1 if Q < h else 0
        b2 = 1 if (d - Q) % ncls < h else 0
        x = xi[str(Q)]
        if b1 ^ b2 ^ x != 1:
            badP += 1
        if (1 if x == 1 else -1) != chN * (1 if (Q + sQ) % 2 == 0 else -1):
            badU += 1
        if x != (1 ^ b1 ^ b2):
            badR += 1
    print(f"q={q}: kappa1-fail={badP} | U-SWAP=PAIR-UW fail={badU} | SAME-HALF-form fail={badR} (of {len(pairs)} pairs)")
