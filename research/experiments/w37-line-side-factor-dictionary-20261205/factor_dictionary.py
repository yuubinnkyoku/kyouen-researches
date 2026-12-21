"""A graph dictionary for the LINE SIDE of W(3,7), and why it has no point-side twin.

W(3,7) has a 4-partition of its 400 points into 2-ovoids (K1653, K1697, K1704):
P_0, P_1, P_2, P_3, each meeting every one of the 400 totally isotropic lines in
exactly 2 points.

Fix one part P_i.  Every isotropic line L meets P_i in a 2-subset, i.e. an edge of
a graph G_i on the 100 points of P_i.  The 400 lines give 400 edges, and every
point of P_i lies on 8 isotropic lines, so

        G_i is 8-regular on 100 vertices with 400 edges,
        and the 400 isotropic lines are in bijection with the edges of G_i.

Now let Y be a set of isotropic lines and, for each i, let F_i(Y) be the set of
edges of G_i it induces.  Then

        number of lines of Y through p  =  degree of p in F_i(Y)

for every p in P_i.  Consequently, for every m,

        Y is an m-ovoid of the LINE side  <=>  F_i(Y) is an m-factor of G_i
                                               for all four i simultaneously.

In particular a spread (line side m=1) is a simultaneous perfect matching, and a
3-cover (line side m=3) is a simultaneous 3-factor.  The dictionary is verified
below on the published 3-cover of K1692, which is a real, non-Singer-invariant
object.

The point side has no such dictionary.  The tool used here is a partition of the
POINTS into 2-ovoids; the point-side analogue would need a partition of the LINES
into 2-ovoids of the dual, i.e. four pairwise disjoint line-side 2-covers.  Their
existence is exactly the published open case Q(4,7) m=2.  So the asymmetry between
the two sides (K1663) is not an accident of technique: one side carries a
partition-derived graph structure and the other does not.

Nothing here decides Q9.1 or Q(4,7) m=2.  A factor dictionary is a reformulation,
and the necessary condition it yields (each G_i must have an m-factor) is vacuous
because every 2k-regular graph has a 2-factor.
"""

import itertools
import json
import sys

import os

import geom as _geom

_FORM = os.environ.get("W37_FORM", "std")
if _FORM == "fmx":
    _geom.set_form(_geom.form_fmx)
SUF = "" if _FORM == "std" else "_" + _FORM

from geom import Geometry  # noqa: E402

SRC_THREE_COVER = "../q47-fmx-three-ovoid-20261205/output/w37_dual.json"


# ------------------------------------------------------------------ Singer data

def matmul(A, B, q=7):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) % q for j in range(4)]
            for i in range(4)]


def is_order_25(mat, q=7):
    eye = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    cur = eye
    for _ in range(25):
        cur = matmul(cur, mat, q)
        if cur == eye:
            return False
    return True


def transvection(u):
    from geom import B
    def tau(v):
        c = B(v, u)
        return [((v[i] + c * u[i]) % 7) for i in range(4)]
    e = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    return [tau(e[i]) for i in range(4)]


def find_singer(geo, seed=20261205, tries=20000):
    import random
    from geom import B, Q, canon
    rng = random.Random(seed)
    for _ in range(tries):
        mat = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        for _k in range(rng.randint(3, 6)):
            u = geo.points[rng.randrange(geo.n)]
            t = transvection(list(u))
            mat = matmul(mat, t)
        if not is_order_25(mat):
            continue
        e = [[1 if i == j else 0 for j in range(4)] for i in range(4)]

        def apply(v):
            return canon([sum(mat[i][j] * v[j] for j in range(4)) % Q for i in range(4)])

        im = [apply(e[k]) for k in range(4)]
        if any(B(im[i], im[j]) != B(e[i], e[j]) for i in range(4) for j in range(4)):
            continue
        perm = [geo.idx[canon([sum(mat[i][j] * p[j] for j in range(4)) % Q
                               for i in range(4)])] for p in geo.points]
        if sorted(perm) != list(range(geo.n)):
            continue
        sizes = sorted(len(o) for o in orbits(perm, geo.n))
        if sizes != [25] * 16:
            continue
        return mat, perm
    return None, None


def orbits(perm, n):
    seen = [False] * n
    out = []
    for s in range(n):
        if seen[s]:
            continue
        cur, o = s, []
        while not seen[cur]:
            seen[cur] = True
            o.append(cur)
            cur = perm[cur]
        out.append(o)
    return out


# ------------------------------------------------------------------------- main

