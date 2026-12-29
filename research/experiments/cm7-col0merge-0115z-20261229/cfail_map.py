import sys
sys.setrecursionlimit(2000000)
from engine import H
from verify_col0_merge import splits

Rmax, Zmax, Smax = 22, 22, 26
# collect, for each (dw, t) with dw>=1, t>=1: whether C holds, per z
res = {}
for z in range(0, Zmax+1):
    for R in range(z+1, Rmax+1):
        dw = R - z
        for S in range(2, Smax+1):
            t = S + z - R
            if t < 1: continue
            sp = splits(S)
            holds = all(H(R,(m,b),z) == H(R,(S,),z+1) for (m,b) in sp)
            key = (dw, t)
            res.setdefault(key, []).append((z, holds))
# summary: for each (dw,t): total cells, holding cells, holding z list (if partial)
print("dw t  cells holdZ")
for (dw,t) in sorted(res):
    cells = res[(dw,t)]
    hz = [z for (z,h) in cells if h]
    if len(hz) == 0:
        print(f"{dw:2d} {t:2d} {len(cells):4d} ALL-FAIL")
    elif len(hz) == len(cells):
        print(f"{dw:2d} {t:2d} {len(cells):4d} ALL-HOLD  <-- exception family")
    else:
        print(f"{dw:2d} {t:2d} {len(cells):4d} PARTIAL hold-z={sorted(set(hz))}")
