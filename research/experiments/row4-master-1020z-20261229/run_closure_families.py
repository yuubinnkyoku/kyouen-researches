"""Balanced-family sweep for the k<=6 coverage argument.

Closes the magnitude gap between the exhaustive s<=36 run and the interior
runs (M in {30,31,...}): every k<=6 comp family (a copies of the max pile M,
rest from {1,2,3,4,5}) is closure-checked for EVERY M in 1..60.

Rationale (NOTES coverage section): the closure computation at X depends only
on (k, o, Lambda-class of core and of children cores, tau, child-existence
pattern). Exception Lambda classes involve only pile values 2 and 3, which
are fully realized at small s. Generic classes (values >= 4) depend only on j.
tau is swept: for a>=2 (dup-max families) tau is independent of M for fixed
rest pattern (a=2) or affine in M (a>=3); for a=1 (unique max) tau sweeps
with M. Hence sweeping M 1..60 over all rest patterns realizes every
(tau, class, existence-pattern) combination that occurs at ANY magnitude.
"""
import itertools, collections, time
from closure import closure_check

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

chk = 0; fails = []
t0 = time.time()
for k in range(1, 7):
    for a in range(1, k+1):
        b = k - a
        rests = multisets(b, (1, 2, 3, 4, 5)) if b > 0 else [()]
        for r in rests:
            for M in range(1, 61):
                if a > 1 and M == 1:
                    continue  # (1^k) handled at a=1 / all-ones
                X = tuple(sorted((M,)*a + r, reverse=True))
                ok, bad, ymax = closure_check(X)
                chk += 1
                if not ok:
                    fails.append((X, bad[:2]))
print("families sweep: checked", chk, "fails", len(fails), "time %.1fs" % (time.time()-t0))
for X, b in fails[:20]:
    print("FAIL", X, b)
