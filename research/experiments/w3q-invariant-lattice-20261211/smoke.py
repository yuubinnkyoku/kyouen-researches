"""Smoke test: do the controls behave the way the signed action says they must."""

import importlib.util
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)
R84 = os.path.join(EXP, "w3q-effective-homology-20261211")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


E = _load("effective84_smoke", os.path.join(R84, "effective.py"))
I = _load("invariant_smoke", os.path.join(HERE, "invariant.py"))


def mask(verts):
    out = 0
    for v in verts:
        out |= 1 << v
    return out


def facets_to_levels(facets):
    """Downward closure -> levels of bitmasks, grouped by dimension."""
    faces = set()
    for f in facets:
        ids = tuple(sorted(f))
        for r in range(1, len(ids) + 1):
            for combo in itertools.combinations(ids, r):
                faces.add(combo)
    by_dim = {}
    for face in faces:
        by_dim.setdefault(len(face) - 1, []).append(mask(face))
    return [sorted(by_dim.get(d, [])) for d in range(max(by_dim) + 1)]


def show(tag, levels, gens):
    out = I.fixed_homology(levels, gens, E)
    print("%-18s orbits=%-14s live=%-14s dead=%-8s H_*(C^G)=%s tors=%s"
          % (tag, out["orbit_counts"], out["live_orbits"], out["dead_orbits"],
             out["betti"], [t for t in out["torsion"] if t]))
    return out


# 1. one edge, ends swapped: under the unsigned action this would leave C_1^G = Z,
#    under the signed action the edge is fixed with sign -1 so C_1^G = 0.
show("edge_swap", [[mask([0]), mask([1])], [mask([0, 1])]], [(1, 0)])

# 2. two isolated points, trivial group
show("two_points", [[mask([0]), mask([1])]], [])

# 3. triangle with the 3-cycle: the 2-cell survives, the edge orbit dies
show("triangle_z3", facets_to_levels([(0, 1, 2)]), [(1, 2, 0)])

# 4. 4-cycle with the rotation: H_1(C) = Z but the fixed complex has nothing there
show("square_z4", facets_to_levels([(0, 1), (1, 2), (2, 3), (0, 3)]), [(1, 2, 3, 0)])

# 5. hollow tetrahedron with a 3-cycle of the vertices
show("sphere_tet_z3", facets_to_levels([(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
     [(1, 2, 0, 3)])

# 6. triangle as a graph (H_1 = Z) with the 3-cycle: every edge orbit dies, so the
#    fixed complex cannot see H_1 at all.
show("graph_triangle_z3", facets_to_levels([(0, 1), (1, 2), (0, 2)]), [(1, 2, 0)])

# 7. cone over the triangle with the 3-cycle: the cone is contractible, so the rank
#    of H_1(C^G) is 0 by T1 and whatever is left there is pure torsion.
show("cone_z3", facets_to_levels([(0, 1), (1, 2), (0, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3)]),
     [(1, 2, 0, 3)])
