"""Spreads of W(3,5) and the scoped cap lemma (proof, not heuristic).

A *spread* is a set of 26 pairwise disjoint lines covering all 156 points.
For a spread S and any point set C:

    sum_{L in S} |C cap L| = |C|          (each point of C is on exactly one L in S)
 => sum_{L in S} (|C cap L| - 1) = |C| - 26.

If C blocks every line then |C cap L| >= 1 for all L, so every term is >= 0 and

    |C cap L| - 1 <= |C| - 26   for every L in S,  i.e.  |C cap L| <= |C| - 25.

Hence, for ANY line L (every line lies in some spread, verified below):

    |C| = 28  =>  |C cap L| <= 3     (cap 3 is VALID at k = 28)
    |C| = 29  =>  |C cap L| <= 4     (cap 4 is VALID at k = 29; cap 3 is NOT)

The k = 29 half is sharp: the known 29-witness has 4 points on line 122.

Writes spreads.json (certificates) and fact_cap_bounds.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pencil_ilp as P  # noqa: E402


def all_spreads(lines, nv, max_spreads=100000, node_cap=5_000_000):
    through = [[] for _ in range(nv)]
    for j, L in enumerate(lines):
        for p in L:
            through[p].append(j)
    Kset = [frozenset(L) for L in lines]
    out = []
    nodes = [0]

    def rec(covered, chosen):
        nodes[0] += 1
        if nodes[0] > node_cap or len(out) >= max_spreads:
            return
        if len(covered) == nv:
            out.append(tuple(sorted(chosen)))
            return
        p = min(set(range(nv)) - covered)
        for j in through[p]:
            if Kset[j] & covered:
                continue
            rec(covered | Kset[j], chosen + [j])

    rec(frozenset(), [])
    # the search branches on the lowest uncovered point and tries all lines through
    # it, so it is exhaustive unless a cap was hit
    complete = nodes[0] <= node_cap and len(out) < max_spreads
    return out, nodes[0], complete


def main():
    nv, lines = P.load_board()
    adj = P.build_adj(nv, lines)
    spreads, nodes, complete = all_spreads(lines, nv)
    spreads = sorted(set(spreads))
    Kset = [set(L) for L in lines]
    # validate every enumerated spread
    bad = 0
    for S in spreads:
        pts = [p for j in S for p in Kset[j]]
        if len(S) != 26 or len(pts) != 156 or len(set(pts)) != 156:
            bad += 1
        for a, b in ((a, b) for i, a in enumerate(S) for b in S[i + 1:]):
            if Kset[a] & Kset[b]:
                bad += 1
                break
    inc = [0] * len(lines)
    for S in spreads:
        for j in S:
            inc[j] += 1
    out = {
        "spread_definition": "26 pairwise disjoint lines covering all 156 points",
        "n_spreads_enumerated": len(spreads),
        "enumeration_nodes": nodes,
        "n_invalid_spreads": bad,
        "complete_enumeration": complete,
        "line_incidence_min": min(inc),
        "line_incidence_max": max(inc),
        "line_incidence_values": sorted(set(inc)),
        "lines_in_zero_spreads": [j for j, c in enumerate(inc) if c == 0],
        "every_line_lies_in_a_spread": all(c > 0 for c in inc),
        "spreads": [[int(j) for j in S] for S in spreads[:400]],
        "spreads_truncated_in_this_file": max(0, len(spreads) - 400),
    }
    (HERE / "spreads.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "spreads"}, indent=1))

    # ---- scoped lemma, with the k = 29 sharpness witness -------------------
    Sset = set(spreads)
    W = set(P.W29)
    witness_line = max(range(len(lines)), key=lambda j: len(W & Kset[j]))
    caps = {
        "identity": ("for a spread S: sum_{L in S} |C cap L| = |C| (a spread partitions "
                     "the points), so sum_{L in S} (|C cap L| - 1) = |C| - 26"),
        "one_line_proof": ("If C blocks, each term |C cap L| - 1 >= 0, so each term is at "
                           "most the total |C| - 26, i.e. |C cap L| <= |C| - 25 for every "
                           "line L of the spread; every line of W(3,5) lies in one of the "
                           f"{len(spreads)} spreads, so the bound holds for every line."),
        "scope": "blocking sets only (|C cap L| >= 1 for all L)",
        "k28": {"cap": 3, "statement": "no line carries 4 or more points of a 28-set",
                "valid": True,
                "why": "sum_{L in S} (|C cap L| - 1) = 28 - 26 = 2, so each term <= 2"},
        "k29": {"cap": 4, "statement": "no line carries 5 or more points of a 29-set",
                "valid": True,
                "why": "sum_{L in S} (|C cap L| - 1) = 29 - 26 = 3, so each term <= 3",
                "cap3_valid": False,
                "cap3_counterexample": {
                    "set": "the recorded 29-point blocking set W29",
                    "line": int(witness_line),
                    "points_on_that_line": sorted(W & Kset[witness_line]),
                    "count": len(W & Kset[witness_line]),
                    "note": "consistent with the cap-4 bound, which is sharp here"}},
        "k30": {"cap": 5, "statement": "no line carries 6 or more points of a 30-set",
                "valid": True,
                "why": "sum = 30 - 26 = 4, so each term <= 4 (and a line cannot hold 6 "
                       "points of a 30-set unless it is a full line; cap 5 is the sharp "
                       "form of the trivial bound)"},
        "correction_note": (
            "An earlier version of this file claimed the `<= 3 per line` cut was invalid "
            "for W(3,5) full stop, using W29 as the counterexample. That was wrong: the "
            "cap depends on k, and the k = 28 statement is exactly the one that matters "
            "for the 28-point question. This file now records the scoped statement. The "
            "filename `fact_cap3_refuted.json` is replaced by this one."),
        "filename_note": "successor of fact_cap3_refuted.json (name was based on the error)",
        "verification": {
            "n_spreads": len(spreads),
            "every_line_in_some_spread": all(c > 0 for c in inc),
            "incidence_per_line": sorted(set(inc)),
            "w29_histogram": {str(a): b for a, b in P.line_hist(P.W29, lines).items()},
            "predicted_max_at_k29": 4,
            "observed_max_at_k29": max(P.line_hist(P.W29, lines)),
        },
        "consequence_for_this_experiment": (
            "At k = 28 the cut sum_{p in L} x_p <= 3 is a valid constraint, so the "
            "cap3 = True model at k = 28 has the same feasible sets as the plain model "
            "and its infeasibility is a valid proof for the two-pencil family. The "
            "headline runs here are still cap-free (cap3 = False), which is stronger "
            "than needed."),
    }
    (HERE / "fact_cap_bounds.json").write_text(json.dumps(caps, indent=1) + "\n",
                                               encoding="utf-8")
    # the old filename is kept only as a pointer, so nothing stale survives
    retract = {
        "status": "RETRACTED",
        "what_was_wrong": (
            "The previous content of this file claimed that `sum_{p in L} x_p <= 3` is "
            "not a valid constraint for W(3,5), citing the 29-point witness W29 with 4 "
            "points on line 122. The scope was wrong: the valid cap depends on k, and "
            "for k = 28 (the case that matters here) the cap is 3."),
        "correct_scoped_statement": {
            "identity": "for a spread S: sum_{L in S}(|C cap L| - 1) = |C| - 26",
            "one_line_proof": (
                "a spread partitions the points, so sum_{L in S}|C cap L| = |C|; if C "
                "blocks then every term |C cap L| - 1 >= 0, hence |C cap L| <= |C| - 25 "
                "for every L in S, and every line lies in some spread"),
            "k28": "a 28-point blocking set has at most 3 points on every line (cap 3 VALID)",
            "k29": "a 29-point blocking set has at most 4 points on every line "
                   "(cap 4 VALID, cap 3 INVALID - W29 with 4 points on line 122 is the "
                   "sharpness witness)",
            "k30": "cap 5",
        },
        "verified": {
            "n_spreads": len(spreads),
            "every_line_in_exactly_n_spreads": sorted(set(inc)),
            "w29_max_points_on_a_line": max(P.line_hist(P.W29, lines)),
        },
        "successor": "fact_cap_bounds.json (full statement, both halves, certificates)",
        "effect_on_this_experiment": (
            "the k = 28 cap-3 model is valid (not a restriction), so its infeasibility "
            "is a proof; the headline runs here are cap-free anyway, which is stronger."),
    }
    (HERE / "fact_cap3_refuted.json").write_text(json.dumps(retract, indent=1) + "\n",
                                                encoding="utf-8")
    print(json.dumps(caps["verification"], indent=1))


if __name__ == "__main__":
    main()
