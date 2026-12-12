#!/usr/bin/env python3
# indep_bbox_check.py — 1520z strip embed kit の独立第三者検証。
# 独立述語（Fraction 外接円・垂直二等分線公式・出版エンジン/検証器と
# コード共有ゼロ）で36ソース証人を再検証し、dihedral tight bbox を
# 独立再計算して boxes.json と比較する。フロンティア8面の埋め込み
# 証人も独立検証する。
import json, os, sys
from fractions import Fraction
from itertools import combinations
from datetime import datetime, timezone

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

WDIR = "/home/user/kit1520z-xcheck/witnesses"
KIT = "/home/user/kit1520z"

# ---- independent forbidden predicate (Fraction circumcenter) ----
def circle3(p1, p2, p3):
    (ax, ay), (bx, by), (cx, cy) = p1, p2, p3
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None
    a2 = ax * ax + ay * ay
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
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

# ---- independent dihedral bbox ----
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

def to_xy(idxs, b):
    return [(i // b, i % b) for i in idxs]

# ---- main ----
report = {"check": "X1520z_indep_bbox", "ts": now(), "witnesses": {}, "frontier": {}, "result": None}
all_ok = True

# 1) 36 source witnesses
expected_boxes = {}
for w in json.load(open(KIT + "/output/boxes.json"))["witnesses"]:
    expected_boxes[w["source"]] = (w["a"], w["T"], [tuple(b) for b in w["tightBoxes"]])

src_files = [("chain a=%d" % a,
              "ext88_8x8_15.json" if a == 8 else "extdiag_%dx%d_%d.json" % (a, a, a + 7)) for a in range(8, 18)]
src_files += [("%s a=%d" % ("extras" if a <= 25 else "extras2", a), "extras_%dx%d.json" % (a, a)) for a in range(15, 41)]

for name, fn in src_files:
    d = json.load(open(os.path.join(WDIR, fn)))
    a, T, idxs = d["a"], d["T"], d["witness"]
    pts = to_xy(idxs, a)
    assert len(pts) == T and len(set(pts)) == T, name
    # witnessXY cross-check (extras files carry explicit XY)
    if "witnessXY" in d:
        assert sorted(map(tuple, d["witnessXY"])) == sorted(pts), name + " XY mismatch"
    bad = verify_pts(pts)
    boxes = dihedral_boxes(pts, a)
    exp = expected_boxes.get(name)
    box_match = exp is not None and exp[0] == a and exp[1] == T and sorted(tuple(b) for b in exp[2]) == boxes
    ok = bad == 0 and box_match
    if not ok:
        all_ok = False
    report["witnesses"][name] = {"file": fn, "a": a, "T": T, "forbidden": bad,
                                 "boxes": [list(b) for b in boxes], "published_boxes_match": box_match}
    print("%-14s a=%2d T=%2d forbidden=%d boxes=%s match=%s" % (name, a, T, bad, boxes, box_match))

# 2) frontier witnesses (embedded on face boards)
fw = json.load(open(KIT + "/output/frontier_witnesses.json"))["frontier"]
for rec in fw:
    (fa, fb), T = rec["face"], rec["T"]
    pts = to_xy(rec["witness"], fb)
    assert len(pts) == T and len(set(pts)) == T
    bad = verify_pts(pts)
    ok = bad == 0
    if not ok:
        all_ok = False
    report["frontier"]["%dx%d" % (fa, fb)] = {"T": T, "forbidden": bad, "source": rec["source"]}
    print("frontier %2dx%-2d T=%d forbidden=%d" % (fa, fb, T, bad))

report["result"] = "PASS" if all_ok else "FAIL"
json.dump(report, open("/home/user/kit1520z-xcheck/output/x1520z_indep_bbox.json", "w"), indent=1)
print("RESULT:", report["result"])
