"""Round 69: the fundamental-group lens on M(W(3,3)).

Two new invariants, neither computable from homology:

  * pi_1(M(W(3,3))) = 1, certified by Tietze elimination of the edge-path presentation;
  * every link of M is a *homotopy* sphere (pi_1 = 0 in dimension >= 2, a cycle in
    dimension 1, two points in dimension 0), which upgrades K2033's homology spheres.

Gates: the complex is rebuilt from scratch and its counts are compared with K2034/K2033.
Cross-check: for every 2-complex the abelianisation of the edge-path presentation must
reproduce the rank of the simplicial boundary matrix, which is an independent route to
b_1 (the words in `presentation` contain tree paths, so this is not the same matrix).
"""

import hashlib
import json
import os
import sys
import time

import pi1
import w33

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def f2_rank(rows, ncols):
    """Rank over F_2 of a list of row bitsets."""
    pivots = {}
    rank = 0
    for r in rows:
        while r:
            p = r.bit_length() - 1
            if p in pivots:
                r ^= pivots[p]
            else:
                pivots[p] = r
                rank += 1
                break
    return rank


def reduced_betti_f2(faces):
    """(reduced Betti numbers indexed by dimension, f-vector) of a simplicial complex."""
    by_size = {}
    for f in faces:
        if not f:
            continue
        by_size.setdefault(len(f), []).append(tuple(sorted(f)))
    dim = max(by_size) - 1 if by_size else -1
    fvec = tuple(len(by_size.get(k + 1, [])) for k in range(dim + 1))
    idx = {k: {f: i for i, f in enumerate(by_size.get(k + 1, []))} for k in range(dim + 1)}
    rank = {}
    for k in range(1, dim + 1):
        rows = []
        for f in by_size.get(k + 1, []):
            r = 0
            for j in range(k + 1):
                r |= 1 << idx[k - 1][f[:j] + f[j + 1:]]
            rows.append(r)
        rank[k] = f2_rank(rows, len(by_size.get(k, [])))
    red = []
    for k in range(dim + 1):
        red.append(len(by_size.get(k + 1, [])) - rank.get(k, 0) - rank.get(k + 1, 0))
    if red:
        red[0] -= 1  # reduced homology: augment by one (-1)-chain
    return red, fvec


def is_sphere_homology(red, dim):
    return red == [0] * dim + [1]


def abelianised_rank(n_gens, rels):
    """Rank over F_2 of the exponent-sum matrix of a presentation."""
    rows = []
    for r in rels:
        bits = 0
        for g in r:
            bits ^= 1 << (abs(g) - 1)
        rows.append(bits)
    return f2_rank(rows, n_gens)


def build_group(pts):
    idx = {p: i for i, p in enumerate(pts)}

    def transvection(v):
        out = []
        for p in pts:
            b = w33.form(p, v) % 3
            out.append(idx[w33.normalise(tuple(p[k] + b * v[k] for k in range(4)))])
        return tuple(out)

    gens = sorted({transvection(v) for v in pts} - {tuple(range(len(pts)))})
    return gens


def orbits(items, gens):
    unseen = set(items)
    out = []
    while unseen:
        rep = min(unseen)
        orb = {rep}
        frontier = [rep]
        while frontier:
            nxt = []
            for x in frontier:
                for g in gens:
                    y = tuple(sorted(g[p] for p in x))
                    if y not in orb:
                        orb.add(y)
                        nxt.append(y)
            frontier = nxt
        out.append((rep, len(orb)))
        unseen -= orb
    return sorted(out)


def link_two_skeleton(faces_by_size, s):
    """2-skeleton of the link of an s-face, built from faces of M only."""
    d = {}
    for k in (s + 1, s + 2, s + 3):
        for C in faces_by_size.get(k, []):
            for F in w33._subsets(C, s):
                d.setdefault(F, [set(), set(), set()])[k - s - 1].add(
                    tuple(x for x in C if x not in F))
    return d


