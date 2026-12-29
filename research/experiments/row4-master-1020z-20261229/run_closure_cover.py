"""Large-pile configuration coverage for the k<=6 closure argument.

Enumerates comps with k<=6 whose closure signature could differ from anything
in the s<=26 exhaustive run: large max pile M in {30,31} (both parities)
combined with all rest-pile patterns from {1,2,3,4,5,M} (incl. dup max).
Every distinct closure signature occurring for ANY k<=6 comp with a pile
>= 27 occurs here or in the s<=26 run (feature argument in NOTES).
"""
import itertools, collections
from closure import closure_check

def multisets(n, vals):
    """nonincreasing tuples of length n over vals"""
    out = []
    for combo in itertools.combinations_with_replacement(sorted(vals, reverse=True), n):
        out.append(tuple(combo))
    return out

sigs = collections.Counter()
fails = []
chk = 0

def signature(X):
    """(claim, children (kind, eff-offset)) - identifies the closure computation"""
    from law4 import law4
    from closure import children
    f = law4(X)
    ch = []
    for Y, sh in children(X):
        g = law4(Y)
        gy = law4(Y)
        # effective tau of child at parent's y: P(tau') 2 sits at y = tau'-sh
        if gy[0] == "P":
            eff = gy[1] - sh
        else:
            eff = None
        ch.append((gy[0], eff))
    return (f[0], tuple(sorted(ch)))

for M in (30, 31):
    for k in range(1, 7):
        if k == 1:
            cands = [(M,)]
        else:
            rests = multisets(k-1, (1,2,3,4,5,M))
            cands = [tuple(sorted((M,)+r, reverse=True)) for r in rests]
        for X in cands:
            ok, bad, ymax = closure_check(X)
            chk += 1
            sigs[signature(X)] += 1
            if not ok:
                fails.append((X, bad[:2]))

print("coverage comps checked:", chk)
print("distinct closure signatures:", len(sigs))
print("fails:", len(fails))
for X, b in fails[:20]:
    print("FAIL", X, b)
