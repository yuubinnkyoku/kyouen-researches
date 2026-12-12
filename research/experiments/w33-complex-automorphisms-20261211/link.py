"""Round 78, local half: is the whole symmetry already visible in one link?

Round 77 proved every link of M(W(3,3)) is an integral homology 5-sphere; round
76 counted the link types.  Neither asked how much symmetry a single link
carries.  Here the vertex link is built from M's facets, its own automorphism
group is computed, and that number is compared with two others:

    the vertex stabiliser of Aut(M), i.e. 51 840 / 40 = 1296,
    the image of that stabiliser inside Aut(link).

If |Aut(link)| equals the stabiliser's order, the whole collineation group of the
geometry can be read off one 27-vertex complex, and the link has no accidental
symmetry.  If it is larger, the link forgets less than the manifold -- the same
question as the global census, one dimension down.
"""

import itertools
import json
import os
import time

import auto
import boards

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")


def link_of_vertex(facets, v):
    """The link of ``v``, renumbered to 0..m-1, as (vertex_map, face_sets)."""
    incident = [f for f in facets if v in f]
    verts = sorted({x for f in incident for x in f if x != v})
    pos = {x: i for i, x in enumerate(verts)}
    faces = []
    for f in incident:
        rest = [x for x in f if x != v]
        for size in range(1, len(rest) + 1):
            for combo in itertools.combinations(sorted(rest), size):
                faces.append(frozenset(pos[x] for x in combo))
    return verts, faces


def induced_action(stabiliser, verts, v, n):
    """The stabiliser's permutation of the link's vertices."""
    pos = {x: i for i, x in enumerate(verts)}
    out = []
    for g in stabiliser:
        assert g[v] == v
        perm = []
        for x in verts:
            y = g[x]
            if y not in pos:
                return None
            perm.append(pos[y])
        out.append(tuple(perm))
    return out


def main():
    b, levels, stored, glabel = boards.build("W(3,3)", False)
    n = b["n"]
    facets = [tuple(auto._vertices(m)) for m in levels[-1]]
    report = {"board": "W(3,3)", "facets": len(facets), "vertex": 0}

    t0 = time.time()
    faces, _ = boards.maxcap_faces(levels)
    c = auto.Complex(n, faces, "W(3,3)/maxcap")
    order, witnesses, chain = c.aut_order()
    report["aut_order"] = order
    print("|Aut(M)| =", order, "%.1fs" % (time.time() - t0), flush=True)

    gens = auto.small_generating_set(stored, n)
    ok = all(c.is_automorphism(g) for g in gens)
    assert ok, "stored generators are not automorphisms of M"
    h0 = auto.closure(gens, n)
    extra = [w for w in witnesses if w not in h0]
    assert extra, "no witness outside the stored group: nothing to extend with"
    group = auto.closure(gens + [extra[0]], n)
    report["closed_order"] = len(group)
    assert len(group) == order, (len(group), order)
    report["stored_order"] = len(stored)

    verts, link_faces = link_of_vertex(facets, 0)
    report["link_vertices"] = len(verts)
    link = auto.Complex(len(verts), link_faces, "W(3,3)/maxcap/link0")
    report["link_f"] = link.f[1:]
    t0 = time.time()
    link_order, link_wit, link_chain = link.aut_order()
    report["link_aut_order"] = link_order
    report["link_chain"] = link_chain
    print("|Aut(link)| =", link_order, flush=True)

    stabiliser = [g for g in group if g[0] == 0]
    report["vertex_stabiliser"] = len(stabiliser)
    acts = induced_action(stabiliser, verts, 0, n)
    report["induced_action_defined"] = acts is not None
    image_gens = auto.small_generating_set(set(acts), len(verts))
    image = auto.closure(image_gens, len(verts))
    report["image_order"] = len(image)
    report["link_equals_stabiliser"] = link_order == len(stabiliser)
    report["link_equals_image"] = link_order == len(image)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "vertex-link-automorphisms.json"), "w",
              encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print(json.dumps({k: v for k, v in report.items() if k != "link_chain"}, indent=1))


if __name__ == "__main__":
    main()
