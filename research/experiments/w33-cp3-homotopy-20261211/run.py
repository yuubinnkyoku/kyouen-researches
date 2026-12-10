"""Driver: exact integral homology of the cap complexes, and the CP^3 comparison.

Usage:  python run.py [--write] [--only NAME]

Without --write it prints the table and its digest; with --write it also writes
output/cp3.json.  Canonical JSON, no timings, seeded construction: two runs are
byte-identical.

What is computed, and why each gate is here:

  * controls.  Exact homology of five small complexes with the *empty* matching
    (so the SNF and the assembly are exercised with no matching in the way),
    two of which must show torsion.  A pipeline that cannot produce Z/2 for
    RP^2 has no business reporting "no torsion" for a 39,964-face complex.
  * three boards x two sides where the compressed matrices are small enough
    (doily, GQ(2,4), W(3,3)); H(3,4) is recorded as skipped with the reason.
    Every row is gated on round 66's critical vector and integral Betti
    vector, on d^2 = 0, on the Euler characteristic, and on round 62's mod 2
    Betti numbers.
  * the same complex M(W(3,3)) compressed by a *different* acyclic matching.
    The invariant factors must not move.  This is the check on the compression
    itself: the SNF is deterministic, so agreement here is evidence that the
    homology does not depend on the matching, which is what Morse theory says.
  * the CP^3 comparison.  H_*(M;Z) = H_*(CP^3;Z) is the last input of the
    homotopy argument; the argument itself is a proof, not a computation, and
    is written out under "theorem" in the artifact so that the two cannot be
    confused.
"""

import hashlib
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cp3 as C  # noqa: E402


def _grid_torus():
    """The 3 x 3 grid torus: 9 vertices, 27 edges, 18 triangles, every edge in two."""
    def v(i, j):
        return 3 * (i % 3) + (j % 3)

    facets = []
    for i in range(3):
        for j in range(3):
            facets.append([v(i, j), v(i + 1, j), v(i, j + 1)])
            facets.append([v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)])
    return facets


