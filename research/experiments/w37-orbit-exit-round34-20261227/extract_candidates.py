#!/usr/bin/env python3
"""Extract and clean-room validate all c=52 additional completions outside sampled orbit/literal.
Computes B-fixed diagnostics and exact skew-common-neighbour profile via clean-room wplane.
"""
from __future__ import annotations
import json, sys, time, hashlib
from pathlib import Path
from collections import Counter
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
sys.path.insert(0, str(EXP / 'w37-bminus-round24-20261227'))
import wplane
geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
through = geom['lines_through']
lp = np.load(EXP / 'w37-bminus-round24-20261227/out/line_perm_B.npy').astype(int)
assert np.array_equal(lp[lp], np.arange(400))
adj = [0]*400
for p in range(400):
    for l in through[p]:
        adj[l] |= sum(1 << m for m in through[p] if m != l)
assert all(a.bit_count() == 56 for a in adj)
def lines_of(m): return [l for l in range(400) if (m >> l) & 1]
def loads_manual(m):
    loads = [0]*400
    for l in lines_of(m):
        for p in lines[l]: loads[p] += 1
    return loads
def profile(m):
    L = lines_of(m); hist = Counter()
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            a, b = L[i], L[j]
            if (adj[a] >> b) & 1: continue
            hist[(adj[a] & adj[b] & m).bit_count()] += 1
    return {str(k): hist[k] for k in sorted(hist)}, sum(hist.values())
def b_diag(m):
    fixed = [l for l in range(400) if lp[l] == l]
    sel_fixed = sum(1 for l in fixed if (m >> l) & 1)
    mixed = both = neither = 0
    for l in range(400):
        if lp[l] > l:
            a = (m >> l) & 1; b = (m >> int(lp[l])) & 1
            if a != b: mixed += 1
            elif a: both += 1
            else: neither += 1
    return dict(selected_fixed_lines=sel_fixed, mixed_pairs=mixed, both_selected_pairs=both, neither_pairs=neither,
                b_fixed=(mixed == 0))
known_profiles = {
 'H_A': {'0':2356,'1':1664,'2':456,'3':72,'4':2},
 'H_B': {'0':2296,'1':1744,'2':476,'3':32,'4':2},
 'Y0_type': {'0':2422,'1':1592,'2':416,'3':104,'4':16},
}
# parse
val = EXP / 'w37-orbit-flips-round27-20261227/out/orbit_covers_main_validation.tsv'
orbit = {}
with val.open() as f:
    hdr = f.readline().rstrip('\n').split('\t')
    for ln in f:
        c = ln.rstrip('\n').split('\t'); d = dict(zip(hdr,c)); orbit[int(d['orbit_cover_id'])] = int(d['mask_hex'],16)
oc = json.loads((EXP / 'w37-bfixed-normalizer-closure-round17-20261226/out/orbit_closure.json').read_text())
known = [int(h,16) for h in oc['mask_hex']]
d = json.loads((HERE / 'results_c52.json').read_text())['results']
cands = []
seen = {}
for r in d:
    if not r['solutions']: continue
    for k, s in enumerate(r['solutions']):
        if s['classification'] == 'literal_known10080': continue
        U = int(s['U_hex'], 16)
        # clean-room checks
        L = lines_of(U); loads = loads_manual(U)
        checks = dict(size100=len(L)==100 and len(set(L))==100, load2_manual=loads==[2]*400,
                      raw_popcount=U.bit_count()==100,
                      not_in_sampled_orbit=U not in set(orbit.values()),
                      not_in_literal=U not in set(known))
        assert all(checks.values()), (r['source'], r['pair'], s['classification'], checks)
        if U not in seen:
            prof, npairs = profile(U)
            match = [nm for nm,p in known_profiles.items() if p == prof]
            rec = dict(source=r['source'], pair=r['pair'], overlap=r['overlap'], residual=s['X'], U_hex=f'{U:0100x}',
                       U_mask=str(U), sha256=hashlib.sha256(U.to_bytes(50,'little')).hexdigest(),
                       checks=checks, profile=prof, skew_pairs=npairs,
                       profile_matches_known=match, b_diag=b_diag(U))
            seen[U] = rec; cands.append(rec)
print('outside unique candidates', len(cands))
print('sources', Counter(c['source'] for c in cands))
print('profiles', Counter(json.dumps(c['profile'],sort_keys=True) for c in cands))
print('profile matches', Counter(tuple(c['profile_matches_known']) for c in cands))
print('B fixed', Counter(c['b_diag']['b_fixed'] for c in cands))
for c in cands:
    print(c['source'], c['pair'], c['U_hex'][:24], 'profile_match', c['profile_matches_known'], 'bd', c['b_diag'])
(HERE / 'c52_outside_candidates.json').write_text(json.dumps(dict(count=len(cands), candidates=cands), indent=1) + '\n')
(HERE / 'c52_outside_hex.txt').write_text('\n'.join(c['U_hex'] for c in cands) + '\n')
# hex format expected by spwalk: 100 hex digit masks? known1428_hex same. covers_hex likely one per line.
print('wrote', HERE / 'c52_outside_candidates.json')