def main():
    t0 = time.time()
    arts = {}
    pts = w33.points()
    ln = w33.lines(pts)
    caps = w33.enumerate_caps(pts)
    by_all = {}
    for c in caps:
        by_all.setdefault(len(c), []).append(c)
    maximal = w33.maximal_caps(caps)
    trapped = [c for c in maximal if len(c) == 4]
    M = w33.M_faces(caps, trapped)
    Mfac = w33.facets(M)
    Mset = set(M)
    by = {}
    for c in M:
        by.setdefault(len(c), []).append(c)

    # ---- gates against K2033 / K2034 -------------------------------------------------
    assert len(pts) == 40 and len(ln) == 40 and all(len(l) == 4 for l in ln)
    assert len(caps) == 40054
    assert [len(by_all.get(k, [])) for k in range(1, 8)] == [40, 540, 3240, 9450, 13824, 10080, 2880]
    assert len(maximal) == 2970 and len(trapped) == 90
    assert len(M) == 39964 and len(Mfac) == 2880 and all(len(f) == 7 for f in Mfac)
    assert Mset == set(caps) - set(trapped)
    arts["gates"] = {
        "points": 40, "lines": 40, "caps": 40054, "trapped_4caps": 90,
        "maximal_caps": 2970, "M_faces": 39964, "M_facets": 2880,
        "caps_by_size": {str(k): len(by_all.get(k, [])) for k in range(1, 8)},
        "M_faces_by_size": {str(k): len(by.get(k, [])) for k in range(1, 8)},
    }

    # ---- pi_1 of M -------------------------------------------------------------------
    V = set(range(40))
    E = set(by[2])
    T = set(by[3])
    n_g, rels, tree = pi1.presentation(40, E, T)
    status, live, nrel, longest, cert, nsub = pi1.tietze_certificate(n_g, rels)
    assert nsub == n_g, (nsub, n_g)
    # The guards, not the presentation, decide whether the greedy search stalls: with the
    # word-length guard raised, a second (sorted-adjacency depth-first) tree also
    # certifies triviality, at the cost of much longer intermediate words.
    alt = []
    for tree_kind in ("default", "sorted_dfs"):
        tree_use = None if tree_kind == "default" else _dfs_tree(40, E)
        nn, rr, _t = pi1.presentation(40, E, T, tree=tree_use)
        st, lv, nr, lw, _c, _ns = pi1.tietze_certificate(nn, rr, max_len=200000)
        alt.append({"tree": tree_kind, "status": st, "generators": nn,
                    "max_word_length": lw, "generators_left": lv})
    assert all(a["status"] == "trivial" for a in alt), alt
    arts["trees"] = alt
    b1_direct = len(E) - len(V) + 1 - f2_rank(
        [_row_bits(f, E) for f in T], len(E))
    b1_pres = n_g - abelianised_rank(n_g, rels)
    assert b1_direct == b1_pres == 0, (b1_direct, b1_pres)
    assert status == "trivial", status
    arts["pi1_M"] = {
        "status": status, "generators": n_g, "relations": len(rels),
        "max_word_length": longest, "tree_edges": len(tree),
        "b1_from_boundary": b1_direct, "b1_from_presentation": b1_pres,
        "vertices": len(V), "edges": len(E), "triangles": len(T),
        "certificate_sha256": cert, "substitutions": nsub,
    }

    # ---- links -----------------------------------------------------------------------
    gens = build_group(pts)
    link_rows = []
    for s in range(1, 7):
        d = link_two_skeleton(by, s)
        assert set(d) == set(by[s]), s
        orbs = orbits(list(d.keys()), gens)
        assert sum(o[1] for o in orbs) == len(d)
        for rep, mult in orbs:
            rset = set(rep)
            lkfac = {tuple(x for x in Q if x not in rset) for Q in Mfac if rset <= set(Q)}
            faces = w33.faces_of(lkfac)
            Vv, Ee, Tt = pi1.skeleton_2(faces)
            dim = max(len(f) for f in faces) - 1
            assert dim == 6 - s
            betti, fvec = reduced_betti_f2(faces)
            assert is_sphere_homology(betti, dim), (rep, betti, dim)
            if dim >= 2:
                st, lv, nr, lw = pi1.fundamental_group_status(Vv, Ee, Tt)
                simple = st == "trivial"
            else:
                st, lv, nr, lw = "not-needed", 0, 0, 0
                simple = None
            if dim == 0:
                homotopy_sphere = len(Vv) == 2 and not Ee
                kind = "S^0"
            elif dim == 1:
                homotopy_sphere = len(Ee) == len(Vv) and _connected(Vv, Ee)
                kind = "cycle"
            else:
                homotopy_sphere = bool(simple) and is_sphere_homology(betti, dim)
                kind = "sphere" if homotopy_sphere else "not-a-sphere"
            link_rows.append({
                "face_size": s, "dim": dim, "representative": list(rep),
                "multiplicity": mult, "vertices": len(Vv),
                "f_vector": list(fvec), "betti_f2": betti,
                "two_skeleton": [len(Vv), len(Ee), len(Tt)],
                "pi1_status": st, "pi1_generators_left": lv,
                "pi1_relations_left": nr, "pi1_max_word_length": lw,
                "simply_connected": simple,
                "homotopy_sphere": homotopy_sphere, "kind": kind,
            })
    # The 2,880 facets are an eleventh orbit; their link is the empty complex, i.e. S^{-1}.
    link_rows.append({
        "face_size": 7, "dim": -1, "representative": list(min(Mfac)),
        "multiplicity": len(Mfac), "vertices": 0, "f_vector": [], "betti_f2": [],
        "two_skeleton": [0, 0, 0], "pi1_status": "not-needed",
        "pi1_generators_left": 0, "pi1_relations_left": 0,
        "pi1_max_word_length": 0, "simply_connected": None,
        "homotopy_sphere": True, "kind": "S^-1",
    })
    assert all(r["homotopy_sphere"] for r in link_rows), link_rows
    covered = sum(r["multiplicity"] for r in link_rows)
    assert covered == len(M) == 39964, (covered, len(M))
    for s in range(1, 8):
        assert sum(r["multiplicity"] for r in link_rows if r["face_size"] == s) == len(by[s]), s
    arts["links"] = link_rows
    arts["face_orbits_by_size"] = {
        str(s): [{"multiplicity": m} for _, m in orbits(list(link_two_skeleton(by, s).keys()), gens)]
        for s in range(1, 7)
    }
    arts["group"] = {"name": "PSp(4,3)", "order": 25920, "generators": len(gens)}
    # The two S^0 orbits are abstractly the same complex (two points); every other pair
    # is separated by its f-vector, so there are 9 isomorphism types among 10 orbits.
    fvecs = [tuple(r["f_vector"]) for r in link_rows]
    arts["conclusion"] = {
        "pi1_M_trivial": True,
        "all_links_homotopy_spheres": True,
        "link_orbits": len(link_rows),
        "distinct_f_vectors": len(set(fvecs)),
        "covered_faces": covered,
    }
    arts["seconds"] = None  # deliberately excluded from the artifact below

    payload = {k: v for k, v in arts.items() if k != "seconds"}
    text = json.dumps(payload, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "fundamental.json"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print("sha256", digest)
    print("pi1(M):", arts["pi1_M"])
    for r in link_rows:
        print(f"  s={r['face_size']} dim={r['dim']} x{r['multiplicity']} nv={r['vertices']} "
              f"f={tuple(r['f_vector'])} beta={r['betti_f2']} pi1={r['pi1_status']} -> {r['kind']}")
    print("elapsed", round(time.time() - t0, 1), "s")
    return digest


def _dfs_tree(n_vertices, edges):
    """Depth-first spanning tree over sorted adjacency (a different tree from the
    stack-order one computed inside `presentation`)."""
    adj = {v: [] for v in range(n_vertices)}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    tree = set()
    stack = [(0, iter(sorted(adj[0])))]
    while stack:
        v, it = stack[-1]
        for w in it:
            if w not in seen:
                seen.add(w)
                tree.add((v, w) if v < w else (w, v))
                stack.append((w, iter(sorted(adj[w]))))
                break
        else:
            stack.pop()
    return tree


def _connected(V, E):
    adj = {v: set() for v in V}
    for a, b in E:
        adj[a].add(b)
        adj[b].add(a)
    seen = {next(iter(V))}
    stack = list(seen)
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    return len(seen) == len(V)


def _row_bits(f, E):
    index = {e: i for i, e in enumerate(sorted(E))}
    r = 0
    for j in range(3):
        r |= 1 << index[tuple(sorted(f[:j] + f[j + 1:]))]
    return r


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
