#!/usr/bin/env python3
# x4_faces.py — X4: 独立検証 of 主張2 (tight bboxes) and 主張3 (44 face improvements).
# Own code: Fraction circumcircle predicate (same as indep_check.py), dihedral
# bbox recomputation, embedding provenance check against the chain witnesses.
import json
from fractions import Fraction
from itertools import combinations

def collinear3(p, q, r):
    return (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0]) == 0

def on_circle(p, q, r, s):
    ax, ay = p; bx, by = q; cx, cy = r
    d = 2 * (ax*(by-cy) + bx*(cy-ay) + cx*(ay-by))
    if d == 0: return None
    ux = ((ax*ax+ay*ay)*(by-cy) + (bx*bx+by*by)*(cy-ay) + (cx*cx+cy*cy)*(ay-by))
    uy = ((ax*ax+ay*ay)*(cx-bx) + (bx*bx+by*by)*(ax-cx) + (cx*cx+cy*cy)*(bx-ax))
    ccx, ccy = Fraction(ux, d), Fraction(uy, d)
    return (ccx-s[0])**2 + (ccy-s[1])**2 == (ccx-ax)**2 + (ccy-ay)**2

def forbidden4(p, q, r, s):
    pts = [p, q, r, s]
    for tri in combinations(range(4), 3):
        a, b, c = (pts[i] for i in tri)
        if not collinear3(a, b, c):
            fourth = [pts[i] for i in range(4) if i not in tri][0]
            return on_circle(a, b, c, fourth)
    return True

def witness_ok(w, a, b):
    pts = []
    for idx in w:
        x, y = divmod(int(idx), b)
        if not (0 <= x < a and 0 <= y < b): return False, 'off-board'
        pts.append((x, y))
    if len(set(w)) != len(w): return False, 'dup'
    for quad in combinations(range(len(pts)), 4):
        if forbidden4(*(pts[i] for i in quad)): return False, 'forbidden'
    return True, 'ok'

def dihedral(pts, n, d):
    out = []
    for (x, y) in pts:
        u, v = x, y
        if d & 1: u, v = v, u
        if d & 2: u = (n-1) - u
        if d & 4: v = (n-1) - v
        out.append((u, v))
    return out

def tight_bbox(pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return (max(xs)-min(xs)+1, max(ys)-min(ys)+1)

# ---- load
chain = {}
for A in range(18, 29):
    doc = json.load(open(f'kit/output/extdiag_{A}x{A}_{A+7}.json'))
    chain[A] = [(x, y) for idx in doc['witness'] for x, y in [divmod(int(idx), A)]]

# ---- 主張2: tight dihedral bbox per chain witness
readme_box = {18:(13,18),19:(15,18),20:(15,20),21:(15,21),22:(15,22),23:(19,22),24:(19,24),25:(19,25),26:(19,25),27:(19,27),28:(19,28)}
bbox_ok = 0; bbox_bad = []
for A in range(18, 29):
    best = None
    for d in range(8):
        tp = dihedral(chain[A], A, d)
        w, h = tight_bbox(tp)
        if best is None or w*h < best[0]*best[1] or (w*h == best[0]*best[1] and (w,h) < best):
            best = (w, h)
    exp = readme_box[A]
    if best == exp: bbox_ok += 1
    else: bbox_bad.append((A, best, exp))
print(f'X4a tight bbox (min-area dihedral): OK={bbox_ok}/11 BAD={bbox_bad}')

# ---- 主張3: 44 faces
fi = json.load(open('kit/output/faces_improved.json'))
faces = fi['faces']
assert fi['count'] == len(faces) == 44
ok = 0; problems = []
# README table expectations: (w, b) -> newLower
readme_faces = {}
for w, rng, val in [(13, range(18,25), 25), (14, range(18,25), 25), (15, range(18,20), 26),
                    (15, [20], 27), (15, [21], 28), (15, range(22,25), 29),
                    (16, range(18,20), 26), (16, [20], 27), (16, [21], 28), (16, range(22,29), 29),
                    (17, [21], 28), (17, range(22,29), 29),
                    (19, range(25,27), 33), (19, [27], 34), (19, [28], 35)]:
    for b in rng: readme_faces[(w, b)] = val
seen = set()
for f in faces:
    w, b = f['face']
    seen.add((w, b))
    if readme_faces.get((w, b)) != f['newLower']:
        problems.append(f'face {(w,b)} newLower={f["newLower"]} readme={readme_faces.get((w,b))}')
    # witness validity on the face board
    good, why = witness_ok(f['witness'], w, b)
    if not good:
        problems.append(f'face {(w,b)} witness INVALID: {why}')
    if len(f['witness']) != f['newLower']:
        problems.append(f'face {(w,b)} len(witness)={len(f["witness"])} != newLower={f["newLower"]}')
    if f['newLower'] <= f['baseline']:
        problems.append(f'face {(w,b)} not an improvement: {f["newLower"]} <= {f["baseline"]}')
    # provenance: witness must be the claimed chain witness under dihedral f['dihedral'] + translation
    A = int(f['source'].split('=')[1])
    src = chain[A]
    src_t = dihedral(src, A, f['dihedral'])
    wpts = [(x, y) for idx in f['witness'] for x, y in [divmod(int(idx), b)]]
    dx = wpts[0][0] - src_t[0][0]; dy = wpts[0][1] - src_t[0][1]
    if any((p[0]+dx, p[1]+dy) != q for p, q in zip(src_t, wpts)):
        problems.append(f'face {(w,b)} provenance mismatch vs chain a={A} dihedral={f["dihedral"]}')
    ok += 1
missing = set(readme_faces) - seen
extra = seen - set(readme_faces)
if missing: problems.append(f'missing faces: {sorted(missing)}')
if extra: problems.append(f'extra faces: {sorted(extra)}')
print(f'X4b 44 faces: entries={len(faces)} readmeTableMatch={len(seen)==len(readme_faces) and not missing and not extra} problems={len(problems)}')
for p in problems[:10]: print('  PROBLEM:', p)

# ---- baseline cross-check vs published improved_faces.json
pub = json.load(open('kit/input/published_improved_faces.json'))
print('published_improved_faces type:', type(pub).__name__, 'keys:' if isinstance(pub, dict) else 'len:', (list(pub.keys())[:8] if isinstance(pub, dict) else len(pub)))
