#!/usr/bin/env python3
"""Nesting and tight-box analysis for the diagonal chain extension a=74.. (2254z kit nesting_boxes74.py; 2312z addendum: range extended to a=80, logic unchanged).

Reads seed_extdiag_73x73_80.json (published 2121z kit witness, byte-exact fetch)
and extdiag_{a}x{a}_{a+7}.json for a=74..80 produced by the chain run.

Checks (all printed as JSON to stdout):
  N1 nesting: witness(a) (as coordinate set on the a x a board) is a subset of
     witness(a+1) (coordinates), for every consecutive pair present.
  N2 added-point: witness(a+1) \\ witness(a) is exactly 1 point and equals the
     `add <idx>` recorded in the method field (idx on the (a+1) x (a+1) board,
     i = x*(a+1) + y).
  B1 tight box: for each witness, the minimal bounding rectangle over the
     dihedral 8 transforms (published convention: minimize width, then height)
     with width/height.

Logic identical to the published nesting_boxes70.py (2121z kit), range adapted.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
def load(path):
    with open(path) as fh:
        return json.load(fh)
def coords(witness, b):
    return sorted((i // b, i % b) for i in witness)
def dihedral_boxes(pts, a):
    boxes = []
    for d in range(8):
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = (a - 1) - u
            if d & 4: v = (a - 1) - v
            q.append((u, v))
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        boxes.append((max(xs) - min(xs) + 1, max(ys) - min(ys) + 1))
    return boxes
def main():
    seed = load(os.path.join(HERE, "..", "output", "seed_extdiag_73x73_80.json"))
    chain = {73: seed}
    for a in range(74, 81):
        p = os.path.join(HERE, "..", "output", f"extdiag_{a}x{a}_{a+7}.json")
        if os.path.exists(p):
            chain[a] = load(p)
    out = {"nesting": [], "added": [], "boxes": {}, "missing": []}
    for a in sorted(chain):
        w = chain[a]["witness"]
        pts = coords(w, a)
        assert len(pts) == len(set(pts)) == a + 7, (a, "size")
        bb = dihedral_boxes(pts, a)
        bw, bh = min(bb)
        out["boxes"][a] = {"tightBox": [bw, bh], "allDihedral": sorted(set(bb)), "T": a + 7}
    for a in sorted(chain)[:-1]:
        if a + 1 not in chain:
            out["missing"].append(a + 1)
            continue
        p0 = set(coords(chain[a]["witness"], a))
        p1 = set(coords(chain[a + 1]["witness"], a + 1))
        diff = sorted(p1 - p0)
        m = re.search(r"add (\d+)", chain[a + 1]["method"])
        add_ok = None
        if m:
            idx = int(m.group(1)); b = a + 1
            add_ok = (diff == [(idx // b, idx % b)])
        out["nesting"].append({"a": a, "subset": p0 <= p1})
        out["added"].append({"a": a + 1, "diff": diff, "matchesMethod": add_ok})
    print(json.dumps(out, indent=1))
if __name__ == "__main__":
    main()