def main():
    geo = Geometry()
    print(f"geometry: {geo.n} points, {geo.m} lines", flush=True)

    mat, perm = find_singer(geo)
    assert perm is not None, "no Singer element"
    porbs = orbits(perm, geo.n)
    assert sorted(len(o) for o in porbs) == [25] * 16

    # the four 2-ovoids as unions of 4 point orbits
    orbit_of = {}
    for j, o in enumerate(porbs):
        for p in o:
            orbit_of[p] = j
    two_ovoids = []
    for comb in itertools.combinations(range(16), 4):
        S = {p for j in comb for p in porbs[j]}
        if all(sum(1 for p in geo.lines[L] if p in S) == 2 for L in range(geo.m)):
            two_ovoids.append(comb)
    print("2-ovoids among the 1820 orbit unions:", two_ovoids, flush=True)
    assert len(two_ovoids) == 4
    parts = [[p for j in c for p in porbs[j]] for c in two_ovoids]
    flat = [p for part in parts for p in part]
    assert sorted(flat) == list(range(geo.n)), "the 2-ovoids do not partition the points"
    print("the four 2-ovoids partition the 400 points: OK", flush=True)

    # per line, the four 2-subsets (one per part)
    part_of = {}
    for i in range(4):
        for p in parts[i]:
            part_of[p] = i
    line_slices = []
    for L in range(geo.m):
        sl = [[] for _ in range(4)]
        for p in geo.lines[L]:
            sl[part_of[p]].append(p)
        pairs = [tuple(sorted(sl[i])) for i in range(4)]
        assert all(len(x) == 2 for x in pairs), (L, pairs)
        assert len({p for pr in pairs for p in pr}) == 8, (L, pairs)
        line_slices.append(pairs)

    # the graphs G_i
    graphs = []
    for i in range(4):
        verts = parts[i]
        pos = {p: k for k, p in enumerate(verts)}
        edges = {}
        for L in range(geo.m):
            a, b = line_slices[L][i]
            assert a != b
            e = tuple(sorted((pos[a], pos[b])))
            assert e not in edges, ("two lines induce the same edge", i, e)
            edges[e] = L
        deg = [0] * len(verts)
        for a, b in edges:
            deg[a] += 1
            deg[b] += 1
        assert set(deg) == {8}, set(deg)
        assert len(edges) == 400
        graphs.append({"verts": verts, "pos": pos, "edges": edges, "deg": deg})
    print("each G_i: 100 vertices, 400 edges, 8-regular, lines <-> edges injective: OK",
          flush=True)

    # spectrum of each G_i, and the C25 Fourier block structure of G_0
    import numpy as np
    spectra = []
    for i in range(4):
        n = len(graphs[i]["verts"])
        A = np.zeros((n, n))
        for a, b in graphs[i]["edges"]:
            A[a][b] = 1
            A[b][a] = 1
        ev = np.linalg.eigvalsh(A)
        spectra.append(ev)
        print(f"G_{i} spectrum: min {ev[0]:.6f} max {ev[-1]:.6f} "
              f"distinct(round6) {len(set(np.round(ev,6)))}", flush=True)
    same = all(np.allclose(spectra[0], spectra[i], atol=1e-8) for i in range(4))
    print("all four spectra equal:", same, flush=True)

    ev0 = spectra[0]
    bipartite = abs(ev0[0] + 8) < 1e-8
    print("G_0 bipartite (eigenvalue -8 present):", bipartite, flush=True)

    # the graph is C25-invariant with 4 vertex orbits; verify the 4x4 Fourier blocks
    g0 = graphs[0]
    verts = g0["verts"]
    orbit_index = []
    for p in verts:
        orbit_index.append(orbit_of[p])
    fixed_orbit_ids = sorted(set(orbit_index))
    assert len(fixed_orbit_ids) == 4, fixed_orbit_ids
    # position of each vertex inside its Singer orbit, following g
    pos_in_orbit = {}
    for j in fixed_orbit_ids:
        for k, p in enumerate(porbs[j]):
            pos_in_orbit[p] = k
    # A_ab(d) = number of edges from orbit a position 0 to orbit b position d
    blocks_counts = {}
    repr_vertex = {j: porbs[j][0] for j in fixed_orbit_ids}
    adj = {}
    for a, b in g0["edges"]:
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    for ai, ja in enumerate(fixed_orbit_ids):
        for bi, jb in enumerate(fixed_orbit_ids):
            counts = [0] * 25
            v = repr_vertex[ja]
            for w in adj[g0["pos"][v]]:
                wp = verts[w]
                if orbit_of[wp] == jb:
                    counts[pos_in_orbit[wp]] += 1
            blocks_counts[(ai, bi)] = counts
    blocks = np.zeros((25, 4, 4), dtype=complex)
    omega = np.exp(2j * np.pi / 25)
    for k in range(25):
        for ai, ja in enumerate(fixed_orbit_ids):
            for bi, jb in enumerate(fixed_orbit_ids):
                c = blocks_counts[(ai, bi)]
                blocks[k][ai][bi] = sum(c[d] * omega ** (k * d) for d in range(25))
    fourier_ev = []
    for k in range(25):
        fourier_ev.extend(np.linalg.eigvalsh((blocks[k] + blocks[k].conj().T) / 2))
    fourier_ev = np.sort(np.real(fourier_ev))
    agree = np.allclose(fourier_ev, np.sort(ev0), atol=1e-6)
    print("spectrum = union of 25 Fourier 4x4 blocks:", agree, flush=True)
    print("distinct integer eigenvalues of G_0:",
          sorted({int(round(x)) for x in ev0 if abs(x - round(x)) < 1e-8}), flush=True)

    # validate the dictionary on the published 3-cover (line side m = 3).
    # Its coordinates are in the form_fmx basis, so this only runs in that basis.
    cover_factors = None
    cover = []
    if _FORM != "fmx":
        print("3-cover validation skipped (its coordinates are in the fmx basis)", flush=True)
    else:
      with open(SRC_THREE_COVER) as f:
        d = json.load(f)
        pt_of_vec = {geo.points[i]: i for i in range(geo.n)}
        line_of_pts = {frozenset(L): i for i, L in enumerate(geo.lines)}
        for ps in d["cover_lines_point_sets"]:
            key = frozenset(pt_of_vec[tuple(x)] for x in ps)
            lid = line_of_pts.get(key)
            assert lid is not None, ps
            cover.append(lid)
        assert len(set(cover)) == 150
        cover_factors = []
        for i in range(4):
            deg = [0] * 100
            chosen = set()
            for L in cover:
                a, b = line_slices[L][i]
                pa, pb = graphs[i]["pos"][a], graphs[i]["pos"][b]
                deg[pa] += 1
                deg[pb] += 1
                chosen.add(tuple(sorted((pa, pb))))
            assert len(chosen) == 150, (i, len(chosen))
            cover_factors.append({"degree_set": sorted(set(deg)), "edges": len(chosen)})
            assert set(deg) == {3}, (i, set(deg))
        print("3-cover is a simultaneous 3-factor in all four G_i: OK", flush=True)
    assert line_slices and len(line_slices) == 400

    # the point side has no twin: no union of 4 LINE orbits is a 2-cover
    lperm = [geo.image_line(perm, L) for L in range(geo.m)]
    assert sorted(lperm) == list(range(geo.m))
    lorbs = orbits(lperm, geo.m)
    assert sorted(len(o) for o in lorbs) == [25] * 16
    line_orbit_of = {}
    for k, o in enumerate(lorbs):
        for L in o:
            line_orbit_of[L] = k
    # incidence: how many lines of orbit k pass through point orbit j (per point)
    N = [[0] * 16 for _ in range(16)]
    for k, korb in enumerate(lorbs):
        p = porbs[0][0]
        for j, po in enumerate(porbs):
            N[k][j] = sum(1 for L in korb if po[0] in geo.lines[L])
    # LINE side: for each POINT orbit j, the number of chosen lines through a point
    # of orbit j must be m.  With c_k = 25 for k in comb, that is
    # sum_{k in comb} N[k][j] = m  for every j.  (The point-side test would sum over j.)
    line_side_two_covers = []
    for comb in itertools.combinations(range(16), 4):
        if all(sum(N[k][j] for k in comb) == 2 for j in range(16)):
            line_side_two_covers.append(comb)
    line_side_one_covers = []
    for comb in itertools.combinations(range(16), 2):  # 50 lines = 2 orbits
        if all(sum(N[k][j] for k in comb) == 1 for j in range(16)):
            line_side_one_covers.append(comb)
    print("line-orbit unions that are 2-covers:", line_side_two_covers, flush=True)

    out = {
        "geometry": {"points": geo.n, "lines": geo.m},
        "two_ovoid_orbit_sets": two_ovoids,
        "partition_is_disjoint_and_complete": True,
        "graphs": {
            "vertices": 100,
            "edges": 400,
            "regularity": 8,
            "line_edge_bijection": True,
            "spectra_all_equal": bool(same),
            "spectrum_digest_per_part": [
                __import__("hashlib").md5(
                    repr([round(float(x), 6) for x in ev]).encode()).hexdigest()[:16]
                for ev in spectra],
            "distinct_spectra_count": len({tuple(round(float(x), 6) for x in ev)
                                          for ev in spectra}),
            "spectrum_min": float(ev0[0]),
            "spectrum_max": float(ev0[-1]),
            "bipartite": bool(bipartite),
            "spectrum_equals_25_fourier_blocks": bool(agree),
            "distinct_integer_eigenvalues": sorted(
                {int(round(x)) for x in ev0 if abs(x - round(x)) < 1e-8}),
            "full_spectrum_rounded6": sorted(float(round(x, 6)) for x in ev0),
        },
        "dictionary": (
            "Y is an m-ovoid of the line side <=> for every i, the 100-vertex graph "
            "G_i built from the i-th 2-ovoid has Y inducing an m-factor."
        ),
        "three_cover_is_3_factor": cover_factors,
        "line_orbit_unions_that_are_2_covers": line_side_two_covers,
        "line_orbit_unions_that_are_1_covers": line_side_one_covers,
        "point_side_two_ovoids_for_contrast": two_ovoids,
        "point_side_has_no_twin": (
            "The dictionary needs a partition of the points into 2-ovoids. The point-side "
            "analogue would need four pairwise disjoint line-side 2-covers, whose existence "
            "is exactly the published open case Q(4,7) m=2."
        ),
        "note": (
            "Reformulation only. The necessary condition it yields (each G_i must have an "
            "m-factor) is vacuous: every 2k-regular graph has a 2-factor."
        ),
    }
    with open("output/factor_dictionary%s.json" % SUF, "w") as f:
        json.dump(out, f, indent=2)
    print("wrote output/factor_dictionary%s.json" % SUF, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
