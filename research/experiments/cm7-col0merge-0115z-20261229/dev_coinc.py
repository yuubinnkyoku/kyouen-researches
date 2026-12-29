import sys
sys.setrecursionlimit(2000000)
from engine import H
from verify_col0_merge import splits
from collections import Counter
Rmax, Zmax, Smax = 30, 34, 30
cnt = Counter()
for z in range(0, Zmax+1):
    for R in range(z+2, min(Rmax, z+10)+1):
        delta = R - z
        for S in range(2*delta, Smax+1):
            cls = [(S-b,b) for b in range(delta, S//2+1)]
            sub = [(S-b,b) for b in range(1, delta)]
            if not cls or not sub: continue
            cv = H(R, cls[0][0] and (cls[0][0], cls[0][1]), z)
            cv = H(R, (cls[0][0], cls[0][1]), z)
            coinc = all(H(R,(m,b),z) == cv for (m,b) in sub)
            if coinc:
                cnt[(R,z)] += 1
print("coincidence cells by (R,z):")
for (R,z),c in sorted(cnt.items()):
    print(f"  R={R:2d} z={z:2d}: {c} cells  (delta={R-z})")
