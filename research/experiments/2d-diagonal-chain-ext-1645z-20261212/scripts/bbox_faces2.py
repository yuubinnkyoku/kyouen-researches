#!/usr/bin/env python3
# bbox_faces2.py — face-lower-bound analysis for chain witnesses a=29..51
# (kit 2d-diagonal-chain-ext-1640z-20261212, fastlane).
# Method: identical to published bbox_faces.py (kit 2d-diagonal-chain-ext-
# 1555z-20261212): per-witness 8 dihedral bounding boxes; a witness embeds in
# face (w,b) iff some transform has x-extent <= w and y-extent <= b
# (translations free). For each improved face we emit the explicit embedded
# witness (indices on the face board) and verify it with the published
# independent determinant checker verify_witness.py (phase --verify).
# Baselines (all published witness families are considered):
#   (a) published 83-face table improved_faces.json (7<=w<=17, w<=b<=24)
#   (b) 1555z 44-face table (w 13..19, b 18..28)
#   (c) extras corpus a=19..40 (K2162, witness files byte-exact in input2/)
#   (d) chain a=18..28 (1555z kit witnesses)
#   (extras a=15..18 have T<=27 < extras(19)=31 and are dominated in the
#    audited range w>=19; noted for completeness)
import json, subprocess, sys, os

def to_xy(idxs, a): return [(i // a, i % a) for i in idxs]

def transform(pts, a, d):
    q = []
    for (x, y) in pts:
        u, v = x, y
        if d & 1: u, v = v, u
        if d & 2: u = a - 1 - u
        if d & 4: v = a - 1 - v
        q.append((u, v))
    return q

def bbox_of(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)

def fam(name, witnesses):
    # precompute (T, a, d, box) per witness
    recs = []
    for a, idxs in witnesses.items():
        pts = to_xy(idxs, a)
        for d in range(8):
            q = transform(pts, a, d)
            recs.append((len(idxs), a, d, bbox_of(q)))
    recs.sort(key=lambda r: -r[0])
    return {'name': name, 'recs': recs}

def best_fit(f, w, b):
    for (T, a, d, (ew, eh)) in f['recs']:
        if ew <= w and eh <= b:
            return (T, a, d, (ew, eh))
    return None

CHAIN_NEW = {}
for a in range(29, 52):
    j = json.load(open(f'output/extdiag_{a}x{a}_{a+7}.json'))
    assert j['T'] == a + 7 and j['witnessVerified']
    CHAIN_NEW[a] = j['witness']
CHAIN_OLD = {}
for a in range(18, 29):
    CHAIN_OLD[a] = json.load(open(f'kit/output/extdiag_{a}x{a}_{a+7}.json'))['witness']
# extras a=19..40: boxes only (precomputed from the published witness files,
# input/extras_boxes.json records T and the deduped dihedral boxes per a;
# box-fit baseline needs only T and boxes)
F_NEW = fam('chain29_51', CHAIN_NEW)
F_OLD = fam('chain18_28', CHAIN_OLD)
_ext_recs = []
for _a, _rec in json.load(open('input2/extras_boxes.json')).items():
    for (_bw, _bh) in _rec['boxes']:
        _ext_recs.append((_rec['T'], int(_a), None, (_bw, _bh)))
_ext_recs.sort(key=lambda r: -r[0])
F_EXT = {'name': 'extras', 'recs': _ext_recs}

pub83 = {}
for e in json.load(open('kit/input/published_improved_faces.json'))['faces']:
    pub83[tuple(e['face'])] = e['newLower']
t1555 = {}
for e in json.load(open('kit/output/faces_improved.json'))['faces']:
    t1555[tuple(e['face'])] = e['newLower']

def baseline(w, b):
    vals = []
    if (w, b) in pub83: vals.append((pub83[(w, b)], 'published 83-face table'))
    if (w, b) in t1555: vals.append((t1555[(w, b)], '1555z 44-face table'))
    e = best_fit(F_EXT, w, b)
    if e: vals.append((e[0], f"extras a={e[1]} box-fit"))
    c = best_fit(F_OLD, w, b)
    if c: vals.append((c[0], f"chain a={c[1]} (1555z) box-fit"))
    if not vals: return None, 'uncovered'
    mx = max(t for t, s in vals)
    return mx, '; '.join(f"{s}" for t, s in vals if t == mx)

improved = []
for w in range(19, 30):
    for b in range(28, 52):
        if w > b: continue
        base, note = baseline(w, b)
        if base is None: continue
        n = best_fit(F_NEW, w, b)
        if not n: continue
        T, a, d, (ew, eh) = n
        if T > base:
            improved.append({'face': [w, b], 'newLower': T, 'baseline': base,
                            'baseline_note': note, 'source': f'chain a={a}',
                            'box': [ew, eh], 'dihedral': d})

for e in improved:
    w, b = e['face']
    a = int(e['source'].split('=')[1])
    q = transform(to_xy(CHAIN_NEW[a], a), a, e['dihedral'])
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x0, y0 = min(xs), min(ys)
    emb = sorted((x - x0) * b + (y - y0) for (x, y) in q)
    assert all(0 <= i < w * b for i in emb)
    assert len(set(emb)) == len(emb)
    e['witness'] = emb

os.makedirs('output', exist_ok=True)
with open('output/faces_improved2.json', 'w') as f:
    json.dump({'count': len(improved), 'faces': improved}, f, indent=1)
    f.write('\n')

# write fw2 files
for e in improved:
    w, b = e['face']; T = e['newLower']
    with open(f"output/fw2_{w}x{b}_{T}.json", 'w') as f:
        json.dump({'a': w, 'b': b, 'T': T, 'status': 'SAT',
                   'method': f"embedding of {e['source']} (box {e['box']}, dihedral {e['dihedral']}) into {w}x{b}",
                   'witness': e['witness'], 'witnessVerified': None}, f, indent=1)
        f.write('\n')

print(f"improved faces: {len(improved)}")
for e in improved:
    print(f"cap({e['face'][0]},{e['face'][1]}) >= {e['newLower']}  (was {e['baseline']})  {e['source']} box={e['box']}")
