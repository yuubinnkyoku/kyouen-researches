import sys
sys.setrecursionlimit(3000000)
from engine import H
from cstar import partitions
# Shape-collapse in the far-stabilized region: R - z >= S  =>  H(R,X,z) = S mod 2 ?
bad = chk = 0
for S in range(1, 13):
    for X in partitions(S):
        for z in range(0, 18):
            for R in range(z + S, z + S + 4):
                chk += 1
                v = H(R, X, z)
                if v != S % 2:
                    bad += 1
                    if bad <= 12:
                        print(f"  WST-BAD R={R} X={X} z={z}: {v} != {S%2}")
print(f"[W-STABLE] all partitions S<=12, R-z>=S: {chk} cells BAD={bad} -> "
      f"{'HOLDS: shape collapse, value = S mod 2 (empirical)' if bad==0 else 'FAILS'}")
