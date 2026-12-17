#!/usr/bin/env python3
# verify_doubling.py — independent re-implementation (vantage 2), 2026-12-17 0530z
# Different algorithm from the Node script:
#  - classes are built by scanning ALL primitive centers w0 in [0,q0)^2 and
#    collecting lattice points P with |q0*P - w0|^2 = M (P-bbox scan),
#    instead of grouping representations by residues.
#  - ncut5 / ndiagMin use itertools.combinations over all 5-subsets
#    (no windowing, no pruning).
# Checks L1, L2, L3, L4 and the theorem bound on witness classes,
# for odd q0 in 3..31 (full) plus {81, 91, 99} (rep-grouping fallback,
# combinations-based ncut5).
import json, math, sys
from itertools import combinations
from math import gcd

def isqrt(n):
    if n < 0: return -1
    r = int(math.isqrt(n))
    while r*r > n: r -= 1
    while (r+1)*(r+1) <= n: r += 1
    return r

def scan_class(M, q0, w0):
    """all P in Z^2 with (q0*P - w0)^2 sum = M, by bbox scan"""
    cx, cy = w0[0]/q0, w0[1]/q0
    R = math.sqrt(M)/q0
    pts = []
    for x in range(math.floor(cx-R)-1, math.ceil(cx+R)+2):
        for y in range(math.floor(cy-R)-1, math.ceil(cy+R)+2):
            zx, zy = q0*x - w0[0], q0*y - w0[1]
            if zx*zx + zy*zy == M:
                pts.append((x, y))
    return sorted(pts)

def classes_by_scan(M, q0):
    """primitive classes via all centers w0 with gcd(w0x,w0y,q0)=1"""
    out = []
    seen = set()
    for wx in range(q0):
        for wy in range(q0):
            if gcd(gcd(wx, wy), q0) != 1: continue
            pts = scan_class(M, q0, (wx, wy))
            if len(pts) < 5: continue
            key = frozenset(pts)
            if key in seen: continue
            seen.add(key)
            out.append(((wx, wy), pts))
    return out

def reps(M):
    out = []
    r = isqrt(M)
    for x in range(0, r+1):
        y2 = M - x*x
        y = isqrt(y2)
        if y*y != y2: continue
        if x == 0: out += [(0, y), (0, -y)]
        elif y == 0: out += [(x, 0), (-x, 0)]
        else: out += [(x, y), (x, -y), (-x, y), (-x, -y)]
    return out

