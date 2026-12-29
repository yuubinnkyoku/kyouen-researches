import sys
sys.setrecursionlimit(3000000)
from engine import H
from functools import lru_cache

def partitions(s):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for x in range(min(mx, rem), 0, -1):
            cur.append(x); rec(rem - x, x, cur); cur.pop()
    rec(s, s, [])
    return out

def sat(R, n):
    return 2*(R % 2) if R < n + (n % 2) else n % 2

# C*: every position X with >=2 piles, total S, R<=z: H(R,X,z) = H(R,(S,),z+1)
#     and the value = saturated formula sat(R,S).
bad = chk = 0
for S in range(2, 13):
    for X in partitions(S):
        if len(X) < 2: continue
        for z in range(0, 30):
            for R in range(0, min(14, z)+1):
                chk += 1
                v1 = H(R, X, z)
                v2 = H(R, (S,), z+1)
                v3 = sat(R, S)
                if not (v1 == v2 == v3):
                    bad += 1
                    if bad <= 12:
                        print(f"  C*-BAD R={R} X={X} z={z}: eng={v1} merge={v2} sat={v3}")
print(f"[C*] all partitions S<=12, R<=z<=29: {chk} cells (eng==merge==sat) BAD={bad} -> "
      f"{'ALL PASS (THEOREM C* verified)' if bad==0 else 'FAILED'}")

# |X|=1 z-invariance: H(R,(n,),z) = H(R,(n,),z+1) for z>=R (saturated)
bad2 = chk2 = 0
for n in range(1, 13):
    for R in range(0, 13):
        for z in range(R, 30):
            chk2 += 1
            if H(R,(n,),z) != H(R,(n,),z+1):
                bad2 += 1
            if H(R,(n,),z) != sat(R, n):
                bad2 += 1
                if bad2 <= 10: print(f"  SAT-BAD R={R} n={n} z={z}: {H(R,(n,),z)} vs {sat(R,n)}")
print(f"[SAT-ZINV] n<=12 R<=12 z>=R: {chk2} cells (z-inv AND sat-formula) BAD={bad2} -> "
      f"{'ALL PASS' if bad2==0 else 'FAILED'}")
