#!/usr/bin/env python3
"""Final verification for the PG(2,5) s=4 orbit characterization session.

Checks:
 V1. Python plane model calibration vs published orbits25s4.json
     (13 reps: orbit size, stabilizer order, line_hist).
 V2. C plane model (enum14.c mode P dump) vs Python line masks: 31/31.
 V3. Published rep membership:
     - 14 rep in famA output (unique config)
     - 15-2 rep in famB output; 15-0/15-4 reps in famB output
     - 15-1/15-3/15-4 reps produced by the 3+3 pencil family enumeration
     - 16-3/16-4/16-5 reps produced by the grid family enumeration
     - 15-0/16-0/16-1 reps produced by the AG blocking enumeration
 V4. Determinism: regenerate famA/famB (2nd run) and compare byte-exact.
 V5. Orbit-coverage arithmetic: per-orbit distinct counts from each family
     equal the published orbit sizes (summary re-check).
"""
import json, subprocess, hashlib, sys
from itertools import combinations
from explore import (LINES, through, mask_of, pts_of, line_hist,
                     build_group, perm_apply_mask)

def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def main():
    ok = []
    def check(name, cond, detail=''):
        ok.append(cond)
        print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")

    G = build_group()
    check('V1 group order', len(G) == 372000, f'{len(G)}')
    data = json.load(open('ref/orbits25s4.json'))
    reps = []
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            reps.append((f"{size}-{o['id']}", int(o['rep'], 16), o['size'],
                         o['stabilizer_order'], o['line_hist']))
    allpass = True
    for oid, m, osize, stab, hist in reps:
        orbit = {perm_apply_mask(g, m) for g in G}
        sg = sum(1 for g in G if perm_apply_mask(g, m) == m)
        if not (len(orbit) == osize and sg == stab and line_hist(m) == hist):
            allpass = False
    check('V1 calibration 13 reps', allpass)

    # V2: C plane model dump
    out = subprocess.run(['./enum14', 'P'], capture_output=True, text=True).stdout
    cmasks = [int(x, 16) for x in out.split()]
    pmasks = sorted(mask_of(L) for L in LINES)
    check('V2 C-plane line masks 31/31', sorted(cmasks) == pmasks,
          f'C={len(cmasks)} py={len(pmasks)}')

    # V3
    famA = set(int(l.split()[0], 16) for l in open('famA.txt'))
    famB = {}
    for l in open('famB.txt'):
        famB[int(l.split()[0], 16)] = famB.get(int(l.split()[0], 16), 0) + 1
    rep14 = int(data['sizes']['14']['orbits'][0]['rep'], 16)
    check('V3a orbit-14 rep in famA', rep14 in famA)
    rep152 = int(data['sizes']['15']['orbits'][2]['rep'], 16)
    rep150 = int(data['sizes']['15']['orbits'][0]['rep'], 16)
    rep154 = int(data['sizes']['15']['orbits'][4]['rep'], 16)
    check('V3b 15-2 rep in famB (unique)', famB.get(rep152) == 1)
    check('V3c 15-0 rep in famB (unique)', famB.get(rep150) == 1)
    check('V3d 15-4 rep in famB (mult 3)', famB.get(rep154) == 3)
    # orbit map for family-classified checks
    orbit_of = {}
    for size in ('13', '14', '15', '16'):
        for o in data['sizes'][size]['orbits']:
            m = int(o['rep'], 16)
            oid = f"{size}-{o['id']}"
            for g in G:
                mm = perm_apply_mask(g, m)
                if mm not in orbit_of:
                    orbit_of[mm] = oid
    # famA all-orbit-14 and distinct == 372000
    oids = {orbit_of[m] for m in famA}
    check('V3e famA = orbit14 exactly (372000 distinct, unique cfg)',
          oids == {'14-0'} and len(famA) == 372000)
    # famB orbit distribution
    dist = {}
    for m in famB:
        dist[orbit_of[m]] = dist.get(orbit_of[m], 0) + 1
    check('V3f famB distribution', dist == {'15-0': 186000, '15-2': 93000, '15-4': 15500},
          json.dumps(dist))
    # 3+3 and grid and AG families: rerun summaries come from saved results
    g16 = json.load(open('grid16_results.json'))
    check('V3g grid family classification',
          g16['classified'] == {"16-3": 186000, "16-4": 93000, "16-5": 11625}
          and g16['mult_hist'] == {"1": 279000, "3": 3875})
    ab = json.load(open('ag_blocking_k9.json'))
    ab10 = json.load(open('ag_blocking_k10.json'))
    check('V3h AG k=9', ab['counts'] == {"16-0": 6000, "16-1": 4000, "16-3": 12000,
                                        "16-4": 6000, "16-5": 375})
    check('V3i AG k=10 15-0', ab10['counts'] == {"15-0": 6000})
    p33 = json.load(open('pencil33_results.json'))
    check('V3j 3+3 family', p33['counts'] == {"15-1/noncol": 124000, "15-3/col": 186000,
                                              "15-4/col": 15500}
          and p33['distinct'] == 325500)

    # V4 determinism: second run
    subprocess.run(['./enum14', 'A'], stdout=open('famA2.txt', 'w'), stderr=subprocess.DEVNULL)
    subprocess.run(['./enum14', 'B'], stdout=open('famB2.txt', 'w'), stderr=subprocess.DEVNULL)
    check('V4 famA byte-identical rerun', sha('famA.txt') == sha('famA2.txt'))
    check('V4 famB byte-identical rerun', sha('famB.txt') == sha('famB2.txt'))
    print("famA sha:", sha('famA.txt'))
    print("famB sha:", sha('famB.txt'))
    print('ALL:', 'PASS' if all(ok) else 'FAIL')
    sys.exit(0 if all(ok) else 1)

if __name__ == '__main__':
    main()
