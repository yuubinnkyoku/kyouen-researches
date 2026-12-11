"""Round 83 driver: perfect Morse certificates for the maximum-cap complexes.

The certificate is the pair list itself.  What this driver adds is the search:
round 65's matching is *certified* (acyclic, gated) but not perfect -- 196
critical 3-cells against 190 for GQ(2,4) -- and the gap is closed by Forman
cancellation, the one move that provably lowers the critical count without
destroying acyclicity.  K1990's corollary then turns a perfect certificate
into a homotopy type: critical cells in one positive degree d only means the
complex is a wedge of spheres.

The parity reading (see `perfect.py`) is what makes the search navigable:
pairs join an even- to an odd-dimensional face, so a perfect certificate is a
matching with prescribed unmatched counts, and cycles can be re-paired -- a
move that keeps every critical count -- instead of deleted.

Deterministic: fixed seeds, no timings in the artifact, sorted keys.
"""

import hashlib
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import perfect as P  # noqa: E402

M = P.M
SEED = 20261211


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


def grid_torus():
    """The 3x3 grid torus: 9 vertices, 27 edges, 18 triangles, chi = 0."""
    facets = []
    for i in range(3):
        for j in range(3):
            def v(a, b):
                return (a % 3) * 3 + (b % 3)
            facets.append([v(i, j), v(i + 1, j), v(i, j + 1)])
            facets.append([v(i + 1, j), v(i, j + 1), v(i + 1, j + 1)])
    return facets


RP2_FACETS = [[0, 1, 2], [0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1],
              [1, 2, 4], [2, 3, 5], [3, 4, 1], [4, 5, 2], [5, 1, 3]]


def excess(critical, betti):
    return sum(max(0, c - b) for c, b in zip(critical, list(betti) + [0] * 12))


def run_board(board, side, betti, seeds):
    """Round 65's certificate, then cancellation, over a fixed seed list.

    The seed only steers round 65's cycle repair, and it matters: cancellation
    is a local move, so a different starting matching lands in a different
    local optimum.  Every attempt is recorded, and the best one is verified
    again by round 65's verifier, which knows nothing about the search.
    """
    delta_levels, m_levels = M.board_complexes(board)
    levels = delta_levels if side == "delta" else m_levels
    adj = P.incidence(levels)
    trials = []
    best = None
    for seed in seeds:
        report, low = M.certificate(levels, betti, augment_budget=4000, rng_seed=seed)
        start = list(report["critical"])
        low, log = P.cancel_all(levels, low, adj)
        final = M.verify_certificate(levels, list(low.items()))
        trial = {"seed": seed, "critical_round65": start,
                 "critical": final["critical"], "cancellations": len(log),
                 "euler": final["euler"],
                 "digest": hashlib.sha256(
                     "|".join(str(a) for a in sorted(low)).encode("ascii")).hexdigest()}
        trials.append(trial)
        score = (final["critical"] != list(betti), excess(final["critical"], betti))
        if best is None or score < best[0]:
            best = (score, trial, low)
    _score, trial, low = best
    perfect = trial["critical"] == list(betti)
    out = {
        "board": board, "side": side,
        "f_vector": [len(level) for level in levels],
        "betti": list(betti),
        "searched_seeds": list(seeds),
        "trials": trials,
        "critical": trial["critical"],
        "pairs": (sum(len(level) for level in levels) - sum(trial["critical"])) // 2,
        "perfect": perfect,
        "wedge": perfect and M.wedge_condition(trial["critical"]),
        "euler_faces": trial["euler"],
        "digest": trial["digest"],
    }
    positive = [i for i, c in enumerate(trial["critical"]) if c > 0 and i >= 1]
    if out["wedge"]:
        out["claim"] = ("K is homotopy equivalent to a wedge of %d spheres of dimension %d"
                        % (trial["critical"][positive[0]], positive[0]))
    elif perfect:
        out["claim"] = ("a perfect certificate exists, but the critical cells occupy "
                        "more than one positive degree, so no homotopy type is claimed")
    else:
        out["claim"] = ("no homotopy type is claimed: residual critical cells %s"
                        % (trial["critical"],))
    return out


