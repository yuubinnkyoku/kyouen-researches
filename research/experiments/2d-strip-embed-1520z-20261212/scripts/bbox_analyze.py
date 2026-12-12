#!/usr/bin/env python3
# bbox_analyze.py — bounding-box tightening analysis of published diagonal witnesses.
# For each witness (a x a board, T points) compute the 8 dihedral bounding boxes,
# then for every face (w,b) with w<=a, b<=a record the best embeddable T.
# A witness embeds in (w,b) iff some dihedral transform has x-extent <= w and
# y-extent <= b (translations are free). Board symmetry cap(w,b)=cap(b,a).
# Output: per-witness minimal boxes + per-face best (witness, T) table.
import json, sys
from itertools import combinations

W = json.load(open('/home/user/kyouen_fastlane/work/bbox/witnesses.json'))

def to_xy(idxs, a):
    return [(i // a, i % a) for i in idxs]

def dihedral_boxes(pts, a):
    boxes = set()
    for d in range(8):
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = a - 1 - u
            if d & 4: v = a - 1 - v
            q.append((u, v))
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        boxes.add((max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return sorted(boxes)

def forbidden(p, q, r, s):
    rows = [[p[0]*p[0]+p[1]*p[1], p[0], p[1], 1],
            [q[0]*q[0]+q[1]*q[1], q[0], q[1], 1],
            [r[0]*r[0]+r[1]*r[1], r[0], r[1], 1],
            [s[0]*s[0]+s[1]*s[1], s[0], s[1], 1]]
    def det3(a, b, c):
        return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0]))
    def det4(m):
        s = 0
        for r_ in range(4):
            minor = [[m[i][c] for c in range(3)] for i in range(4) if i != r_]
            s += ((-1) ** (r_ + 3)) * m[r_][3] * det3(*minor)
        return s
    return det4(rows) == 0

def verify(pts):
    n = len(pts)
    bad = 0
    for quad in combinations(range(n), 4):
        if forbidden(*(pts[i] for i in quad)):
            bad += 1
    return bad

records = []
for group in ('chain', 'extras', 'extras2'):
    for rec in W[group]:
        a, T, idxs = rec['a'], rec['T'], rec['w']
        pts = to_xy(idxs, a)
        assert len(pts) == T
        assert len(set(pts)) == T
        bad = verify(pts)
        boxes = dihedral_boxes(pts, a)
        records.append({'group': group, 'a': a, 'T': T, 'forbidden': bad,
                        'boxes': boxes, 'pts': pts})

print("=== per-witness dihedral bounding boxes ===")
for r in records:
    if r['forbidden']:
        print(f"{r['group']} a={r['a']} T={r['T']} *** FORBIDDEN={r['forbidden']} ***")
    print(f"{r['group']} a={r['a']:2d} T={r['T']:2d} boxes={r['boxes']}")

# per-face best embedding: face (w,b) -> best T, witness
# canonical face: w <= b (then transpose gives cap(b,w)=cap(w,b))
best = {}
for r in records:
    if r['forbidden']:
        continue
    for (ew, eh) in r['boxes']:
        # this box fits any (w,b) with w>=ew, b>=eh; also transposed
        for w in range(ew, r['a'] + 1):
            for b in range(eh, r['a'] + 1):
                key = (min(w, b), max(w, b))
                if key not in best or r['T'] > best[key][0]:
                    best[key] = (r['T'], r['group'], r['a'], (ew, eh))
print()
print("=== best embeddable T per face (w<=b), faces where a witness is strictly smaller than the source board ===")
for (w, b) in sorted(best):
    T, group, a, box = best[(w, b)]
    if w < a or b < a:
        print(f"cap({w},{b}) >= {T}  [from {group} a={a} T={T} box={box}]")
