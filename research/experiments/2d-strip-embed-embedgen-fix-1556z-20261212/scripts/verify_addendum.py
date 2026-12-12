#!/usr/bin/env python3
# verify_addendum.py — third-party verification of the 1530z addendum axes A1/A2
# for the 1520z strip embed kit (K2202), from the 1545z xcheck lane's
# independent code base (Fraction circumcenter predicate, own rectangle
# dihedral routine, own closure).
#  A1: extras2 a=32 T=49 tight box is (31,32)/(32,31) — NOT square (erratum
#      vs the kit README/K2202 prose "他は正方形").
#  A2: the 6 baseline witnesses' tight boxes are all source-board-sized and
#      add ZERO faces to the 83-face closure (42-box closure == 36-box closure).
import json, os
from fractions import Fraction
from itertools import combinations
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

import sys
HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.environ.get('KIT1520Z', os.path.join(HERE, '..', '..', '2d-strip-embed-1520z-20261212'))
if not os.path.exists(os.path.join(KIT, 'output', 'boxes.json')):
    KIT = '/home/user/kit1520z'
FIX = os.path.join(HERE, '..')
INP = os.path.join(FIX, 'inputs')

# ---- independent forbidden predicate (Fraction circumcenter) ----
def circle3(p1, p2, p3):
    (ax, ay), (bx, by), (cx, cy) = p1, p2, p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None
    a2 = ax * ax + ay * ay; b2 = bx * bx + by * by; c2 = cx * cx + cy * cy
    ux = Fraction(a2 * (by - cy) + b2 * (cy - ay) + c2 * (ay - by), d)
    uy = Fraction(a2 * (cx - bx) + b2 * (ax - cx) + c2 * (bx - ax), d)
    r2 = (ux - ax) ** 2 + (uy - ay) ** 2
    return ux, uy, r2