def main(argv):
    boards = []
    for board, side, betti, seeds in (
            ("doily", "M", [1, 10, 0, 0, 0], (7,)),
            ("doily", "delta", [1, 0, 10, 0, 0], (7,)),
            ("GQ(2,4)", "M", [1, 0, 0, 190, 0, 0], (7,)),
            ("GQ(2,4)", "delta", [1, 0, 0, 0, 26, 0], (7, 3, 5, 11, 20261211))):
        boards.append(run_board(board, side, betti, seeds))

    controls = {}

    # The torus is perfect for its Betti vector but is not a wedge: two positive
    # degrees are occupied, which is exactly the hypothesis the corollary needs.
    torus = simplex_levels(grid_torus())
    torus_beta = [1, 2, 1]
    report, low = M.certificate(torus, torus_beta, augment_budget=200, rng_seed=SEED)
    final = M.verify_certificate(torus, list(low.items()))
    controls["torus_two_positive_degrees"] = {
        "f_vector": [len(level) for level in torus],
        "betti": torus_beta, "critical": final["critical"],
        "perfect": final["critical"] == torus_beta,
        "wedge": final["critical"] == torus_beta and M.wedge_condition(final["critical"]),
        "note": "perfect and still not a wedge claim: wedge_condition refuses two "
                "positive degrees, and the Euler gate alone would not catch this",
    }

    # RP^2 against its integral Betti vector: the Euler gate must refuse, because
    # a perfect certificate would prove H_1 = 0, which is false.
    rp2 = simplex_levels(RP2_FACETS)
    refused = None
    try:
        report, low = M.certificate(rp2, [1, 0, 1], augment_budget=200, rng_seed=SEED)
        if low is not None:
            M.verify_certificate(rp2, list(low.items()))
            refused = "accepted"
        else:
            refused = "search failed: " + str(report.get("stage", report.get("free")))
    except AssertionError as error:
        refused = "rejected: " + str(error)[:120]
    controls["rp2_integral_betti"] = {
        "f_vector": [len(level) for level in rp2],
        "betti": [1, 0, 1], "outcome": refused,
        "note": "H_1(RP^2) = Z/2, so no perfect certificate exists; the Euler "
                "characteristic gate is what refuses it",
    }

    # A wrong target on a board that does have a perfect certificate: the search
    # must not land on it.  One too few 3-cells is an Euler mismatch.
    delta_levels, m_levels = M.board_complexes("GQ(2,4)")
    adj = P.incidence(m_levels)
    try:
        report, low = M.certificate(m_levels, [1, 0, 0, 189, 0, 0], augment_budget=0,
                                    rng_seed=SEED)
        outcome = {"perfect": report.get("perfect"),
                   "stage": report.get("stage", "reconcile")}
    except AssertionError as error:
        outcome = {"perfect": False, "stage": "morse inequality", "detail": str(error)[:160]}
    controls["wrong_target_gq24"] = {
        "betti": [1, 0, 0, 189, 0, 0], "outcome": outcome,
        "note": "the true vector has 190; asking for 189 must fail, and round 65's "
                "own Morse-inequality gate is what catches it",
    }

    artifact = {
        "round": 83,
        "theorem": (
            "Let K be a finite simplicial complex with an acyclic matching whose "
            "critical cells occupy degrees 0 and a single positive degree d.  Then "
            "K is homotopy equivalent to a wedge of (#critical d-cells) d-spheres "
            "(round 65's Morse certificate, K1990's corollary).  The pair set is a "
            "matching in the bipartite graph of even- against odd-dimensional faces, "
            "so a perfect certificate is a matching with prescribed unmatched counts; "
            "V-cycles can be re-paired and critical pairs cancelled by rotating the "
            "pairing along a descent path, both of which keep every critical count."),
        "boards": boards,
        "controls": controls,
    }
    path = os.path.join(HERE, "output", "perfect.json")
    if len(argv) > 1:
        path = argv[1]
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    text = json.dumps(artifact, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    print("sha256", main(sys.argv))
