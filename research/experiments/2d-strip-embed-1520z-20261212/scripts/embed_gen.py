#!/usr/bin/env python3
# embed_gen.py — generate tight-box embedded witnesses for the improved faces,
# compute the naive-embedding baseline, and emit verify commands.
# Baseline(w,b) = max T over published witnesses embedded via SOURCE board only
# (a x a witness fits (w,b) iff a<=w and a<=b). New(w,b) = max over tight
# dihedral boxes. Report faces (w<=b, w>=7) where New > Baseline.
import json

W = json.load(open('/home/user/kyouen_fastlane/work/bbox/witnesses.json'))
# additional published witnesses (source boards only) for the baseline:
# (a, b, T, idxs on a x b board) — (7,7)@14, (7,9)@16, (7,12)@18, (8,8)@15, (8,9)@17, (9,9)@16
EXTRA_PUB = [
    {"a": 7, "b": 7, "T": 14, "w": [0,1,5,8,9,19,20,24,26,28,38,39,41,42]},
    {"a": 7, "b": 9, "T": 16, "w": []},  # witness exists (K2180); T=16 via source board
    {"a": 7, "b": 12, "T": 18, "w": []}, # K2180 SAT@18
    {"a": 8, "b": 8, "T": 15, "w": []},
    {"a": 8, "b": 9, "T": 17, "w": []},
    {"a": 9, "b": 9, "T": 16, "w": []},
]

def to_xy(idxs, a, b):
    return [(i // b, i % b) for i in idxs]

def dihedral(pts, a, d):
    q = []
    for (x, y) in pts:
        u, v = x, y
        if d & 1: u, v = v, u
        if d & 2: u = a - 1 - u
        if d & 4: v = a - 1 - v
        q.append((u, v))
    return q

def box_of(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs) - min(xs) + 1, max(ys) - min(ys) + 1)

# collect all witnesses with source boards and tight boxes
allw = []
for group in ('chain', 'extras', 'extras2'):
    for rec in W[group]:
        pts = to_xy(rec['w'], rec['a'], rec['a'])
        boxes = {}
        for d in range(8):
            q = dihedral(pts, rec['a'], d)
            b = box_of(q)
            boxes.setdefault(b, (d, q))
        allw.append({'group': group, 'a': rec['a'], 'T': rec['T'], 'pts': pts, 'boxes': boxes})
for rec in EXTRA_PUB:
    if rec['w']:
        pts = to_xy(rec['w'], rec['a'], rec['b'])
        boxes = {}
        for d in range(8):
            q = dihedral(pts, rec['a'], d)  # square-ish; transpose needs b too — only (7,7),(8,8),(9,9) are square
            b = box_of(q)
            boxes.setdefault(b, (d, q))
        allw.append({'group': 'pub', 'a': rec['a'], 'T': rec['T'], 'pts': pts, 'boxes': boxes, 'srcb': rec['b']})
    else:
        allw.append({'group': 'pub', 'a': rec['a'], 'T': rec['T'], 'pts': None, 'boxes': {}, 'srcb': rec['b']})

MAXA = 41
new = {}
baseline = {}
for r in allw:
    # baseline: source board embedding (a x srcb fits (w,b) iff a<=w, srcb<=b; and transpose)
    sa, sb = r['a'], r.get('srcb', r['a'])
    for (w, b) in ((sa, sb), (sb, sa)):
        for ww in range(w, MAXA):
            for bb in range(b, MAXA):
                key = (min(ww, bb), max(ww, bb))
                if key not in baseline or r['T'] > baseline[key][0]:
                    baseline[key] = (r['T'], f"{r['group']} src {sa}x{sb}")
    # new: tight boxes
    for (bx, by), (d, q) in r['boxes'].items():
        for ww in range(bx, r['a'] + 1 if bx <= r['a'] else MAXA):
            for bb in range(by, MAXA):
                if ww > r['a'] or bb > max(r['a'], r.get('srcb', r['a'])):
                    continue
                key = (min(ww, bb), max(ww, bb))
                if key not in new or r['T'] > new[key][0]:
                    new[key] = (r['T'], r['group'], r['a'], bx, by, d)

print("=== faces where tight-box embedding improves the naive baseline (w<=b, 7<=w<=17) ===")
improved = []
for key in sorted(new):
    w, b = key
    if not (7 <= w <= 17 and w <= b):
        continue
    nT = new[key][0]
    bT = baseline.get(key, (0,))[0]
    if nT > bT:
        improved.append((w, b, nT, bT, new[key]))
        print(f"cap({w},{b}) >= {nT}  (baseline {bT})  from {new[key][1]} a={new[key][2]} box=({new[key][3]},{new[key][4]}) d={new[key][5]}")

# emit embedded witness JSON for the improved faces (best witness each)
print()
print("=== embedded witnesses (indices on the face board) ===")
out = {}
for (w, b, nT, bT, info) in improved:
    T, group, a, bx, by, d = info
    src = next(r for r in allw if r['group'] == group and r['a'] == a and r['T'] == T)
    dd, q = src['boxes'][(bx, by)]
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    mn_x, mn_y = min(xs), min(ys)
    emb = [(x - mn_x, y - mn_y) for (x, y) in q]
    idxs = sorted(x * b + y for (x, y) in emb)
    assert len(idxs) == T and len(set(idxs)) == T
    assert all(0 <= x < w and 0 <= y < b for (x, y) in emb)
    out[f"{w}x{b}"] = {"face": [w, b], "T": T, "dihedral": dd, "source": f"{group} a={a}", "witness": idxs}
    print(f"({w},{b}) T={T}: {json.dumps(idxs)}")
json.dump(out, open('/home/user/kyouen_fastlane/work/bbox/embedded.json', 'w'), indent=1)
print("saved embedded.json")
