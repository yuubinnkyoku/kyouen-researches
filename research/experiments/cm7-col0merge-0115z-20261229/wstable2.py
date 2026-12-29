import sys
sys.setrecursionlimit(3000000)
from engine import H
from cstar import partitions
bad = chk = 0
for S in range(2, 13):
    for X in partitions(S):
        if len(X) < 2 or min(X) < 2: continue
        for z in range(0, 16):
            for R in range(z + S, z + S + 4):
                chk += 1
                if H(R, X, z) != S % 2:
                    bad += 1
                    if bad <= 10: print(f"  BAD R={R} X={X} z={z}: {H(R,X,z)} != {S%2}")
print(f"[W-STABLE-NO1] all piles >=2, R-z>=S: {chk} cells BAD={bad} -> "
      f"{'HOLDS (empirical)' if bad==0 else 'FAILS'}")