# Small complexes whose exact homology is known by hand.  Facets, not faces.
# The expectations are the mathematical values, not values read off a run.
CONTROLS = {
    "circle": ([[0, 1], [1, 2], [2, 3], [3, 0]], [(0, 1, []), (1, 1, [])]),
    "sphere2": ([[0, 1, 2], [0, 1, 3], [0, 2, 3], [1, 2, 3]],
                [(0, 1, []), (1, 0, []), (2, 1, [])]),
    "torus": (_grid_torus(), [(0, 1, []), (1, 2, []), (2, 1, [])]),
    "projective_plane": ([[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
                          [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]],
                         [(0, 1, []), (1, 0, [2]), (2, 0, [])]),
    "projective_plane_wedge_circle": (
        [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
         [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3],
         [0, 6], [6, 7], [7, 0]],
        [(0, 1, []), (1, 1, [2]), (2, 0, [])]),
}

# H(3,4) is out of budget for this method, and it is excluded without loss:
# its free ranks already differ from CP^3's, and torsion cannot change a rank.
SKIPPED = {"H(3,4)": "compressed blocks are 5310 x 2334, which puts the Smith "
                     "normal form out of budget. Its mod 2 Betti vector already "
                     "differs from CP^3's, and beta_Z <= beta_F2, so the "
                     "exclusion is not affected."}

THEOREM = {
    "statement": "M(W(3,3)) is homotopy equivalent to CP^3.",
    "hypotheses": [
        "M is a closed topological 6-manifold (K2090), hence carries [M] and "
        "Poincare duality, and H^6(M;Z) = Z.",
        "H^2(M;Z) = Z: pi_1(M) = 1 (K2059) kills H_1, so H^2 = Hom(H_2,Z) = Z "
        "with H_2 = Z (computed here).",
        "The primitive generator w has <w^3,[M]> = -1 (K2067), so the "
        "classifying map of w has degree -1.",
    ],
    "argument": [
        "H^2(M;Z) = [M, CP^infinity] because CP^infinity is a K(Z,2); take the "
        "classifying map f0 of w.",
        "M is a 6-dimensional CW complex, so cellular approximation puts f0 "
        "into the 6-skeleton of CP^infinity, which is CP^3: f: M -> CP^3 with "
        "f^*iota = w.",
        "deg f = <f^*iota^3,[M]> = <w^3,[M]> = -1.",
        "A map of degree d of closed oriented n-manifolds has a transfer (the "
        "umkehr map f^! with f_* f^! = d), so |deg| = 1 makes f_*: H_k(M;Z) -> "
        "H_k(CP^3;Z) split surjective in every degree.  Only |deg| = 1 does: "
        "for |d| > 1 the same identity gives split surjectivity after inverting "
        "d, and the degree-2 map of S^1 is not split surjective on H_1.",
        "H_*(M;Z) = H_*(CP^3;Z) = (Z,0,Z,0,Z,0,Z) by the computation in this "
        "round.  A split surjection between isomorphic finitely generated free "
        "abelian groups is an isomorphism: Z^r/ker = Z^r forces ker = 0.",
        "M and CP^3 are simply connected, so a homology isomorphism is a "
        "homotopy equivalence (Whitehead).",
    ],
    "consequences": [
        "H^*(M;Z) = Z[w]/(w^4): f is a homotopy equivalence, so f^* is a ring "
        "isomorphism onto Z[iota]/(iota^4) with f^*iota = w.  The mod 2 ring "
        "alone does not determine the integral ring (iota^2 could be 3 times a "
        "generator); the ring isomorphism does.",
        "pi_i(M) = pi_i(CP^3): pi_2 = Z and pi_i = 0 for 3 <= i <= 6.",
        "All Stiefel-Whitney numbers vanish and the spin structure is unique "
        "(H^1(M;Z/2) = 0).",
    ],
    "not_claimed": [
        "Homeomorphism or diffeomorphism with CP^3.  A homotopy equivalence "
        "does not upgrade for free; in dimension 6 that is a surgery question "
        "about the structure set of CP^3, and this round does not settle it.",
        "Any statement about the triangulation being PL is out of scope of this "
        "artifact.  Round 79 (K2096) settles it separately: every link is a PL "
        "sphere, so M is a PL 6-manifold.  The homotopy argument above needs "
        "only the topological statement of K2090 and is unaffected either way.",
    ],
}


def build_controls():
    out = {}
    for name, (facets, expected) in CONTROLS.items():
        levels = C.masks_from_facets(facets)
        hom = C.simplicial_homology(levels)
        got = C.nonzero(hom)
        expected = [row for row in expected if row[1] or row[2]]
        if got != expected:
            C.fail("control %s disagrees with the hand computation" % name, got, expected)
        edges = _edge_multiplicities(facets)
        out[name] = {"facets": len(facets),
                     "f_vector": [len(level) for level in levels],
                     "edge_multiplicities": {str(k): v for k, v in sorted(edges.items())},
                     "homology": [[p, b, list(t)] for p, b, t in got],
                     "torsion": any(row[2] for row in got)}
    return out


def _edge_multiplicities(facets):
    from collections import Counter

    count = Counter()
    for t in facets:
        t = list(t)
        for a in range(len(t)):
            for b in range(a + 1, len(t)):
                count[tuple(sorted((t[a], t[b])))] += 1
    return Counter(count.values())


def main(argv):
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]
    write = "--write" in argv
    t_start = time.time()

    artifact = {"round": 78, "theorem": THEOREM, "controls": build_controls(),
                "boards": {}, "skipped": SKIPPED}

    for name in ("doily", "GQ(2,4)", "W(3,3)"):
        if only and name != only:
            continue
        for side in ("delta", "M"):
            row = C.analyse(name, side)
            artifact["boards"]["%s/%s" % (name, side)] = row
            print("%-14s faces %6d critical %5d betti %s torsion %s"
                  % (name + "/" + side, row["faces"], sum(row["critical"]),
                     row["betti"], row["torsion"]), flush=True)

    # A second, independent acyclic matching of the same complex.
    if not only or only == "W(3,3)":
        again = C.analyse("W(3,3)", "M", augment_budget=0, rng_seed=11,
                          gate_critical=False)
        first = artifact["boards"]["W(3,3)/M"]
        if again["critical"] == first["critical"]:
            C.fail("the second matching is not different: the check is vacuous",
                   again["critical"])
        if again["homology"] != first["homology"]:
            C.fail("homology depends on the matching", again["homology"],
                   first["homology"])
        artifact["second_matching"] = {
            "augment_budget": again["augment_budget"],
            "rng_seed": again["rng_seed"],
            "critical": again["critical"],
            "homology": again["homology"],
            "digest": again["digest"],
        }
        print("second matching %s -> same homology" % (again["critical"],), flush=True)

    # The comparison, on the one row where the hypotheses hold.
    m = artifact["boards"]["W(3,3)/M"]
    target = [[p, b, list(t)] for p, b, t in C.CP3_HOMOLOGY]
    others = sorted(key for key, row in artifact["boards"].items()
                    if key != "W(3,3)/M" and row["betti"] == [1, 0, 1, 0, 1, 0, 1])
    if others:
        C.fail("another row has the CP^3 Betti vector; the comparison is not unique", others)
    # Inputs are separated from outputs: the degree and pi_1 below are quoted
    # from K2067 and K2059, not computed here, and the artifact says so.
    artifact["inputs"] = {
        "closed_topological_6_manifold": {
            "source": "K2090",
            "recomputed_here": False,
            "role": "supplies [M], Poincare duality and H^6(M;Z) = Z",
        },
        "simply_connected": {
            "source": "K2059 (Tietze certificate for the 2-skeleton)",
            "recomputed_here": False,
            "derived_here": "the compressed model has no 1-cells, so its "
                            "2-skeleton is a wedge of 2-spheres and it is "
                            "1-connected; this is a second, independent route",
        },
        "degree_of_classifying_map": {
            "value": -1,
            "source": "K2067: <w^3,[M]> = -1728/12^3",
            "recomputed_here": False,
            "role": "|deg| = 1 is what makes f_* split surjective",
        },
    }
    artifact["cp3"] = {
        "homology": m["homology"],
        "target": target,
        "isomorphism": m["homology"] == target,
        "torsion_free": not m["torsion"],
        "dimension": 6,
        "critical_1_cells": m["critical"][1],
        "simply_connected_from_model": m["critical"][1] == 0,
        "other_rows_with_cp3_betti": others,
    }
    if not artifact["cp3"]["isomorphism"]:
        C.fail("M and CP^3 differ integrally; the homotopy conclusion does not hold")
    if m["critical"][1] != 0:
        C.fail("the compressed model has 1-cells; pi_1 is not free here",
               m["critical"])

    text = json.dumps(artifact, indent=1, sort_keys=True) + "\n"
    digest = hashlib.sha256(text.encode()).hexdigest()
    print("artifact sha256", digest, "in %.1fs" % (time.time() - t_start))
    if write:
        path = os.path.join(HERE, "output", "cp3.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
