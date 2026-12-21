#!/usr/bin/env python3
"""Sliding-window restriction of S_64 (diagonal chain witness a=64, T=71) — 1830z kit.

Independent implementation (no code shared with the 1735z lane's kit):
  * dihedral 8 transforms of S_64 on the 64x64 board,
  * all axis-aligned w x h windows via 2D prefix sums,
  * deterministic argmax (transform order, then origin row-major),
  * new-face extraction for the UNEXPLORED band b=59..64 (beyond the published
    sw58 table) with baseline = max(sw58 window values embeddable by
    translation, box-fits of published chain boxes a=29..58 and the new
    a=59..64 boxes),
  * explicit witnesses (S_64 intersect window) written per improved face,
    to be verified with the published independent predicate verify_witness.py.

Dihedral label convention here: d in 0..7 applied as (x,y) -> (u,v) with
  if d&1: swap(u,v); if d&2: u = 63-u; if d&4: v = 63-v   (same order as
extdiag_fast.js dihedral(), documented for reproducibility; differs from the
1735z kit's 3-label convention).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(os.path.join(HERE, p)) as fh:
        return json.load(fh)

def main():
    S = load("extdiag_64x64_71.json")["witness"]
    A = 64
    pts = [(i // A, i % A) for i in S]
    assert len(pts) == len(set(pts)) == 71

    # prefix sums per transform
    tables = {}
    for d in range(8):
        grid = [[0] * (A + 1) for _ in range(A + 1)]
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = (A - 1) - u
            if d & 4: v = (A - 1) - v
            grid[u + 1][v + 1] += 1
        for i in range(1, A + 1):
            row = grid[i]; prev = grid[i - 1]
            for j in range(1, A + 1):
                row[j] += row[j - 1] + prev[j] - prev[j - 1]
        tables[d] = grid

    def wmax(w, h):
        best, barg = 0, None
        for d in range(8):
            g = tables[d]
            for x0 in range(A - w + 1):
                for y0 in range(A - h + 1):
                    c = g[x0 + w][y0 + h] - g[x0][y0 + h] - g[x0 + w][y0] + g[x0][y0]
                    if c > best:
                        best, barg = c, (d, x0, y0)
        return best, barg

    # full table w=1..64, h=w..64
    tab = {}
    for w in range(1, A + 1):
        for h in range(w, A + 1):
            m, arg = wmax(w, h)
            tab[f"{w},{h}"] = [m, arg[0], arg[1], arg[2]]
    with open(os.path.join(HERE, "sw64_table.json"), "w") as fh:
        json.dump(tab, fh, separators=(",", ":"))

    # baselines for the new band
    sw58 = load("sw58_table.json")
    boxes = {}
    for a, rec in load("boxes_29to51.json").items():
        boxes[int(a)] = rec
    for a, rec in load("boxes_52to58.json").items():
        boxes[int(a)] = rec
    # collect box list: (w,h,T)
    boxlist = []
    for a, rec in boxes.items():
        for b in rec["boxes"]:
            boxlist.append((b[0], b[1], rec["T"]))
    # add new chain boxes a=59..64 from nesting_boxes output
    nb = load("nesting_boxes_out.json")
    for a, rec in nb["boxes"].items():
        if int(a) >= 59:
            boxlist.append((rec["tightBox"][0], rec["tightBox"][1], rec["T"]))

    def sw58max(w, b):
        best = 0
        for h in range(w, min(b, 58) + 1):
            k = f"{w},{h}"
            if k in sw58:
                best = max(best, sw58[k][0])
        return best

    def boxfit(w, b):
        best = 0
        for (bw, bh, T) in boxlist:
            if bw <= w and bh <= b:
                best = max(best, T)
        return best

    faces = []
    for w in range(19, 34):
        for b in range(59, 65):
            if b < w:
                continue
            base = max(sw58max(w, b), boxfit(w, b))
            wm = tab[f"{w},{b}"][0]
            if wm > base:
                faces.append({"w": w, "b": b, "newLower": wm, "baseline": base})
    # witnesses for improved faces
    os.makedirs(os.path.join(HERE, "swfaces64"), exist_ok=True)
    verified = []
    for f in faces:
        w, b = f["w"], f["b"]
        m, d, x0, y0 = tab[f"{w},{b}"]
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = 63 - u
            if d & 4: v = 63 - v
            if x0 <= u < x0 + w and y0 <= v < y0 + b:
                q.append((u - x0, v - y0))
        assert len(q) == m
        out = {"w": w, "b": b, "T": m, "window": [d, x0, y0],
               "witnessIdxBoard": sorted(u * b + v for (u, v) in q),
               "points": sorted(q)}
        with open(os.path.join(HERE, "swfaces64", f"fw_{w}x{b}_{m}.json"), "w") as fh:
            json.dump(out, fh, indent=1)
        verified.append(f"{w}x{b}: {m} (baseline {f['baseline']}, window d={d} origin=({x0},{y0}))")
    with open(os.path.join(HERE, "sw64_newfaces.json"), "w") as fh:
        json.dump(faces, fh, indent=1)
    print(json.dumps({"tableEntries": len(tab), "newFaces": len(faces)}, indent=1))
    for v in verified:
        print(v)

if __name__ == "__main__":
    main()
