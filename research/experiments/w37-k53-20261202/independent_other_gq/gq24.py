"""GQ(2,4) = the generalized quadrangle of the 27 lines / 45 tritangent planes
of a non-singular cubic surface over F_4.  s=2, t=4, 27 points, 45 lines.

Search for a cubic form over F_4 with exactly 27 F_4-rational lines.
"""
import itertools
import json
import numpy as np

from gq import EF, normalize, projectivize, span_points


def main(budget=4000, seed=1):
    F = EF(2)                      # F_4
    pts = projectivize(F, 4, keep=lambda v: True)
    print("PG(3,4): points =", len(pts), flush=True)
    pidx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for u, v in itertools.combinations(pts, 2):
        lines.add(span_points(F, u, v))
    lines = sorted(lines, key=lambda L: sorted(pidx[p] for p in L))
    print("lines =", len(lines), flush=True)

    # monomials of degree 3 in 4 variables
    mons = [m for m in itertools.combinations_with_replacement(range(4), 3)]
    print("monomials =", len(mons), flush=True)

    def monovec(pt):
        out = np.zeros(len(mons), dtype=np.int64)
        for k, m in enumerate(mons):
            a, b, c = m
            v = F.one
            for i in (a, b, c):
                v = F.mul(v, pt[i])
            # v is in F_4 = {0,1,w,w^2}: encode 0->0,1->1,w->2,w^2->3
            out[k] = enc(v)
        return out

    def enc(v):
        return v[0] + 2 * v[1]

    # per line: the 5 projective points -> 5 x 20 monomial matrix
    M = np.zeros((len(lines), 5, len(mons)), dtype=np.int64)
    for li, L in enumerate(lines):
        for j, p in enumerate(sorted(L, key=lambda q: pidx[q])):
            M[li, j] = monovec(p)
    Mf = M.reshape(len(lines), 5 * len(mons))

    # arithmetic in F_4 on encoded values via lookup tables
    add = np.zeros((4, 4), dtype=np.int64)
    mul = np.zeros((4, 4), dtype=np.int64)
    els = F.elems
    for i, a in enumerate(els):
        for j, b in enumerate(els):
            add[i, j] = enc(F.add(a, b))
            mul[i, j] = enc(F.mul(a, b))

    rng = np.random.default_rng(seed)
    best = None
    for trial in range(budget):
        f = rng.integers(0, 4, size=len(mons))
        acc = np.zeros((len(lines), 5), dtype=np.int64)
        for k in range(len(mons)):
            acc = add[acc, mul[M[:, :, k], f[k]]]
        nz = (acc != 0).any(axis=1)
        good = np.where(~nz)[0]
        nb = len(good)
        if best is None or abs(nb - 27) < abs(best[0] - 27):
            best = (nb, f.copy(), good)
        if nb == 27:
            print("found 27 lines at trial", trial, flush=True)
            break
    nb, f, good = best
    print("best line count:", nb, "target 27", flush=True)
    if nb != 27:
        return {"ok": False, "best": int(nb)}

    surface_lines = [lines[i] for i in good]
    # hyperplanes (planes) of PG(3,4): kernel of a linear form -> 4-dim? planes =
    # 3-dim subspaces = kernels of non-zero linear forms on the dual.
    # projective plane = set of points satisfying a0 x0 + ... + a3 x3 = 0
    planes = set()
    forms = projectivize(F, 4, keep=lambda v: True)   # same set of coefficient vectors
    for a in forms:
        pl = []
        for p in pts:
            s = F.zero
            for i in range(4):
                s = F.add(s, F.mul(a[i], p[i]))
            if F.is_zero(s):
                pl.append(p)
        planes.add(frozenset(pl))
    planes = sorted(planes, key=len)
    print("planes =", len(planes), "size", len(planes[0]), flush=True)

    points = [frozenset(L) for L in surface_lines]

    def key(L):
        return tuple(sorted(tuple(sorted(p)) for p in L))

    pset = {key(P) for P in points}
    tris = []
    for pl in planes:
        cnt = sum(1 for P in points if P <= pl)
        if cnt >= 2:
            tris.append((pl, cnt))
    from collections import Counter
    print("planes with >=2 surface lines:", Counter(c for _, c in tris), flush=True)
    tri_planes = [pl for pl, c in tris if c == 3]
    print("tritangent planes:", len(tri_planes), flush=True)
    if len(points) != 27 or len(tri_planes) != 45:
        return {"ok": False, "n_points": len(points),
                "n_tri": len(tri_planes), "line_form": f.tolist()}

    gqlines = [frozenset(P for P in points if P <= pl) for pl in tri_planes]
    sizes = sorted({len(L) for L in gqlines})
    out = {"ok": True, "n_points": len(points), "n_lines": len(gqlines),
           "line_sizes": sizes, "line_form": f.tolist()}
    with open("gq24_model.json", "w") as fh:
        json.dump({"points": [sorted(key(P)) for P in points],
                   "lines": [sorted(sorted(tuple(sorted(p)) for p in L))
                             for L in gqlines], **out}, fh)
    print("GQ(2,4) built:", out, flush=True)
    return out


if __name__ == "__main__":
    print(json.dumps(main()))
