"""cross_check.py - cross-derivation: master formula (law49) vs the published
K3774 table law (law48_table.py, verbatim copy of the kit's law48.py).

1) LamF == Lam2 on all j in {7,8} cores over the alphabet {2..6}
   (complete: values >= 5 never contribute at j <= 8, and Lam2 reads only
   (w,th)), plus 20,000 random cores with parts up to 97.
2) law49 == law48 on ALL k in {7,8} comps s <= 40 (the K3774 census range).
"""
import sys, itertools, random
sys.setrecursionlimit(1000000)
from law49 import law49, LamF
from law48_table import law48, Lam2
from comps import comps_with_k

bad = 0; n = 0
for j in (7, 8):
    for core in itertools.combinations_with_replacement((6,5,4,3,2), j):
        n += 1
        if LamF(core) != Lam2(core):
            bad += 1
            if bad <= 5: print("LAM MISMATCH", core, LamF(core), Lam2(core))
random.seed(1)
for _ in range(20000):
    j = random.choice([7,8])
    core = tuple(sorted([random.randint(2, 97) for _ in range(j)], reverse=True))
    n += 1
    if LamF(core) != Lam2(core):
        bad += 1
        if bad <= 5: print("LAM MISMATCH", core, LamF(core), Lam2(core))
print(f"LamF vs Lam2: {n} cores, {bad} mismatches")

bad2 = 0; n2 = 0
for k in (7, 8):
    for s in range(k, 41):
        for X in comps_with_k(s, k):
            n2 += 1
            if law49(X) != law48(X):
                bad2 += 1
                if bad2 <= 5: print("LAW MISMATCH", X, law49(X), law48(X))
print(f"law49 vs law48 s<=40 k in (7,8): {n2} comps, {bad2} mismatches")
