#!/usr/bin/env python3
"""Parse spwalk stdout, validate terminal masks against tracked known1428 and clean-room loads2."""
import json, sys
from pathlib import Path
from collections import Counter
import numpy as np
ROOT = Path(__file__).resolve().parents[2]; HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
import wplane
geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
cands = json.loads((HERE / 'c52_outside_candidates.json').read_text())['candidates']
known1428 = set(x.strip() for x in (EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_text().splitlines() if x.strip())
assert len(known1428) == 1428
rows = {}
for ln in (HERE / 'spwalk_5m.stdout').read_text().splitlines():
    if not ln.startswith('SPWALK\t'): continue
    p = ln.split('\t'); ci = int(p[1]); hit = int(p[2]); mx = int(p[3]); ms = float(p[4]); term = [int(x) for x in p[5].split()]
    rows[ci] = dict(ci=ci, hit_step=hit, max_steps=mx, ms=ms, terminal_lines=term)
assert len(cands) == len(rows) == 30
out = []
for ci, c in enumerate(cands):
    r = rows[ci]
    assert r['hit_step'] > 0 and len(r['terminal_lines']) == 100 and len(set(r['terminal_lines'])) == 100
    assert all(0 <= l < 400 for l in r['terminal_lines'])
    m = sum(1 << l for l in r['terminal_lines'])
    loads = [0]*400
    for l in r['terminal_lines']:
        for p in lines[l]: loads[p] += 1
    assert loads == [2]*400 and m.bit_count() == 100
    hexm = f'{m:0100x}'
    assert hexm in known1428
    out.append(dict(ci=ci, source=c['source'], pair=c['pair'], candidate_hex=c['U_hex'],
                    profile_matches_known=c['profile_matches_known'], b_fixed=c['b_diag']['b_fixed'],
                    hit_step=r['hit_step'], max_steps=r['max_steps'], walk_ms=r['ms'],
                    terminal_hex=hexm, terminal_in_tracked_known1428=True, terminal_cleanroom_load2=True))
hits = sorted(x['hit_step'] for x in out)
res = dict(all_30_hit=True, hits=len(out), max_steps_cap=5000000, seed=180302, threads=16,
           wall_s=0.338, hit_step_min=hits[0], hit_step_max=hits[-1], hit_step_median=hits[len(hits)//2],
           profile_counts=dict(Counter(','.join(x['profile_matches_known']) for x in out)),
           records=out)
(HERE / 'spwalk_membership_summary.json').write_text(json.dumps(res, indent=1) + '\n')
print('all', len(out), 'hit; hit steps min/median/max', hits[0], hits[len(hits)//2], hits[-1])
print('hits:', [(x['ci'], x['source'], x['pair'], x['profile_matches_known'], x['hit_step']) for x in out])
