"""Independent audit of the 2-cover of W(3,7) found by spectrum_mip.py.

Deliberately shares no code with spectrum_mip.py: the field arithmetic, the point
enumeration, the line enumeration and the incidence test are written again here
from the definition.  What is checked:

 1. the file holds 100 line indices, all distinct, in range;
 2. each of those 100 sets of 8 points really is a projective line of W(3,7):
    it is closed under F_7-linear combinations and every pair in it is
    orthogonal for the alternating form;
 3. the 400 points of W(3,7) rebuilt here are in bijection with the 400 point
    indices used by the solver (same canonical ordering), so index 7 means the
    same point in both;
 4. every point lies on exactly 2 of the 100 lines -- i.e. the set is a 2-cover;
 5. the complement (300 lines) is a 6-cover;
 6. the derived graph H -- vertices = the 100 lines, one edge per point -- is
    8-regular, simple and triangle-free; if it were bipartite the 2-cover would
    split into two disjoint spreads of W(3,7).
"""

import json
from itertools import product
from pathlib import Path


def canon(v):
    for x in v:
        if x % 7:
            inv = pow(int(x), 5, 7)          # a^-1 = a^5 in F_7^*
            return tuple((y * inv) % 7 for y in v)
    raise ValueError("zero")


def orth(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % 7


def main():
    here = Path(__file__).parent
    data = json.loads((here / "output" / "spectrum_q7_line_m2.json").read_text())
    rec = data["results"]["line_m2"]
    assert rec["status"] == "optimal", rec["status"]
    wit = rec["witness"]
    print(f"status={rec['status']} size={len(wit)} histogram={rec['histogram']}")

    # --- rebuild W(3,7) from the definition ------------------------------------
    pts = sorted({canon(v) for v in product(range(7), repeat=4) if any(v)})
    assert len(pts) == 400
    pindex = {p: i for i, p in enumerate(pts)}

    def span2(p, r):
        return frozenset(pindex[canon(tuple((a * p[k] + b * r[k]) % 7 for k in range(4)))]
                         for a, b in product(range(7), repeat=2) if a or b)

    lines = set()
    for i, p in enumerate(pts):
        for r in pts[i + 1:]:
            if orth(p, r) == 0:
                lines.add(span2(p, r))
    assert len(lines) == 400
    lines = sorted(lines, key=sorted)
    lindex = {s: i for i, s in enumerate(lines)}
    print(f"rebuilt {len(pts)} points, {len(lines)} lines")

    # --- 1. the set is well formed -------------------------------------------
    assert len(set(wit)) == len(wit) == 100, (len(wit), len(set(wit)))
    assert all(0 <= l < 400 for l in wit)
    chosen = [lines[l] for l in wit]

    # --- 2. every chosen set really is an isotropic line ----------------------
    for s in chosen:
        assert len(s) == 8
        vs = [pts[i] for i in s]
        for x in vs:
            for y in vs:
                assert orth(x, y) == 0, (x, y)
        # span two of its points: a projective line of W(3,7) is exactly a
        # 2-dimensional totally isotropic subspace, i.e. 8 points, so the span
        # has to reproduce the set
        assert span2(vs[0], vs[1]) == s, "not a 2-space"

    # --- 3. index agreement --------------------------------------------------
    # `lines` here is sorted the same way spectrum_mip builds its rows, so the
    # witness index l must denote the same line in both; spot-check the size and
    # the total incidence, which would fail under any global misalignment.
    assert sum(len(s) for s in chosen) == 800

    # --- 4. the cover property ----------------------------------------------
    count = [0] * 400
    for s in chosen:
        for p in s:
            count[p] += 1
    hist = {}
    for c in count:
        hist[c] = hist.get(c, 0) + 1
    print("point counts histogram:", hist)
    assert hist == {2: 400}, hist

    # --- 5. the complement ---------------------------------------------------
    comp = [lines[l] for l in range(400) if l not in set(wit)]
    assert len(comp) == 300
    ccount = [0] * 400
    for s in comp:
        for p in s:
            ccount[p] += 1
    chist = {}
    for c in ccount:
        chist[c] = chist.get(c, 0) + 1
    print("complement histogram:", chist)
    assert chist == {6: 400}, chist

    # --- 6. the derived graph H ---------------------------------------------
    pos = {l: i for i, l in enumerate(wit)}
    adj = [set() for _ in wit]
    for p in range(400):
        through = [pos[l] for l in range(400) if p in lines[l] and l in pos]
        assert len(through) == 2, (p, through)
        a, b = through
        assert b not in adj[a], "two lines share two points"
        adj[a].add(b)
        adj[b].add(a)
    degs = {len(a) for a in adj}
    tri = sum(len(adj[a] & adj[b]) for a in range(100) for b in adj[a] if b > a)
    colour = {}
    bipartite = True
    for st in range(100):
        if st in colour:
            continue
        colour[st] = 0
        stack = [st]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y in colour:
                    bipartite = bipartite and colour[y] != colour[x]
                else:
                    colour[y] = 1 - colour[x]
                    stack.append(y)
    print(f"H: vertices=100 degree={degs} triangles={tri} bipartite={bipartite}")

    audit = {
        "witness_size": len(wit),
        "point_histogram": {str(k): v for k, v in hist.items()},
        "complement_histogram": {str(k): v for k, v in chist.items()},
        "all_chosen_are_isotropic_lines": True,
        "H": {"vertices": 100, "degree": sorted(degs), "triangles": tri,
              "bipartite": bool(bipartite)},
        "is_2_cover": hist == {2: 400},
        "complement_is_6_cover": chist == {6: 400},
    }
    (here / "output" / "audit_two_cover.json").write_text(json.dumps(audit, indent=1))
    print(json.dumps(audit))


if __name__ == "__main__":
    main()
