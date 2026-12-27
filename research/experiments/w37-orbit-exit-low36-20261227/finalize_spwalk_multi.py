#!/usr/bin/env python3
"""Validate spwalk stdout for a given candidate set (scratch/orbit-exit-low-round35).
Adapted from tracked round34 finalize_spwalk.py. Every outside candidate MUST
hit literal tracked known1428; validate terminal mask, clean-room load2 and
literal membership in tracked known1428_hex.txt.
"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from collections import Counter
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
EXP = ROOT / 'research/experiments'
sys.path.insert(0, str(EXP / 'w37-3ovoid-plane-20261205'))
import wplane

ap = argparse.ArgumentParser()
ap.add_argument('--tag', required=True)
ap.add_argument('--candidates', required=True)
ap.add_argument('--stdout', required=True)
ap.add_argument('--stderr', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
geom = wplane.build(7)
lines = [tuple(sorted(int(p) for p in L)) for L in geom['iso_lines']]
cands = json.loads((HERE / a.candidates).read_text())['candidates'] if not Path(a.candidates).is_absolute() else json.loads(Path(a.candidates).read_text())['candidates']
known1428 = set(x.strip() for x in (EXP / 'w37-orbit-flips-round27-20261227/out/known1428_hex.txt').read_text().splitlines() if x.strip())
assert len(known1428) == 1428
# independent parse of stdout/stderr paths
def resolve(p):
    q = Path(p)
    return q if q.is_absolute() else HERE / q
rows = {}
for ln in resolve(a.stdout).read_text().splitlines():
    if not ln.startswith('SPWALK\t'):
        continue
    p = ln.split('\t')
    ci = int(p[1]); hit = int(p[2]); mx = int(p[3]); ms = float(p[4])
    term = [int(x) for x in p[5].split()]
    assert ci not in rows
    rows[ci] = dict(ci=ci, hit_step=hit, max_steps=mx, ms=ms, terminal_lines=term)
assert len(cands) == len(rows), (len(cands), len(rows))
out = []
misses = []
for ci, c in enumerate(cands):
    r = rows[ci]
    assert r['max_steps'] == 5000000
    m = sum(1 << l for l in r['terminal_lines']) if len(r['terminal_lines']) <= 400 else None
    valid_terminal = (len(r['terminal_lines']) == 100 and len(set(r['terminal_lines'])) == 100
                      and all(0 <= l < 400 for l in r['terminal_lines']))
    clean_load2 = False
    hexm = None
    in_known = False
    if valid_terminal:
        loads = [0] * 400
        for l in r['terminal_lines']:
            for p in lines[l]:
                loads[p] += 1
        clean_load2 = loads == [2] * 400 and m.bit_count() == 100
        hexm = f'{m:0100x}'
        in_known = hexm in known1428
    hit = r['hit_step'] > 0
    rec = dict(ci=ci, source=c['occurrences'][0]['source'], pair=c['occurrences'][0]['pair'],
               overlap=c['occurrences'][0]['overlap'], candidate_hex=c['U_hex'],
               profile_matches_known=c['profile_matches_known'], b_fixed=c['b_diag']['b_fixed'],
               hit_step=r['hit_step'], max_steps=r['max_steps'], walk_ms=r['ms'],
               terminal_valid=valid_terminal, terminal_cleanroom_load2=clean_load2,
               terminal_hex=hexm, terminal_in_tracked_known1428=in_known,
               classified_known_orbit=bool(hit and valid_terminal and clean_load2 and in_known))
    out.append(rec)
    if not rec['classified_known_orbit']:
        misses.append(rec)
hits = sorted(x['hit_step'] for x in out)
stderr = resolve(a.stderr).read_text()
wall = None
for tok in stderr.split():
    if tok.startswith('wall='):
        wall = float(tok.split('=', 1)[1])
res = dict(tag=a.tag, all_hit=(len(misses) == 0), counts=dict(covers=len(out), classified_known_orbit=sum(x['classified_known_orbit'] for x in out),
           misses=len(misses)), max_steps_cap=5000000, seed=180302, threads=16, wall_s=wall,
           hit_step_min=hits[0] if hits else None, hit_step_max=hits[-1] if hits else None,
           hit_step_median=hits[len(hits)//2] if hits else None,
           profile_counts=dict(Counter(','.join(x['profile_matches_known']) for x in out)),
           classification_sources=dict(Counter(x['source'] for x in out)),
           records=out, misses=misses)
resolve(a.out).write_text(json.dumps(res, indent=1) + '\n')
print('tag', a.tag, 'covers', len(out), 'classified known orbit', sum(x['classified_known_orbit'] for x in out), 'misses', len(misses))
if hits:
    print('hit steps min/median/max', hits[0], hits[len(hits)//2], hits[-1], 'wall_s', wall)
print('profile counts', res['profile_counts'], 'sources', res['classification_sources'])
print('misses', misses)
if misses:
    sys.exit(3)