def cross3(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def forbidden(p1, p2, p3, p4):
    if cross3(p1, p2, p3) == 0 and cross3(p1, p2, p4) == 0:
        return True
    c = circle3(p1, p2, p3)
    if c is None:
        return False
    ux, uy, r2 = c
    return (p4[0] - ux) ** 2 + (p4[1] - uy) ** 2 == r2

def verify_pts(pts):
    bad = 0
    for quad in combinations(range(len(pts)), 4):
        if forbidden(*(pts[i] for i in quad)):
            bad += 1
    return bad

def to_xy(idxs, b):
    # column-major: index = x * b + y  (a columns of height b)
    return [(i // b, i % b) for i in idxs]

def rect_dihedral_boxes(pts, a, b):
    # 8 transforms of the a x b rectangle (incl. transpose to b x a)
    boxes = set()
    for d in range(8):
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u          # transpose (board becomes b x a)
            if d & 2: u = (b - 1 if d & 1 else a - 1) - u
            if d & 4: v = (a - 1 if d & 1 else b - 1) - v
            q.append((u, v))
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        boxes.add((max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return sorted(boxes)

report = {'check': 'X1530z_addendum_thirdparty', 'ts': now(), 'A1': {}, 'A2': {}, 'closure42': {}, 'result': None}
ok_all = True

# ================= A1: extras2 a=32 tight box =================
d = json.load(open(os.path.join(INP, 'extras_32x32.json')))
a, T, idxs = d['a'], d['T'], d['witness']
pts = to_xy(idxs, a)
bad = verify_pts(pts)
boxes = rect_dihedral_boxes(pts, a, a)
a1_ok = bad == 0 and boxes == [(31, 32), (32, 31)]
report['A1'] = {'witness': 'extras2 a=32 T=49', 'forbidden': bad, 'boxes': [list(b) for b in boxes],
                'expected': [[31, 32], [32, 31]], 'not_square': (31, 32) in boxes, 'pass': a1_ok}
print('A1 extras2 a=32 T=49: forbidden=%d boxes=%s -> %s (erratum confirmed: NOT square)' % (bad, boxes, 'PASS' if a1_ok else 'FAIL'))
ok_all &= a1_ok
# cross-read the kit's own bbox_report.txt
line = [l for l in open(os.path.join(KIT, 'output', 'bbox_report.txt')) if l.startswith('extras2 a=32')]
cross = line[0].strip() if line else 'MISSING'
report['A1']['bbox_report_line'] = cross
print('   kit bbox_report.txt line: %s' % cross)

# ================= A2: 6 baseline witnesses =================
baselines = [
    ('(7,7)@14',  os.path.join(INP, 'cal_77_14.json'), 7, 7, 14),
    ('(7,9)@16',  os.path.join(INP, 'cp5_7x9_16.json'), 7, 9, 16),
    ('(7,12)@18', os.path.join(INP, 'cp5_7x12_18.json'), 7, 12, 18),
    ('(8,8)@15',  os.path.join(INP, 'ext88_8x8_15.json'), 8, 8, 15),
    ('(8,9)@17',  os.path.join(INP, 'cp5_8x9_17.json'), 8, 9, 17),
    ('(9,9)@16',  os.path.join(INP, 'extdiag_9x9_16.json'), 9, 9, 16),
]
base_boxes = {}
a2_ok = True
for (label, path, a, b, T) in baselines:
    d = json.load(open(path))
    idxs = d['witness']
    assert d['T'] == T and d['a'] == a and d.get('b', a) == b, label
    pts = to_xy(idxs, b)
    assert len(pts) == T and len(set(pts)) == T, label
    bad = verify_pts(pts)
    boxes = rect_dihedral_boxes(pts, a, b)
    expected = sorted({(a, b), (b, a)})
    src_sized = boxes == expected
    base_boxes[label] = (a, b, T, boxes)
    entry = {'forbidden': bad, 'boxes': [list(x) for x in boxes], 'source_board_sized': src_sized,
             'expected': [list(x) for x in expected]}
    report['A2'][label] = entry
    print('A2 %-10s forbidden=%d boxes=%s source-sized=%s' % (label, bad, boxes, src_sized))
    a2_ok &= (bad == 0 and src_sized)
ok_all &= a2_ok

# ================= closure-42 vs closure-36 (A2 second half) =================
# Rebuild the closure with the 36 source boxes PLUS the 6 baseline boxes and
# verify the improved-face list is still exactly the published 83.
W = json.load(open(os.path.join(KIT, 'output', 'boxes.json')))
EXTRA_PUB = [(7, 7, 14), (7, 9, 16), (7, 12, 18), (8, 8, 15), (8, 9, 17), (9, 9, 16)]
MAXA = 41
W_MIN, W_MAX, B_MAX = 7, 17, 24
def canon(w, b): return (min(w, b), max(w, b))
baseline = {}; new = {}
def prop(table, key, T, src):
    if key not in table or T > table[key][0]:
        table[key] = (T, src)
for w in W['witnesses']:
    a, T = w['a'], w['T']
    for ww in range(a, MAXA):
        for bb in range(a, MAXA):
            prop(baseline, canon(ww, bb), T, w['source'] + ' src')
for (a, b, T) in EXTRA_PUB:
    for ww in range(a, MAXA):
        for bb in range(b, MAXA):
            prop(baseline, canon(ww, bb), T, 'pub %dx%d src' % (a, b))
    for ww in range(b, MAXA):
        for bb in range(a, MAXA):
            prop(baseline, canon(ww, bb), T, 'pub %dx%d srcT' % (a, b))
box_sources = []
for w in W['witnesses']:
    if str(w.get('source', '')).startswith('pub'):
        continue
    for (ew, eh) in w['tightBoxes']:
        box_sources.append((w['T'], w['source'], (ew, eh)))
# the fix under test: baseline boxes join the new-propagation (42-box closure)
for (label, (a, b, T, boxes)) in base_boxes.items():
    for (ew, eh) in boxes:
        box_sources.append((T, 'base ' + label, (ew, eh)))
for (T, src, (ew, eh)) in box_sources:
    for ww in range(max(ew, W_MIN), W_MAX + 1):
        for bb in range(max(eh, ww), B_MAX + 1):
            prop(new, (ww, bb), T, (src, (ew, eh)))
faces42 = []
for (w, b) in sorted(new):
    if not (W_MIN <= w <= W_MAX and w <= b <= B_MAX):
        continue
    nT, (src, box) = new[(w, b)]
    bT = baseline.get((w, b), (0, None))[0]
    if nT > bT:
        faces42.append({'face': [w, b], 'newLower': nT, 'baseline': bT, 'source': src, 'box': list(box)})
pub = json.load(open(os.path.join(KIT, 'output', 'improved_faces.json')))
pub_faces = {(f['face'][0], f['face'][1]): (f['newLower'], f['baseline']) for f in pub['faces']}
my42 = {(f['face'][0], f['face'][1]): (f['newLower'], f['baseline']) for f in faces42}
closure_ok = pub_faces == my42
report['closure42'] = {'published_count': pub['count'], 'closure42_count': len(faces42),
                       'set_and_values_match': closure_ok,
                       'pub_only': sorted(set(pub_faces) - set(my42)),
                       'c42_only': sorted(set(my42) - set(pub_faces))}
print('closure-42: published=%d closure42=%d match=%s' % (pub['count'], len(faces42), closure_ok))
print('  pub_only=%s c42_only=%s' % (report['closure42']['pub_only'], report['closure42']['c42_only']))
ok_all &= closure_ok

report['result'] = 'PASS' if ok_all else 'FAIL'
outp = os.path.join(HERE, '..', 'output', 'verify_addendum_output.json')
json.dump(report, open(outp, 'w'), indent=1)
print('RESULT:', report['result'])
