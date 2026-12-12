#!/usr/bin/env python3
"""Full improved-face audit for S_64 window restriction (1830z kit, part 2).

baseline(w,b) = max over ALL published lower-bound sources (w',b',V) with
w'<=w and b'<=b (translation embedding):
  * published face tables: 1520z (83), 1555z (44), 1645z (218), 1710z (28)
  * 1735z faces_improved4 (296 faces + 2 diagonals, = sw58 window values)
  * sw58_table window values (1711 entries)
  * box-fits: extras boxes (a=19..40) + chain boxes a=29..58 (published)
    + new chain boxes a=59..64 (nesting_boxes_out.json)
Audit range: 19<=w<=64, max(w,28)<=b<=64 (w<=18 deferred: published strip-law
baseline comparison unconsolidated, same scoping as the 1735z kit).
new face iff sw64max(w,b) > baseline(w,b). Witnesses = S_64 intersect argmax
window, verified with the published independent predicate.
"""
import json, os, glob

HERE = os.path.dirname(os.path.abspath(__file__))

def load(p):
    with open(os.path.join(HERE, p)) as fh:
        return json.load(fh)

def main():
    sw64 = load("sw64_table.json")
    sw58 = load("sw58_table.json")

    sources = []  # (w, b, V)
    for f in ["pub_faces_1520z.json", "pub_faces_1555z.json", "pub_faces_1645z.json", "pub_faces_1710z.json"]:
        d = load(f)
        for e in d["faces"]:
            sources.append((e["face"][0], e["face"][1], e["newLower"]))
    fi4 = load("faces_improved4.json")
    for e in fi4["faces"] + fi4["diagonal"]:
        sources.append((e["face"][0], e["face"][1], e["newLower"]))
    wx = load("pub_faces_extraswx.json")  # 1805z extras window audit (30 faces)
    for e in wx["results"]:
        sources.append((e["face"][0], e["face"][1], e["T"]))
    for k, v in sw58.items():
        w, b = map(int, k.split(","))
        sources.append((w, b, v[0]))
    # boxes
    ex = load("extras_boxes.json")
    for a, rec in ex.items():
        for bx in rec["boxes"]:
            sources.append((bx[0], bx[1], rec["T"]))
    for f in ["boxes_29to51.json", "boxes_52to58.json"]:
        d = load(f)
        for a, rec in d.items():
            for bx in rec["boxes"]:
                sources.append((bx[0], bx[1], rec["T"]))
    nb = load("nesting_boxes_out.json")
    for a, rec in nb["boxes"].items():
        if int(a) >= 59:
            sources.append((rec["tightBox"][0], rec["tightBox"][1], rec["T"]))

    # baseline via 2D max over prefix: build grid
    W = 64
    base = [[0] * (W + 1) for _ in range(W + 1)]
    for (w, b, V) in sources:
        if w <= W and b <= W and V > base[w][b]:
            base[w][b] = V
    # 2D prefix max (embedding: any (w'<=w, b'<=b))
    for w in range(1, W + 1):
        for b in range(1, W + 1):
            base[w][b] = max(base[w][b], base[w - 1][b], base[w][b - 1])

    S = load("extdiag_64x64_71.json")["witness"]
    A = 64
    pts = [(i // A, i % A) for i in S]

    faces = []
    for w in range(19, W + 1):
        for b in range(max(w, 28), W + 1):
            m = sw64[f"{w},{b}"][0]
            bs = base[w][b]
            if m > bs:
                faces.append({"w": w, "b": b, "newLower": m, "baseline": bs})

    os.makedirs(os.path.join(HERE, "swfaces64"), exist_ok=True)
    for f in glob.glob(os.path.join(HERE, "swfaces64", "*.json")):
        os.remove(f)
    nverified = 0
    for f in faces:
        w, b = f["w"], f["b"]
        m, d, x0, y0 = sw64[f"{w},{b}"]
        q = []
        for (x, y) in pts:
            u, v = x, y
            if d & 1: u, v = v, u
            if d & 2: u = 63 - u
            if d & 4: v = 63 - v
            if x0 <= u < x0 + w and y0 <= v < y0 + b:
                q.append((u - x0, v - y0))
        assert len(q) == m, (w, b, m, len(q))
        out = {"w": w, "b": b, "T": m, "baseline": f["baseline"],
               "window": [d, x0, y0], "witness": sorted(u * b + v for (u, v) in q)}
        with open(os.path.join(HERE, "swfaces64", f"fw_{w}x{b}_{m}.json"), "w") as fh:
            json.dump(out, fh, indent=1)
        nverified += 1
    with open(os.path.join(HERE, "sw64_newfaces.json"), "w") as fh:
        json.dump({"count": len(faces), "faces": faces}, fh, indent=1)
    print(json.dumps({"sources": len(sources), "improvedFaces": len(faces)}, indent=1))
    diag = [f for f in faces if f["w"] == f["b"]]
    print("diagonal improvements:", [(f["w"], f["newLower"], f["baseline"]) for f in diag])
    band = [f for f in faces if f["b"] >= 59]
    print("new-band (b>=59) faces:", len(band))
    print("old-band (b<=58) faces:", len(faces) - len(band))

if __name__ == "__main__":
    main()
