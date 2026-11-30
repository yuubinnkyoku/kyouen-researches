exec(open("pgl_search.py", encoding="utf-8").read().split("# ---------------- 5. pairwise")[0])
import random
random.seed(1)
S = sets["stored"]
def applyM(M, s):
    v = PV[s]
    y = tuple(sum(M[t][k]*v[k] for k in range(4)) % 5 for t in range(4))
    return index[norm(y)]
while True:
    M = [[random.randrange(5) for _ in range(4)] for _ in range(4)]
    if rank4(M) == 4: break
Sp = frozenset(applyM(M, s) for s in S)
print("size", len(Sp), "2ovoid", all(sum(1 for p in Sp if p in ln) == 2 for ln in lines))
FRS = aside(S)
ms, st = find_maps(S, Sp, FRS)
print("maps for random transform:", len(ms), st)
print("true image frame", tuple(applyM(M, FRS[k]) for k in ("a1","a2","a3","a4")))
