#!/usr/bin/env python3
"""Generalized nesting/tight-box check for consecutive chain witnesses.
Usage: nesting_chain.py f1 f2 [f3 ...]  (files extdiag_<a>x<a>_<T>.json, consecutive a)
Prints JSON: per-pair nesting, added-point vs method 'add <idx>', tight boxes (min width, then height).
"""
import json, sys

def load(p):
    with open(p) as fh: return json.load(fh)

def coords(w, a): return sorted((i // a, i % a) for i in w)

def dihedral_boxes(pts):
    boxes = []
    for d in range(8):
        q = [(x, y) for (x, y) in pts]
        if d >= 4: q = [(y, x) for (x, y) in q]
        r = d % 4
        if r == 1: q = [(a_ - 1 - x, y) for (x, y) in q] if False else q
        # apply explicit transforms
        if d == 0: pass
        elif d == 1: q = [(y, -x) for (x, y) in pts]
        elif d == 2: q = [(-x, -y) for (x, y) in pts]
        elif d == 3: q = [(-y, x) for (x, y) in pts]
        elif d == 4: q = [(x, -y) for (x, y) in pts]
        elif d == 5: q = [(-x, y) for (x, y) in pts]
        elif d == 6: q = [(y, x) for (x, y) in pts]
        elif d == 7: q = [(-y, -x) for (x, y) in pts]
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        boxes.append((max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return boxes

def main():
    files = sys.argv[1:]
    out = {"pairs": [], "boxes": {}}
    for i in range(len(files) - 1):
        f1, f2 = files[i], files[i + 1]
        w1, w2 = load(f1), load(f2)
        a1, a2 = w1["a"], w2["a"]
        assert a2 == a1 + 1, (f1, f2)
        c1, c2 = coords(w1["witness"], a1), coords(w2["witness"], a2)
        # witness(a1) sits on the a1 x a1 board = top-left of a2 board
        s1, s2 = set(c1), set(c2)
        nested = s1 <= s2
        diff = sorted(s2 - s1)
        import re
        m = re.search(r"add (\d+)", w2.get("method", ""))
        add_idx = int(m.group(1)) if m else None
        add_pt = (add_idx // a2, add_idx % a2) if add_idx is not None else None
        out["pairs"].append({
            "from": a1, "to": a2, "nested": nested,
            "addedPoints": [list(p) for p in diff],
            "methodAdd": list(add_pt) if add_pt else None,
            "matchesMethod": len(diff) == 1 and add_pt is not None and tuple(diff[0]) == add_pt,
        })
    for f in files:
        w = load(f)
        a = w["a"]
        cs = coords(w["witness"], a)
        bs = dihedral_boxes(cs)
        bw = min(bs, key=lambda t: (t[0], t[1]))
        out["boxes"][str(a)] = {"tightBoxes": [list(t) for t in bs], "best": list(bw), "T": w["T"]}
    print(json.dumps(out))

main()
