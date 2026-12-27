import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from lib_residual import analyze, load_masks, R40
import json

A = analyze()
cand = A['cand']
lines = A['lines']
pvs = [j for j, l in A['pair_vars']]
svs = [j for j, l in A['sing_vars']]
nvs = [j for j, l in A['neut_vars']]
pvar_to_idx = {j: i for i, j in enumerate(pvs)}
masks = load_masks()
print('masks', len(masks))
# Check mask variable extraction consistency against demand equations
sel_rows = []
for lab, m in masks:
    sel = set(j for j in range(372) if (m >> cand[j]) & 1)
    sel_rows.append((lab, m, sel))

# Verify loads from candidates plus anchor
anchor = A['meta']['anchor_lines']
# anchor points
tc = collections.Counter()
for lab, m, sel in sel_rows:
    loads = collections.Counter()
    for j in sel:
        for p in lines[cand[j]]:
            loads[p] += 1
    for l in anchor:
        for p in lines[l]:
            loads[p] += 1
    tc[tuple(sorted(set(loads.get(p, 0) for p in range(400))))] += 1
print('full loads sets across masks', tc)

# group by P and singleton subset
byP = collections.defaultdict(collections.Counter)
for lab, m, sel in sel_rows:
    P = tuple(sorted(pvar_to_idx[j] for j in sel if j in pvar_to_idx))
    S = frozenset(j for j in sel if j in set(svs))
    byP[P][S] += 1
mult = collections.Counter()
for P, c in byP.items():
    for S, v in c.items():
        mult[v] += 1
print('number of P subsets with models', len(byP))
print('multiplicity of (P,singleton-subset) among known models:', dict(sorted(mult.items())))
for P, c in sorted(byP.items(), key=lambda kv: len(kv[0])):
    print('P', P, 'k', len(P), 'models', sum(c.values()), 'distinct singleton sets', len(c), 'mult hist', dict(sorted(collections.Counter(c.values()).items())))
# Distribution of singleton subsets per endpoint choices across models for P=0 and P={0}
# Check which singleton vars appear
for P in [(), (0,), (0,1), (0,2)]:
    c = byP.get(P, {})
    allS = set().union(*c.keys()) if c else set()
    print('P', P, 'singleton vars used', len(allS), 'of 144')
