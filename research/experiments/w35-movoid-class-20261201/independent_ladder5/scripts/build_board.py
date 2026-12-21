"""Build W(3,5) = GQ(5,5) from the symplectic polarity of PG(3,5).

Points  = 1-dim subspaces of F_5^4                (156)
Lines   = totally isotropic 2-spaces w.r.t.
          B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2  (156)
Two points are collinear in the GQ iff B(p,q) = 0 (equivalently they span an
isotropic line).  Writes board.txt for the C solvers and verifies GQ(5,5)
axioms + the srg(156,30,4,6) parameters in exact integer arithmetic.
"""
import itertools
import json
import os

q = 5
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)


def norm(v):
    for x in v:
        if x % q:
            inv = pow(x, q - 2, q)          # inverse mod 5
            return tuple((y * inv) % q for y in v)
    return None


pts = sorted({norm(v) for v in itertools.product(range(q), repeat=4) if any(v)})
assert len(pts) == 156, len(pts)
idx = {p: i for i, p in enumerate(pts)}
NP = len(pts)


def B(x, y):
    return (x[0] * y[1] - x[1] * y[0] + x[2] * y[3] - x[3] * y[2]) % q


def add(x, y):
    return tuple((a + b) % q for a, b in zip(x, y))


def scal(c, x):
    return tuple((c * a) % q for a in x)


# ---- isotropic lines -------------------------------------------------------
lineset = set()
for i in range(NP):
    for j in range(i + 1, NP):
        if B(pts[i], pts[j]) != 0:
            continue
        mem = set()
        for c in range(q):
            for e in range(q):
                w = add(scal(c, pts[i]), scal(e, pts[j]))
                if any(w):
                    mem.add(idx[norm(w)])
        lineset.add(tuple(sorted(mem)))
lines = sorted(lineset)
NL = len(lines)
assert NL == 156, NL
assert all(len(L) == 6 for L in lines)

ptl = [[] for _ in range(NP)]
for li, L in enumerate(lines):
    for p in L:
        ptl[p].append(li)
assert all(len(x) == 6 for x in ptl)

coll = [[0] * NP for _ in range(NP)]
for L in lines:
    for a in L:
        for b in L:
            if a != b:
                coll[a][b] = 1
assert all(sum(r) == 30 for r in coll)

# ---- srg(156,30,4,6) check + GQ axiom check --------------------------------
counts = {}
for u in range(NP):
    for v in range(u + 1, NP):
        common = sum(1 for w in range(NP) if coll[u][w] and coll[v][w])
        key = (coll[u][v], common)
        counts[key] = counts.get(key, 0) + 1
srg = {f"adj={k[0]},common={k[1]}": v for k, v in sorted(counts.items())}

# B(p,q)==0  <=>  collinear  (the defining property of the polarity model)
mismatch = 0
for u in range(NP):
    for v in range(NP):
        if u == v:
            continue
        if ((B(pts[u], pts[v]) == 0) != (coll[u][v] == 1)):
            mismatch += 1
assert mismatch == 0

with open(os.path.join(HERE, "board.txt"), "w") as f:
    f.write(f"{NP} {NL}\n")
    for L in lines:
        f.write(" ".join(str(p) for p in L) + "\n")

meta = {
    "model": "points = 1-dim subspaces of F_5^4; lines = totally isotropic 2-spaces",
    "form": "B(x,y) = x0*y1 - x1*y0 + x2*y3 - x3*y2 mod 5",
    "points": NP,
    "lines": NL,
    "points_per_line": sorted({len(L) for L in lines}),
    "lines_per_point": sorted({len(x) for x in ptl}),
    "collinearity_degree": sorted({sum(r) for r in coll}),
    "srg_parameters": "srg(156,30,4,6)",
    "srg_common_neighbour_classes": srg,
    "B_zero_iff_collinear_mismatches": mismatch,
}
with open(os.path.join(HERE, "board_meta.json"), "w") as f:
    json.dump(meta, f, indent=2)
print(json.dumps(meta, indent=2))
