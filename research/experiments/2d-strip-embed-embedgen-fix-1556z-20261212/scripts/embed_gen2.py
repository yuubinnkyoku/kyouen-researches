#!/usr/bin/env python3
# embed_gen2.py — fixed tight-box embedding face generator (closes K2202 open item 5).
#
# The published embed_gen.py restricts its "new" propagation to target faces
# inside the source board (ww <= a, bb <= max(a, srcb)), so dependent faces
# (tight box embedded into a LARGER face, translations being free) are never
# derived: it emits 21 faces instead of the published 83.
#
# This version removes that restriction: a tight box (ew, eh) propagates T to
# every audit face (w, b) with ew <= w and eh <= b. Baseline propagation is
# unchanged (source-board embedding only). Output format matches the
# published output/improved_faces.json field-for-field.
#
# Input: the 1520z kit's output/boxes.json (36 source witnesses + pub a=7).
# The 6 baseline published witnesses enter the baseline table only (their
# source boards), exactly as in the published embed_gen.py's EXTRA_PUB.
import json, os, sys

KIT = os.environ.get('KIT1520Z', os.path.join(os.path.dirname(__file__), '..', '2d-strip-embed-1520z-20261212'))
boxes_path = os.path.join(KIT, 'output', 'boxes.json')
if not os.path.exists(boxes_path):
    boxes_path = '/home/user/kit1520z/output/boxes.json'

W = json.load(open(boxes_path))

# baseline-only published witnesses (source boards; from the published
# embed_gen.py EXTRA_PUB list): (a, b, T) — (7,7)@14, (7,9)@16, (7,12)@18,
# (8,8)@15, (8,9)@17, (9,9)@16. Point sets are not needed for the baseline
# table (source-board embedding needs only the board size and T).
EXTRA_PUB = [(7, 7, 14), (7, 9, 16), (7, 12, 18), (8, 8, 15), (8, 9, 17), (9, 9, 16)]

MAXA = 41  # propagation bound (audit range is applied at the end)
W_MIN, W_MAX, B_MAX = 7, 17, 24

def canon(w, b):
    return (min(w, b), max(w, b))

baseline = {}
new = {}

def prop(table, key, T, src):
    if key not in table or T > table[key][0]:
        table[key] = (T, src)

# ---- baseline: source-board embedding for every witness ----
# boxes.json entries carry square source boards (a x a); the pub a=7 entry is
# (7,7)@14. EXTRA_PUB carries the non-square/other baselines.
for w in W['witnesses']:
    a, T = w['a'], w['T']
    for ww in range(a, MAXA):
        for bb in range(a, MAXA):
            prop(baseline, canon(ww, bb), T, w['source'] + ' src')
for (a, b, T) in EXTRA_PUB:
    # an a x b source board fits face (w,bb) iff (a<=w and b<=bb) or (b<=w and a<=bb)
    for ww in range(a, MAXA):
        for bb in range(b, MAXA):
            prop(baseline, canon(ww, bb), T, 'pub %dx%d src' % (a, b))
    for ww in range(b, MAXA):
        for bb in range(a, MAXA):
            prop(baseline, canon(ww, bb), T, 'pub %dx%d srcT' % (a, b))

# ---- new: tight-box embedding, NO source-size restriction (the fix) ----
# box (ew, eh) fits canonical face (w, b) with w <= b iff ew <= w and eh <= b
# (tightBoxes lists contain transpose pairs, so this covers both orientations).
for w in W['witnesses']:
    if str(w.get('source', '')).startswith('pub'):
        continue  # pub a=7 (7,7)@14: box == source board -> identical to baseline
    for (ew, eh) in w['tightBoxes']:
        for ww in range(max(ew, W_MIN), W_MAX + 1):
            for bb in range(max(eh, ww), B_MAX + 1):
                prop(new, (ww, bb), w['T'], (w['source'], (ew, eh)))

# ---- improved faces: audit range, new > baseline ----
faces = []
for (w, b) in sorted(new):
    if not (W_MIN <= w <= W_MAX and w <= b <= B_MAX):
        continue
    nT, (src, box) = new[(w, b)]
    bT = baseline.get((w, b), (0, None))[0]
    if nT > bT:
        faces.append({'face': [w, b], 'newLower': nT, 'baseline': bT,
                      'source': src, 'box': list(box)})

out = {'range': '7<=w<=17, w<=b<=24', 'count': len(faces), 'faces': faces}
json.dump(out, sys.stdout, indent=1)
print()
