import sys
sys.setrecursionlimit(2000000)
from engine import H
from verify_col0_merge import splits
# Hypothesis: at delta=R-z=2 with R even, ALL splits uniform (every S>=4).
bad = chk = 0
for R in range(2, 31, 2):
    z = R - 2
    for S in range(4, 31):
        vals = {H(R,(m,b),z) for (m,b) in splits(S)}
        chk += 1
        if len(vals) > 1:
            bad += 1
            if bad <= 8: print(f"  UNIF2-BAD R={R} z={z} S={S}: {sorted(vals)}")
print(f"[UNIF-DELTA2-EVENR] R even<=30, z=R-2, S<=30: {chk} cells BAD={bad} -> "
      f"{'ALL UNIFORM (empirical law)' if bad==0 else 'FAILS'}")
# contrast: R odd at delta=2, count uniform S
for R in range(3, 22, 2):
    z = R - 2
    uni = sum(1 for S in range(4, 31) if len({H(R,(m,b),z) for (m,b) in splits(S)}) == 1)
    print(f"  R={R} odd delta=2: uniform S count {uni}/27")
