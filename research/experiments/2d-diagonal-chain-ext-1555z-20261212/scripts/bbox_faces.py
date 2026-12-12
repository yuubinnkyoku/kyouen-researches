#!/usr/bin/env python3
# bbox_faces.py — face-lower-bound analysis for the new chain witnesses
# (a=18..28, kit 2d-diagonal-chain-ext-1555z-20261212).
# Method: identical to the published bbox_analyze.py (kit
# 2d-strip-embed-1520z-20261212): per-witness 8 dihedral bounding boxes,
# a witness embeds in face (w,b) iff some transform has x-extent <= w and
# y-extent <= b. For each improved face we emit the explicit embedded
# witness (indices on the face board) and verify it with the published
# independent determinant checker verify_witness.py.
# Baselines: (a) faces in published improved_faces.json (83-face table,
# range 7<=w<=17, w<=b<=24) -> its newLower; (b) unlisted in-range faces
# -> naive-embedding value of the published extras corpus (documented
# per-face in baseline_note); (c) w=19 faces (outside published range)
# -> extras a=19 (T=31, box 19x19) embedding.
import json, subprocess, sys, os

CHAIN = {
18: [0,1,5,19,20,47,48,51,57,59,72,93,94,98,108,117,121,130,132,136,147,179,186,194,230],
19: [0,1,5,20,21,49,50,53,60,62,76,98,99,103,114,123,127,137,139,143,155,188,196,204,242,270],
20: [0,1,5,21,22,51,52,55,63,65,80,99,103,104,108,120,129,133,144,146,150,163,197,206,214,254,284],
21: [0,1,5,22,23,53,54,57,66,68,84,103,108,109,113,126,135,139,151,153,157,171,206,209,216,224,266,298],
22: [0,1,5,23,24,55,56,59,69,71,88,107,113,114,118,132,141,145,158,160,164,179,197,215,218,226,234,278,312],
23: [0,1,5,24,25,57,58,61,72,74,92,111,118,119,123,138,147,151,165,167,171,187,205,224,227,236,244,290,326,423],
24: [0,1,5,25,26,59,60,63,75,77,96,115,123,124,128,144,153,157,172,174,178,195,213,233,236,246,254,302,340,407,441],
25: [0,1,5,26,27,61,62,65,78,80,100,119,128,129,133,150,159,163,179,181,185,203,221,242,245,256,264,314,349,354,423,459],
26: [0,1,5,27,28,63,64,67,81,83,104,123,133,134,138,156,165,169,186,188,192,211,229,251,254,266,274,326,362,368,439,465,477],
27: [0,1,5,28,29,65,66,69,84,86,108,127,138,139,143,162,171,175,193,195,199,219,237,260,263,276,284,296,338,375,382,455,482,495],
28: [0,1,5,29,30,55,67,68,71,87,89,112,131,143,144,148,168,177,181,200,202,206,227,245,269,272,286,294,306,350,388,396,471,499,513],
}

# published current-best table (improved_faces.json, 83 faces) for in-range faces
pub = {}
with open('input/published_improved_faces.json') as f:
    for e in json.load(f)['faces']:
        pub[tuple(e['face'])] = e['newLower']

# baselines for faces NOT in the published table (naive embedding of the
# published extras corpus, K2162 table a=15..40):
#   (16,b>=16): extras a=16 T=25 box 15x16 -> 25
#   (17,b>=17): extras a=17 T=27 box 17x17 -> 27
#   (19,b>=19): extras a=19 T=31 box 19x19 -> 31
def baseline(w, b):
    key = (w, b)
    if key in pub:
        return pub[key], 'published improved_faces.json newLower'
    if w == 16 and b >= 16:
        return 25, 'extras a=16 (T=25, box 15x16) naive embedding (face not in published 83-table: K2202 best == baseline)'
    if w == 17 and b >= 17:
        return 27, 'extras a=17 (T=27, box 17x17) naive embedding (face not in published 83-table: K2202 best == baseline)'
    if w == 19 and b >= 19:
        return 31, 'extras a=19 (T=31, box 19x19) naive embedding (w=19 outside published range 7..17)'
    return None, 'uncovered'

def to_xy(idxs, a):
    return [(i // a, i % a) for i in idxs]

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

# candidate faces to audit: w in 13..19, b in 18..28 (w<=b)
FACES = [(w, b) for w in range(13, 20) for b in range(18, 29) if w <= b]

improved = []
for (w, b) in FACES:
    base, note = baseline(w, b)
    if base is None:
        continue
    best = None
    for a in sorted(CHAIN):
        idxs = CHAIN[a]
        T = len(idxs)
        if T <= base:
            continue
        for d in range(8):
            q = transform(to_xy(idxs, a), a, d)
            ew, eh = bbox_of(q)
            if ew <= w and eh <= b:
                if best is None or T > best[0]:
                    best = (T, a, d, (ew, eh), q)
    if best is None:
        continue
    T, a, d, (ew, eh), q = best
    improved.append({'face': [w, b], 'newLower': T, 'baseline': base,
                     'baseline_note': note, 'source': f'chain a={a}',
                     'box': [ew, eh], 'dihedral': d})

# emit embedded witnesses on face boards + verify
frontier = []
for e in improved:
    w, b = e['face']
    a = int(e['source'].split('=')[1])
    q = transform(to_xy(CHAIN[a], a), a, e['dihedral'])
    xs = [p[0] for p in q]; ys = [p[1] for p in q]
    x0, y0 = min(xs), min(ys)
    emb = sorted((x - x0) * b + (y - y0) for (x, y) in q)
    assert all(0 <= i < w * b for i in emb)
    assert len(set(emb)) == len(emb)
    e['witness'] = emb
    frontier.append(e)

os.makedirs('output', exist_ok=True)
with open('output/faces_improved.json', 'w') as f:
    json.dump({'count': len(improved), 'faces': improved}, f, indent=1)
    f.write('\n')

# verify each embedded witness with the published independent checker
results = []
for e in improved:
    w, b = e['face']
    T = e['newLower']
    path = f"output/fw_{w}x{b}_{T}.json"
    with open(path, 'w') as f:
        json.dump({'a': w, 'b': b, 'T': T, 'status': 'SAT',
                   'method': f"embedding of {e['source']} (box {e['box']}, dihedral {e['dihedral']}) into {w}x{b}",
                   'witness': e['witness'], 'witnessVerified': None}, f, indent=1)
        f.write('\n')
    r = subprocess.run(['python3', 'scripts/verify_witness.py', str(w), str(b), str(T), '--file', path],
                       capture_output=True, text=True)
    verdict = json.loads(r.stdout)
    e['witnessVerified'] = verdict['verdict'] == 'WITNESS-OK'
    results.append({'face': e['face'], 'T': T, 'verdict': verdict['verdict'],
                    'forbiddenQuads': verdict['forbiddenQuads']})
with open('output/verify_frontier.json', 'w') as f:
    json.dump({'count': len(results), 'allOK': all(r['verdict'] == 'WITNESS-OK' for r in results),
               'results': results}, f, indent=1)
    f.write('\n')

print(f"improved faces: {len(improved)}")
for e in improved:
    print(f"cap({e['face'][0]},{e['face'][1]}) >= {e['newLower']}  (was {e['baseline']})  {e['source']} box={e['box']} verified={e['witnessVerified']}")
print("all verified:", all(e['witnessVerified'] for e in improved))
