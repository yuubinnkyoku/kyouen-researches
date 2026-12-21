#!/usr/bin/env python3
# K1434 addendum: t=10 (=q+2) exhaustive check at q=8. The affine t-set of max size
# inside a regular hyperoval is the fully-affine hyperoval itself (k=q+1 class).
import sys, itertools
from math import comb
src = __file__.rsplit('t10_check.py',1)[0]
ns = {'__name__': 'm'}
code = open(src + 'nc_t_census.py').read().split("if __name__")[0]
exec(code, ns)
hyps = []
for line in open(sys.argv[1]):
    line = line.strip()
    if line: hyps.append(sorted(int(v) for v in line.split()))
assert len(hyps) == 32704
t = 10
counted = 0; mult = {}
for h in hyps:
    nuc, conic, ker = ns['find_nucleus'](h)
    if nuc >= 64: continue
    A = tuple(sorted(p for p in conic if p < 64))
    for S in itertools.combinations(A, t-1):
        key = ns['pack']((nuc,) + S)
        mult[key] = mult.get(key, 0) + 1; counted += 1
ok = (counted == 12544 and len(mult) == 12544 and max(mult.values()) == 1
      and counted == 12544*comb(9,9) + 16128*comb(7,9))
print(f"t=10 counted={counted} unique={len(mult)} max_multiplicity={max(mult.values())}")
print("T10 ALL=PASS" if ok else "T10 FAIL")
sys.exit(0 if ok else 1)
