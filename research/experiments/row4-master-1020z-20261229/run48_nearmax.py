"""Near-max sweep for the k<=8 extension (args: k Mlo Mhi).

Comps with k piles drawn from {M-1,M} U {1,2,3,4,5}, M in [Mlo, Mhi]:
realizes every unique-max / dup-max / mixed pattern class at LARGE tau for
j=7,8 cores, closing the magnitude gap between exhaustive s<=36 and
unbounded magnitudes. Value-set rationale: generic core values (>=4)
affect the closure only through j and the (2,3)-counts, so ONE near-max
dup value plus the max realize all existence patterns (unique max, dup
max, dup nonmax near-max, plus all small-pile transitions).
"""
import itertools, sys, time
from closure48 import closure_check

k = int(sys.argv[1]); Mlo = int(sys.argv[2]); Mhi = int(sys.argv[3])

def multisets(n, vals):
    return list(itertools.combinations_with_replacement(sorted(vals, reverse=True), n))

chk = 0; fails = []
t0 = time.time()
for M in range(Mlo, Mhi + 1):
    vals = sorted(set(range(max(2, M - 1), M + 1)) | {1, 2, 3, 4, 5}, reverse=True)
    for r in multisets(k, vals):
        X = r
        if max(X) < M - 1:
            continue  # all-small: covered by RUN1/families
        ok, bad, ymax = closure_check(X)
        chk += 1
        if not ok:
            fails.append((X, bad[:2]))
print("near-max sweep k=%d M in [%d,%d]: checked %d fails %d time %.1fs" % (k, Mlo, Mhi, chk, len(fails), time.time() - t0))
for X, b in fails[:20]:
    print("FAIL", X, b)
