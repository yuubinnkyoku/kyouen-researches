import json, glob, itertools, os, sys, time
from collections import Counter
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix, csr_matrix

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, 'research/experiments/w37-3ovoid-plane-20261205'))
import wplane
geo = wplane.build(7)
geom_lines = geo['iso_lines']
A = np.zeros((400, 400), dtype=np.int8)
for li, L in enumerate(geom_lines):
    A[list(L), li] = 1
Y0 = set(int(x) for x in json.load(open(os.path.join(ROOT, 'research/experiments/w37-3ovoid-satcl-20261205/output/dual_q7_m2.json')))['solution'])

BASE = os.path.join(ROOT, 'research/experiments/w37-symmetric-m4-covers-20261226/output')
names = ['B_pseudo', 'p3_00', 'p3_01', 'p5_02']
new_c = {}
for n in names:
    j = json.load(open(os.path.join(BASE, n + '_inv_m4.json')))
    new_c[n] = set(int(x) for x in j['lines'])

# Known 12 Singer covers + 36 GSp transports from cover_analysis.json
ka = json.load(open(os.path.join(ROOT, 'research/experiments/w37-nonsinger-m4-20261226/output/cover_analysis.json')))
recs = ka['records']
print('known records', len(recs), 'keys sample', recs[0].keys())

sets = {}
sets.update({'new_C_' + n: new_c[n] for n in names})
sets.update({'new_D_' + n: set(range(400)) - new_c[n] for n in names})
for r in recs:
    rid = r['id']
    sets[rid] = set(int(x) for x in r['canonical_lines_sorted'])
print('total known m4 sets', len(sets))

def boolean_search(label, subset_names, limit=30):
    names_l = list(subset_names)
    k = len(names_l)
    # membership pattern bitmask per line
    pat = np.zeros(400, dtype=np.int64)
    for b, nm in enumerate(names_l):
        for l in sets[nm]:
            pat[l] |= (1 << b)
    pats = sorted(set(pat.tolist()))
    idx = {p: i for i, p in enumerate(pats)}
    M = len(pats)
    # incidence counts per point per pattern
    Bmat = np.zeros((400, M), dtype=np.int16)
    for l in range(400):
        col = idx[int(pat[l])]
        for p in geom_lines[l]:
            Bmat[p, col] += 1
    # quick check if any pattern row? solve MILP feasibility with objective small random to get a solution
    c = np.zeros(M)
    res = milp(c=c, integrality=np.ones(M), bounds=Bounds(0, 1),
               constraints=LinearConstraint(csr_matrix(Bmat), np.full(400, 2), np.full(400, 2)),
               options={'presolve': True, 'time_limit': limit})
    print(f'[{label}] k={k} patterns={M} status={res.status} msg={res.message[:80]} t={res.mip_node_count if hasattr(res,"mip_node_count") else ""}')
    if res.x is not None:
        chosen_pats = [pats[i] for i in range(M) if res.x[i] > 0.5]
        sel = set(l for l in range(400) if int(pat[l]) in chosen_pats)
        load = A[:, sorted(sel)].sum(axis=1)
        print('  solution size', len(sel), 'load hist', dict(sorted(Counter(load.tolist()).items())),
              'overlap Y0', len(sel & Y0), 'is_new_cover?', sel in sets.values())
        # describe which patterns selected: counts lines
        print('  selected patterns (bits)->lines:', [(bin(p), int((pat == p).sum())) for p in chosen_pats])
        return sel
    return None

# all Boolean functions of the 4 new C covers: enumerate 2^16
print('--- brute force all Boolean functions of 4 new C covers')
pat4 = np.zeros(400, dtype=np.int64)
for b, n in enumerate(names):
    for l in new_c[n]:
        pat4[l] |= (1 << b)
# counts points x pattern: for each pattern, load vector contribution
pats4 = sorted(set(pat4.tolist()))
print('patterns realized', len(pats4), [bin(p) for p in pats4])
# For each function f (bitmask over 16 patterns), compute load vector = sum selected pattern contribution.
# contribution per pattern = counts at each point (0..4)
contrib = {}
for p in range(16):
    v = np.zeros(400, dtype=np.int16)
    ls = [l for l in range(400) if pat4[l] == p]
    if ls:
        v = A[:, ls].sum(axis=1).astype(np.int16)
    contrib[p] = v
# meet in middle over 8+8 bits of function truth table maybe just brute 65536 x 400 = 26M, fine
# Represent load vector for each f as sum over p with f bit. Use DP over patterns incremental: 65536*400 int8? int16 ~52MB fine.
# Faster: build array of contributions Cmat[T,400] for T in 0..65535 via lowbit DP.
N = 1 << 16
# Use int16 accumulation; do loop over T with lowbit, memory 65536*400*2 = 52MB
loads = np.zeros((N, 400), dtype=np.int16)
for T in range(1, N):
    lb = T & -T
    p = lb.bit_length() - 1
    loads[T] = loads[T ^ lb] + contrib[p]
good = np.where(np.all(loads == 2, axis=1))[0]
print('2-cover truth tables among functions of 4 new C:', good.tolist())
for T in good[:20]:
    sel = set(l for l in range(400) if (T >> int(pat4[l])) & 1)
    print('  TT', hex(T), 'size', len(sel), 'overlapY0', len(sel & Y0), 'load ok', bool(np.all(A[:, sorted(sel)].sum(axis=1) == 2)))
# Also check complement of truth tables? Loads=6? 2-cover only.

print('--- MILP Boolean function over selected cover families')
for label, subset in [
    ('4newC', ['new_C_' + n for n in names]),
    ('4newC+4newD', ['new_C_' + n for n in names] + ['new_D_' + n for n in names]),
    ('8new+known12', ['new_C_' + n for n in names] + ['new_D_' + n for n in names] + [r['id'] for r in recs if r['id'].startswith('known_')]),
    ('all52known', list(sets.keys())),
]:
    boolean_search(label, subset, limit=20)
