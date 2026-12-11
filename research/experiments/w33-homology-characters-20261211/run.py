"""Round 82 driver: homology characters from fixed simplices, plus the controls.

The artifact is deterministic -- no timings, no timestamps, sorted keys -- so a
second run can be compared byte for byte, which is what the reproducibility test
does.  The sha256 pinned in the knowledge item is the sha256 of
`output/characters.json`, not of this file.

Controls are not decoration.  Two of them break something on purpose:

  * `sphere_reflection` is the boundary of a tetrahedron under a transposition:
    fourteen simplices, H_*(S^2) in degrees 0 and 2, and the answer is known
    independently -- a reflection reverses the orientation, so tr(g | H_2) = -1.
    Both routes must return it.
  * `rp2_no_two_degrees` is the six-vertex real projective plane: over Q it is
    concentrated in degree 0, so `character_value` must *refuse* rather than
    return the augmentation answer.  Its H_1 is Z/2, which is exactly the kind of
    torsion a rank formula cannot see.
"""

import hashlib
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import characters as C  # noqa: E402

RP2_FACETS = [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
              [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]]


def simplex_levels(facets):
    """All faces of the given facets, grouped by dimension."""
    faces = [set() for _ in range(max(len(f) for f in facets))]
    for facet in facets:
        n = len(facet)
        for k in range(1, n + 1):
            for combo in itertools.combinations(facet, k):
                mask = 0
                for v in combo:
                    mask |= 1 << v
                faces[k - 1].add(mask)
    return [sorted(s) for s in faces]


def controls():
    """Two complexes whose homology characters are known without this machinery."""
    tetra = [[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]]
    sphere = simplex_levels(tetra)
    beta_sphere = C.D80.betti(C.D80.exact_homology_of_masks(tetra))
    swap = (1, 0, 2, 3)
    d = C.two_degree(beta_sphere)
    value = C.character_value(sphere, beta_sphere, swap)
    index, bounds, reps = C.homology_basis(sphere, d)
    exact = C.trace_on(sphere, d, swap, index, bounds, reps)
    if value != -1 or exact != -1:
        C.fail("the reflection control did not return -1", value, exact)

    rp2 = simplex_levels(RP2_FACETS)
    rp2_beta = C.D80.betti(C.D80.exact_homology_of_masks(RP2_FACETS))
    refused = None
    try:
        C.character_value(rp2, rp2_beta, (1, 0, 2, 3, 4, 5))
    except RuntimeError as error:
        refused = str(error).split(":")[0]
    if refused is None:
        C.fail("the augmentation answer was returned for RP^2")
    index, bounds, reps = C.homology_basis(rp2, 1)
    if reps:
        C.fail("RP^2 has a rational H_1", len(reps))
    return {
        "sphere_reflection": {
            "beta": beta_sphere, "degree": d, "fixed_point_route": value,
            "exact_route": int(exact),
            "note": "a transposition of the tetrahedron reverses the orientation of S^2, "
                    "so tr(g | H_2) = -1 by the standard fact and by both routes here",
        },
        "rp2_no_two_degrees": {
            "beta": rp2_beta, "refused_with": refused, "rational_h1_rank": len(reps),
            "note": "over Q this complex is concentrated in degree 0; the formula must "
                    "refuse, and the exact route must find no rational H_1 although H_1 "
                    "is Z/2 -- the rank-facing statement cannot see that torsion",
        },
    }


def main(argv):
    out = {}
    for name in C.BOARDS:
        out[name] = C.analyse(name)
    artifact = {
        "round": 82,
        "theorem": ("Let a finite group act simplicially on a finite complex K whose "
                    "rational homology is concentrated in degrees 0 and d.  Then for every "
                    "g in the group, tr(g | H_d(K)) = (-1)^d (L_K(g) - 1), where L_K(g) is "
                    "the alternating sum of the signed numbers of fixed simplices.  No "
                    "boundary matrix enters."),
        "boards": out,
        "census": C.betti_census(),
        "controls": controls(),
    }
    path = os.path.join(HERE, "output", "characters.json")
    if len(argv) > 1:
        path = argv[1]
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    text = json.dumps(artifact, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    digest = main(sys.argv)
    print("sha256", digest)
