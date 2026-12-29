import sys
sys.setrecursionlimit(2000000)
from engine import H
# 4-pile all->=2 merger probe: H(R,(a,b,c,d),z) = H(R,(S,),z+1) for R<=z
bad = chk = 0
for a in range(3, 8):
    for b in range(2, a+1):
        for c in range(2, b+1):
            for d in range(2, c+1):
                S = a+b+c+d
                X = (a,b,c,d)
                for z in range(0, 21):
                    for R in range(0, min(12, z)+1):
                        chk += 1
                        if H(R,X,z) != H(R,(S,),z+1):
                            bad += 1
                            if bad <= 10: print(f"  C4-BAD R={R} X={X} z={z}")
print(f"[C4-PROBE] 4-piles all>=2, R<=z<=20: {chk} cells BAD={bad} -> "
      f"{'HOLDS (empirical)' if bad==0 else 'FAILS'}")
# also: positions WITH 1-piles: (m,b,1) j=1 rows vs single-pile - does merger fail?
bad2 = chk2 = 0
for m in range(2, 9):
    for b in range(1, m+1):
        S = m+b+1
        X = (m,b,1)
        for z in range(0, 16):
            for R in range(0, min(10, z)+1):
                chk2 += 1
                if H(R,X,z) != H(R,(S,),z+1):
                    bad2 += 1
print(f"[J1-PROBE] (m,b,1) rows, R<=z: {chk2} cells BAD={bad2} -> "
      f"{'merger extends to 1-pile tails' if bad2==0 else 'merger FAILS with 1-piles (expected)'}")
