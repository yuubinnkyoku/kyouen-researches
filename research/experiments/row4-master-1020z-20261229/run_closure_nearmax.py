"""Near-max sweep for the k<=6 coverage argument (complements the balanced
families sweep). Comps with k<=6 piles drawn from {M-4..M} U {1,2,3,4,5},
M in 6..60: realizes every pattern class (unique-max / dup-max / dup-nonmax /
mixed, all small-pile transition types) at LARGE tau, closing the magnitude
gap between exhaustive s<=36 (all small-tau and boundary-interacting
patterns) and the interior runs.

Why sufficient (NOTES coverage): a closure computation is determined by
(claim kind, tau, children (kind, effective tau), toggle) with tau the only
unbounded parameter. Large tau (>= 14) forces the boundary region [0..3]
into the uniform deep pattern, and the near-threshold zones depend only on
RELATIVE offsets (fixed per pattern class), so verifying each class at the
largest swept tau covers all larger magnitudes (deep segment is uniform and
machine-verified at swept instances).
"""
import itertools, time
from closure import closure_check

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

chk = 0; fails = []
t0 = time.time()
for M in range(6, 61):
    vals = sorted(set(range(max(2, M-4), M+1)) | {1, 2, 3, 4, 5}, reverse=True)
    for k in range(1, 7):
        for r in multisets(k, vals):
            X = r  # already nonincreasing multiset over the value set
            if max(X) < M and not any(v >= M-4 for v in X):
                continue  # no near-max pile: covered by families sweep / RUN1
            ok, bad, ymax = closure_check(X)
            chk += 1
            if not ok:
                fails.append((X, bad[:2]))
print("near-max sweep: checked", chk, "fails", len(fails), "time %.1fs" % (time.time()-t0))
for X, b in fails[:20]:
    print("FAIL", X, b)
