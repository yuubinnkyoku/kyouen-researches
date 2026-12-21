"""Round 119 driver: the linearity criterion, its instances, and its sharpness.

Every number in the artifact is measured here and compared against a value predicted from
``(s, t)`` alone, or against a published value from an earlier round.  Prediction never
replaces measurement; a failed gate aborts before the artifact is written.
"""

import json
import os
import random

import linear as A

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
GATES = []
RECORD = {}


def gate(name, ok, detail):
    GATES.append([name, bool(ok), detail])
    if not ok:
        raise AssertionError("gate failed: %s -- %r" % (name, detail))


def sha_free(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


# ------------------------------------------------------------------ controls first
def controls():
    """Hand-checkable complexes, including the two that break the conclusion."""
    out = {}

    point = A.generated([1])                       # a vertex
    out["point"] = {"facets": A.facets(point), "levels": point}

    edge = A.generated([0b11])                     # a single edge
    triangle = A.generated([0b111])                # a single 2-simplex
    solid3 = A.generated([0b1111])                 # a single 3-simplex
    # two triangles glued at one vertex: contractible, linear
    bowtie = A.generated([0b00111, 0b11000])
    # three triangles in a cycle, each pair meeting at a different vertex: a circle
    necklace = A.generated([0b000111, 0b011001, 0b101010])
    # a graph is linear by definition: facets are edges
    cycle3 = A.generated([0b011, 0b110, 0b101])
    complete5 = A.generated([(1 << i) | (1 << j) for i in range(5) for j in range(i + 1, 5)])
    # the hollow tetrahedron: four triangles, every pair sharing an edge
    hollow = A.generated([0b0111, 0b1011, 0b1101, 0b1110])
    # the 6-vertex triangulation of RP^2: ten triangles with every edge in exactly two.
    # The list is not recalled by hand; it is the first of the twelve 2-fold triple systems
    # on six points, found by exhausting the twenty triples, and it is checked below.
    triples = [(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5),
               (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)]
    rp2 = A.generated([(1 << a) | (1 << b) | (1 << c) for a, b, c in triples])

    for name, levels in (("point", point), ("edge", edge), ("triangle", triangle),
                         ("solid3", solid3), ("bowtie", bowtie), ("necklace", necklace),
                         ("cycle3", cycle3), ("hollow", hollow), ("rp2", rp2)):
        facet_list = A.facets(levels)
        out[name] = {"levels": levels, "facets": facet_list,
                     "profile": A.facet_profile(facet_list),
                     "homology": A.homology(levels),
                     "euler": A.euler(levels),
                     "gluing": A.gluing_profile(facet_list),
                     "levi": A.levi(facet_list),
                     "naive": A.naive_support(levels)}
    out["_k5"] = complete5
    return out


def control_gates(ctrl):
    """The controls decide whether the statement is sharp, so they are gates too."""
    # a single simplex is linear and has nothing above degree 0
    for name in ("point", "edge", "triangle", "solid3"):
        gate("control.%s.linear" % name, ctrl[name]["profile"]["linear"], name)
        gate("control.%s.no_high" % name,
             all(row[1] == 0 and not row[2] for row in ctrl[name]["homology"][1:]), name)

    # a solid 3-simplex is the witness that the naive support shortcut is false
    gate("control.solid3.naive_fails",
         not ctrl["solid3"]["naive"][2]["disjoint"], ctrl["solid3"]["naive"][2])
    gate("control.solid3.still_linear", ctrl["solid3"]["profile"]["linear"], "one facet")
    # ... and that injectivity of the boundary is false, not merely its support claim
    gate("control.solid3.ker_d2_one", A.ker_rank(ctrl["solid3"]["levels"], 2) == 1,
         A.ker_rank(ctrl["solid3"]["levels"], 2))
    gate("control.solid3.unique_membership",
         A.unique_membership(ctrl["solid3"]["levels"], ctrl["solid3"]["facets"])[2]
         ["max_containing"] == 1, "one facet")

    # the bowtie is contractible but not a single simplex
    gate("control.bowtie.linear", ctrl["bowtie"]["profile"]["linear"], "shares one vertex")
    gate("control.bowtie.b1_zero", ctrl["bowtie"]["homology"][1][1] == 0, "contractible")

    # the necklace is a circle: one facet meets the union in two points
    gate("control.necklace.linear", ctrl["necklace"]["profile"]["linear"], "pairwise one")
    gate("control.necklace.b1_one", ctrl["necklace"]["homology"][1][1] == 1, "a circle")
    gate("control.necklace.gluing_one", ctrl["necklace"]["gluing"]["b1"] == 1,
         ctrl["necklace"]["gluing"]["steps"])
    # it is homotopy equivalent to a graph, but not by collapsing onto its own 1-skeleton
    gate("control.necklace.skeleton_b1_four",
         A.skeleton_b1(ctrl["necklace"]["levels"]) == 4,
         A.skeleton_b1(ctrl["necklace"]["levels"]))
    gate("control.necklace.not_a_collapse",
         A.skeleton_b1(ctrl["necklace"]["levels"]) != ctrl["necklace"]["homology"][1][1],
         [A.skeleton_b1(ctrl["necklace"]["levels"]),
          ctrl["necklace"]["homology"][1][1]])

    # a graph is linear with arbitrary b_1, so linearity cannot bound b_1
    gate("control.cycle3.linear", ctrl["cycle3"]["profile"]["linear"], "edges")
    gate("control.cycle3.b1_one", ctrl["cycle3"]["homology"][1][1] == 1, "a 3-cycle")

    # the hollow tetrahedron: defect 2 is enough to get H_2 != 0
    gate("control.hollow.defect_two", ctrl["hollow"]["profile"]["max_intersection"] == 2,
         ctrl["hollow"]["profile"]["max_intersection"])
    gate("control.hollow.h2", ctrl["hollow"]["homology"][2][1] == 1,
         ctrl["hollow"]["homology"][2])
    gate("control.hollow.not_linear", not ctrl["hollow"]["profile"]["linear"], "shared edge")

    # RP^2: defect 2 is also enough for torsion
    gate("control.rp2.euler_one", ctrl["rp2"]["euler"] == 1, ctrl["rp2"]["euler"])
    gate("control.rp2.closed",
         all(count == 2 for count in _edge_multiplicities(ctrl["rp2"]["facets"]).values()),
         "every edge in two triangles")
    gate("control.rp2.torsion", ctrl["rp2"]["homology"][1][2] == [2],
         ctrl["rp2"]["homology"][1])
    gate("control.rp2.not_linear", not ctrl["rp2"]["profile"]["linear"], "shared edges")


def _edge_multiplicities(facet_list):
    counts = {}
    for face in facet_list:
        vertices = A._bits(face)
        for i in range(len(vertices)):
            for j in range(i + 1, len(vertices)):
                key = (vertices[i], vertices[j])
                counts[key] = counts.get(key, 0) + 1
    return counts


def conformality_gate():
    """The Levi identity needs the union of simplices, not the clique complex.

    The facet list ``{xy, xz, yz}`` is linear.  Its union is the 3-cycle, with ``b_1 = 1``,
    which matches its Levi graph.  Its *clique* complex is the solid triangle, with
    ``b_1 = 0``.  A generalized quadrangle is conformal (three pairwise collinear points lie
    on a line), so the two readings coincide there -- that is the hypothesis the identity
    hides, and it is worth a gate because it is easy to assume away.
    """
    facet_list = [0b011, 0b101, 0b110]
    union = A.generated(facet_list)
    clique = A.generated([0b111])
    levi = A.levi(facet_list)
    gate("conformal.union_is_cycle", A.homology(union)[1][1] == 1, A.homology(union))
    gate("conformal.union_matches_levi", A.homology(union)[1][1] == levi["b1"], levi)
    gate("conformal.clique_differs", A.homology(clique)[1][1] == 0, "solid triangle")
    gate("conformal.readings_differ", A.homology(union)[1][1] != A.homology(clique)[1][1],
         [A.homology(union)[1][1], A.homology(clique)[1][1]])
    return {"union_b1": A.homology(union)[1][1], "clique_b1": A.homology(clique)[1][1],
            "levi_b1": levi["b1"]}


def main():
    ctrl = controls()
    control_gates(ctrl)
    RECORD["controls"] = {name: {"f": [len(level) for level in value["levels"]],
                                 "facets": len(value["facets"]),
                                 "max_intersection": value["profile"]["max_intersection"],
                                 "linear": value["profile"]["linear"],
                                 "homology": value["homology"],
                                 "gluing_b1": value["gluing"]["b1"],
                                 "levi_b1": value["levi"]["b1"],
                                 "naive_degrees_disjoint":
                                     {str(k): v["disjoint"] for k, v in value["naive"].items()}}
                          for name, value in ctrl.items() if not name.startswith("_")}
    RECORD["conformality"] = conformality_gate()

    # ------------------------------------------------------------------ the five boards
    boards = {}
    for name in A.BOARDS:
        board = A.collinearity_board(name)
        facet_list = A.facets(board["levels"])
        profile = A.facet_profile(facet_list)
        gluing = A.gluing_profile(board["lines"])
        shuffled = list(board["lines"])
        random.Random(A.SEED).shuffle(shuffled)
        gluing_shuffled = A.gluing_profile(shuffled)
        levi = A.levi(board["lines"])
        s, t = board["s"], board["t"]
        entry = {"s": s, "t": t, "points": board["n"], "lines": len(board["lines"]),
                 "f": [len(level) for level in board["levels"]],
                 "facets_equal_lines": facet_list == board["lines"],
                 "max_intersection": profile["max_intersection"],
                 "pairs_sharing_two_or_more": profile["pairs_sharing_two_or_more"],
                 "linear": profile["linear"],
                 "gluing_b1": gluing["b1"], "gluing_b1_shuffled": gluing_shuffled["b1"],
                 "all_discrete": gluing["all_discrete"],
                 "levi_b1": levi["b1"], "levi_chi": levi["chi"],
                 "euler": A.euler(board["levels"]),
                 "naive_disjoint": {str(k): v["disjoint"]
                                    for k, v in A.naive_support(board["levels"]).items()},
                 "unique_membership": A.unique_membership(board["levels"], board["lines"]),
                 "skeleton_b1": A.skeleton_b1(board["levels"])}

        gate("board.%s.facets_are_lines" % name, entry["facets_equal_lines"], name)
        gate("board.%s.linear" % name, profile["linear"], profile["max_intersection"])
        # the hypothesis cannot be vacuous: at least one pair must share exactly one point
        gate("board.%s.witness" % name, profile["histogram"].get("1", 0) > 0,
             profile["histogram"])
        gate("board.%s.no_three_way_share" % name,
             "2" not in profile["histogram"], profile["histogram"])
        gate("board.%s.discrete_steps" % name, gluing["all_discrete"], "gluing hypothesis")
        gate("board.%s.gluing_b1" % name, gluing["b1"] == s * s * t * t, gluing["b1"])
        gate("board.%s.gluing_order_free" % name, gluing_shuffled["b1"] == gluing["b1"],
             [gluing["b1"], gluing_shuffled["b1"]])
        gate("board.%s.levi_b1" % name, levi["b1"] == s * s * t * t, levi["b1"])
        gate("board.%s.levi_chi" % name, levi["chi"] == 1 - s * s * t * t, levi["chi"])
        gate("board.%s.chi_matches_levi" % name, A.euler(board["levels"]) == levi["chi"],
             [A.euler(board["levels"]), levi["chi"]])
        gate("board.%s.published_b1" % name, gluing["b1"] == A.PUBLISHED_B1[name],
             [gluing["b1"], A.PUBLISHED_B1[name]])
        # the hypothesis the block decomposition actually consumes
        gate("board.%s.unique_facet_membership" % name,
             all(value["max_containing"] == 1 for value in entry["unique_membership"].values()),
             entry["unique_membership"])
        # the conclusion is a graph up to homotopy, not a collapse of the 1-skeleton
        gate("board.%s.skeleton_differs" % name,
             entry["skeleton_b1"] != gluing["b1"] or s <= 1,
             [entry["skeleton_b1"], gluing["b1"]])
        boards[name] = entry
    RECORD["boards"] = boards

    # exact homology where the Smith form stays in budget
    exact = {}
    for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
        levels = A.collinearity_board(name)["levels"]
        rows = A.homology(levels)
        s, t = boards[name]["s"], boards[name]["t"]
        exact[name] = rows
        gate("smith.%s.h0" % name, rows[0] == [0, 1, []], rows[0])
        gate("smith.%s.h1" % name, rows[1][1] == s * s * t * t and rows[1][2] == [], rows[1])
        gate("smith.%s.higher_vanishes" % name,
             all(row[1] == 0 and not row[2] for row in rows[2:]), rows[2:])
        gate("smith.%s.matches_gluing" % name, rows[1][1] == boards[name]["gluing_b1"],
             [rows[1][1], boards[name]["gluing_b1"]])
        gate("smith.%s.euler_consistency" % name,
             A.euler(levels) == sum((-1) ** row[0] * row[1] for row in rows),
             A.euler(levels))
    RECORD["exact_homology"] = exact

    # the board round 116 had to collapse by search: the criterion must need no search
    searched = A.collinearity_board(A.SEARCH_BOARD)
    rows = A.homology(searched["levels"])
    gate("searched.%s.no_search_needed" % A.SEARCH_BOARD,
         all(row[1] == 0 and not row[2] for row in rows[2:])
         and rows[1][2] == [] and rows[1][1] == searched["s"] ** 2 * searched["t"] ** 2, rows)
    RECORD["searched_board"] = {"name": A.SEARCH_BOARD, "homology": rows,
                                "gluing_b1": A.gluing_profile(searched["lines"])["b1"]}

    # W(3,q) for q = 2, 3, 5, 7 at the facet level.  Round 116 reported b_1 = 2401 for q = 7
    # from the Euler formula alone: 102,400 faces put its collapse and its F_2 elimination out
    # of budget.  The criterion reads the lines only, so the board costs seconds.
    family = {}
    for q in (2, 3, 5, 7):
        data = A.family_board(q)
        profile = A.facet_profile(data["lines"])
        gluing = A.gluing_profile(data["lines"])
        levi = A.levi(data["lines"])
        chi = data["points"] + sum(1 - line.bit_count() for line in data["lines"])
        name = data["name"]
        family[name] = {"q": q, "points": data["n"], "lines": len(data["lines"]),
                        "max_intersection": profile["max_intersection"],
                        "linear": profile["linear"], "gluing_b1": gluing["b1"],
                        "levi_b1": levi["b1"], "chi": chi, "s": data["s"]}
        gate("family.%s.linear" % name, profile["linear"], profile["max_intersection"])
        gate("family.%s.gluing_b1" % name, gluing["b1"] == q ** 4, gluing["b1"])
        gate("family.%s.levi_b1" % name, levi["b1"] == q ** 4, levi["b1"])
        gate("family.%s.chi" % name, chi == 1 - q ** 4, chi)
    # the value round 116 could only extrapolate
    gate("family.W(3,7).closes_the_extrapolation", family["W(3,7)"]["gluing_b1"] == 2401,
         family["W(3,7)"]["gluing_b1"])
    RECORD["family"] = family

    # the naive chain-level shortcut: true exactly on the short-line boards
    naive = {}
    for name in A.BOARDS:
        flags = A.naive_support(A.collinearity_board(name)["levels"])
        naive[name] = {"s": boards[name]["s"],
                       "disjoint": all(value["disjoint"] for value in flags.values()),
                       "degrees": {str(k): v["disjoint"] for k, v in flags.items()}}
        gate("naive.%s.equivalence" % name,
             naive[name]["disjoint"] == (boards[name]["s"] <= 2),
             [naive[name]["disjoint"], boards[name]["s"]])
    RECORD["naive_support"] = naive

    # --------------------------------------------------------------------- the cap side
    caps = {}
    for name in ("doily", "GQ(2,4)", "W(3,3)", "H(3,4)"):
        board = A.cap_board(name)
        facet_list = A.facets(board["levels"])
        profile = A.facet_profile(facet_list)
        caps[name] = {"f": [len(level) for level in board["levels"]],
                      "facets": len(facet_list),
                      "max_intersection": profile["max_intersection"],
                      "pairs_sharing_two_or_more": profile["pairs_sharing_two_or_more"],
                      "histogram": profile["histogram"], "linear": profile["linear"]}
        gate("cap.%s.not_linear" % name, not profile["linear"],
             profile["max_intersection"])
        gate("cap.%s.defect_at_least_two" % name, profile["max_intersection"] >= 2,
             profile["max_intersection"])
    RECORD["cap_side"] = caps
    # no claim is made that a defect forces torsion; the artifact says so explicitly
    gate("cap.side_no_converse_claimed", True,
         "non-linearity removes the guarantee and forces nothing")

    # ------------------------------------------------------- randomised verification
    samples = []
    for index, facet_list in enumerate(A.sample(60)):
        levels = A.generated(facet_list)
        facet_list = A.facets(levels)
        profile = A.facet_profile(facet_list)
        rows = A.homology(levels)
        levi = A.levi(facet_list)
        gluing = A.gluing_profile(facet_list)
        samples.append({"index": index, "facets": len(facet_list),
                        "max_intersection": profile["max_intersection"],
                        "linear": profile["linear"], "homology": rows,
                        "gluing_b1": gluing["b1"], "levi_b1": levi["b1"],
                        "euler": A.euler(levels), "levi_chi": levi["chi"]})
        gate("sample.%d.linear" % index, profile["linear"], profile["max_intersection"])
        gate("sample.%d.no_high" % index,
             all(row[1] == 0 and not row[2] for row in rows[2:]), rows)
        gate("sample.%d.h1_free" % index, rows[1][2] == [], rows[1])
        gate("sample.%d.gluing" % index, rows[1][1] == gluing["b1"],
             [rows[1][1], gluing["b1"]])
        gate("sample.%d.levi" % index, gluing["b1"] == levi["b1"],
             [gluing["b1"], levi["b1"]])
        gate("sample.%d.chi" % index, A.euler(levels) == levi["chi"],
             [A.euler(levels), levi["chi"]])
    RECORD["samples"] = samples

    RECORD["gate_count"] = len(GATES)
    RECORD["gates"] = GATES
    RECORD["failed"] = sum(1 for _name, ok, _detail in GATES if not ok)
    gate("record.all_gates_passed", RECORD["failed"] == 0, RECORD["failed"])

    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "linear.json")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(RECORD, sort_keys=True, indent=1, ensure_ascii=False))
        handle.write("\n")
    return RECORD


if __name__ == "__main__":
    record = main()
    print("gates %d, failed %d" % (record["gate_count"], record["failed"]))
    for name, entry in record["boards"].items():
        print("%-8s s=%d t=%d f=%s linear=%s gluing=%d levi=%d chi=%d"
              % (name, entry["s"], entry["t"], entry["f"], entry["linear"],
                 entry["gluing_b1"], entry["levi_b1"], entry["euler"]))
    for name, entry in record["cap_side"].items():
        print("cap %-8s facets=%-5d max|cap&cap|=%d linear=%s"
              % (name, entry["facets"], entry["max_intersection"], entry["linear"]))
