#!/usr/bin/env python3
"""Nesting and tight-box analysis for the diagonal chain extension a=65 (2015z kit).

Reads extdiag_64x64_71.json (published 1830z kit witness, byte-exact fetch)
and extdiag_65x65_72.json produced by run_66.sh / step_65.log in this session.

Checks (all printed as JSON to stdout):
  N1 nesting: witness(64) (as coordinate set on the 64x64 board) is a subset of
     witness(65) (coordinates), continuing the published 58->..->64 chain.
  N2 added-point: witness(65) \\ witness(64) is exactly 1 point and equals the
     `add <idx>` recorded in the method field (idx on the 65x65 board,
     i = x*65 + y).
  B1 tight box: dihedral 8 transforms of witness(65) on the 65x65 board ->
     axis boxes; published convention: minimize width, then height.
"""
import json, os, re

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
    chain = {64: load(os.path.join(HERE, "extdiag_64x64_71.json"))}
    for a in (65,):
        p = os.path.join(HERE, f"extdiag_{a}x{a}_{a+7}.json")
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