def classes_by_reps(M, q0):
    m = {}
    for (x, y) in reps(M):
        k = (x % q0, y % q0)
        m.setdefault(k, []).append((x, y))
    out = []
    for (kx, ky), rs in m.items():
        if gcd(gcd(kx, ky), q0) != 1: continue
        w0 = ((q0 - kx) % q0, (q0 - ky) % q0)
        pts = sorted(((x + w0[0])//q0, (y + w0[1])//q0) for (x, y) in rs)
        out.append((w0, pts))
    return out

def ncut5(pts):
    if len(pts) < 5: return float('inf')
    best = float('inf')
    for sub in combinations(pts, 5):
        xs = [p[0] for p in sub]; ys = [p[1] for p in sub]
        s = max(max(xs)-min(xs), max(ys)-min(ys)) + 1
        if s < best: best = s
    return best

def ndiag_min(pts):
    if len(pts) < 5: return float('inf')
    best = float('inf')
    for sub in combinations(pts, 5):
        us = [p[0]-p[1] for p in sub]; vs = [p[0]+p[1] for p in sub]
        s = max(max(us)-min(us), max(vs)-min(vs))
        if s < best: best = s
    return best

def doubled_direct(M, q0, wpp):
    cx, cy = wpp[0]/(2*q0), wpp[1]/(2*q0)
    R = math.sqrt(2*M)/(2*q0)
    pts = []
    for x in range(math.floor(cx-R)-1, math.ceil(cx+R)+2):
        for y in range(math.floor(cy-R)-1, math.ceil(cy+R)+2):
            zx, zy = 2*q0*x - wpp[0], 2*q0*y - wpp[1]
            if zx*zx + zy*zy == 2*M:
                pts.append((x, y))
    return sorted(pts)

def verify_class(M, q0, w0, pts, first=None):
    assert len(pts) >= 5
    # L1
    par = set(((p[0]-p[1]) % 2) for p in pts)
    assert len(par) == 1, ('L1', q0, M, w0)
    inE = (0 in par)
    assert inE == (((w0[0]+w0[1]) % 2) == 1), ('L1rule', q0, M, w0)
    # L2
    if inE: wpp = (w0[0]-w0[1], w0[0]+w0[1])
    else:   wpp = (w0[0]-w0[1]-q0, w0[0]+w0[1]-q0)
    assert gcd(gcd(wpp[0], wpp[1]), 2*q0) == 1, ('L2prim', q0, M, w0)
    assert (2*M - (wpp[0]**2 + wpp[1]**2)) % (2*q0) == 0, ('L2adm', q0, M, w0)
    if inE:
        dform = sorted(((p[0]-p[1])//2, (p[0]+p[1])//2) for p in pts)
    else:
        dform = sorted(((p[0]-p[1]-1)//2, (p[0]+p[1]-1)//2) for p in pts)
    ddir = doubled_direct(M, q0, wpp)
    assert dform == ddir, ('L2set', q0, M, w0)
    assert len(ddir) == len(pts), ('L2size', q0, M, w0)
    # L3 / L4
    n5 = ncut5(pts); nd = ndiag_min(pts); n5d = ncut5(ddir)
    assert n5d == nd//2 + 1, ('L3', q0, M, w0, n5d, nd)
    assert nd <= 2*n5 - 4, ('L4', q0, M, w0, nd, n5)
    if first is not None:
        assert n5d <= first - 1, ('THM', q0, M, w0, n5d, first)
    return {'w0': list(w0), 'size': len(pts), 'ncut5': n5, 'ndiagMin': nd, 'ncut5D': n5d}

def main():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    d = os.path.join(here, '..', 'data') + os.sep
    o = os.path.join(here, '..', 'outputs') + os.sep
    ft = json.load(open(d+'first-table-merged.json'))
    firstMap = {r['q0']: r['first'] for r in ft['rows']}
    node = json.load(open(o+'outputs-verify.json'))
    nodeW = {w['q0']: w for w in node['witnesses']}

    out = {'witnesses': [], 'allPass': True}
    # witness M per q0 from Node output (same M, independent class construction)
    for q0 in [3,5,7,9,11,13,15,17,19,21,23,25,27,29,31,81,91,99]:
        first = firstMap[q0]
        M = nodeW[q0]['witnessM']
        if isinstance(M, list): M = M[0]
        assert M % 2 == 1, ('TWO', q0)
        if q0 <= 31:
            cls = classes_by_scan(M, q0)
        else:
            cls = classes_by_reps(M, q0)
        recs = []
        for (w0, pts) in cls:
            if len(pts) < 5: continue
            recs.append(verify_class(M, q0, w0, pts, first))
        minN = min(r['ncut5'] for r in recs)
        assert minN == first, ('first mismatch', q0, minN, first)
        optD = min(r['ncut5D'] for r in recs if r['ncut5'] == first)
        allD = min(r['ncut5D'] for r in recs)
        # cross-check with Node (Node reports min over first-achieving classes)
        assert optD == nodeW[q0]['ncut5D_min'], ('Node/Py mismatch', q0, optD, nodeW[q0]['ncut5D_min'])
        if firstMap.get(2*q0) is not None:
            assert firstMap[2*q0] <= optD, ('lower bound violated', q0)
        out['witnesses'].append({'q0': q0, 'witnessM': M, 'first': first, 'ncut5D_min': optD,
                                 'ncut5D_allClasses': allD,
                                 'first2': firstMap.get(2*q0), 'method': 'scan' if q0 <= 31 else 'reps'})
        print(f'q0={q0:3d} M={M:11d} first={first:4d} ncut5D_min={optD:4d} allClassMin={allD:4d} first(2q0)={firstMap.get(2*q0)} OK', flush=True)

    # exhaustive small scan, independent: odd q0 3..15, odd M 5..8000, scan-based
    small = 0
    for q0 in [3,5,7,9,11,13,15]:
        for M in range(5, 8001, 2):
            if M % 4 == 3: continue
            for (w0, pts) in classes_by_scan(M, q0):
                if len(pts) < 5: continue
                verify_class(M, q0, w0, pts, None)
                small += 1
    out['smallScan'] = {'q0Range': '3..15 odd', 'MRange': '5..8000 odd', 'classesGE5': small}
    print('small scan classes:', small, 'OK')
    json.dump(out, open(o+'outputs-python.json', 'w'), indent=1)
    print('ALL PASS')

main()