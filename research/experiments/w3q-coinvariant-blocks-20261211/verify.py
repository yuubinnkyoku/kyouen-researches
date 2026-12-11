"""Round 88 artifact checks that do not need the boards.

The driver pins ``output/blocks.json``.  Three claims in the round are about the whole
grid rather than about a board, and this file re-reads the pinned artifact and tests
them without recomputing anything:

1.  ``dead -> live`` is zero on every row, so ``D`` is a subcomplex everywhere.
2.  rank symmetry holds on every row, and every odd-order row is free of dead orbits.
3.  the universal coefficient formula for a complex of free abelian groups,

        dim_F2 H_k(C; F_2) = rank H_k(C) + t_k + t_{k-1},

    where ``t_k`` is the number of even invariant factors of ``H_k(C)``, holds for the
    live complex ``L`` and for the invariant complex ``C^H`` on every row.  This ties
    the mod-2 computation to the integral one on both halves independently.

Run with ``--check`` to exit nonzero on a failure; the default prints a summary.
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTIFACT = os.path.join(HERE, "output", "blocks.json")


def rows_of(payload):
    for entry in payload["boards"].values():
        for side, record in entry["sides"].items():
            for row in record["rows"]:
                yield entry["board"], side, row


def even_count(factors):
    """Dimension of the 2-torsion of a finite abelian group from its invariants."""
    return sum(1 for value in factors if value % 2 == 0)


def uct_defect(homology, betti_f2):
    """``max |dim_F2 H_k - (rank H_k + t_k + t_{k-1})|`` over the degrees."""
    worst = 0
    for index, row in enumerate(homology):
        beta, factors = row[1], row[2]
        previous = even_count(homology[index - 1][2]) if index else 0
        predicted = beta + even_count(factors) + previous
        worst = max(worst, abs(betti_f2[index] - predicted))
    return worst


def two_torsion_dims(betti_f2, ranks):
    """``t_k``: the dimension of the 2-torsion of ``H_k``, from the UCT recurrence.

    ``dim_F2 H_k(C; F_2) = rank H_k(C) + t_k + t_{k-1}`` with ``t_{-1} = 0``, so
    ``t_k = dim_F2 H_k - rank H_k - t_{k-1}``.

    This is a statement about a complex of *flat* abelian groups.  It is applied below
    to ``L`` and ``C^H``, which are free.  It is deliberately *not* applied as a check
    to ``C_H``: that complex has ``Z/2`` summands, so it is not degreewise flat, and
    the recurrence goes negative there -- ``doily/delta/G`` forces ``t_3 = -1``.  The
    value is reported for the record and never gated.
    """
    out, previous = [], 0
    for dim, rank in zip(betti_f2, ranks):
        value = dim - rank - previous
        out.append(value)
        previous = value
    return out


def report(payload):
    problems = []
    grid = list(rows_of(payload))
    aggregate = payload["aggregate"]
    if aggregate["rows"] != len(grid):
        problems.append("aggregate.row count is not the grid size")
    if aggregate["dead_to_live_total"] != 0:
        problems.append("the dead -> live block is nonzero somewhere")
    if aggregate["rank_symmetry_holds"] != len(grid):
        problems.append("rank symmetry fails somewhere")
    if aggregate["witness_disagreements"] != 0:
        problems.append("the representative witness disagrees somewhere")
    for board, side, row in grid:
        # rank symmetry, recomputed here from the two stored homology vectors
        if row["live_betas"] != row["invariant_betas"]:
            problems.append("%s/%s/%s: rank H_*(L) != rank H_*(C^H)"
                            % (board, side, row["subgroup"]))
        if [entry[1] for entry in row["live_homology"]] != row["live_betas"]:
            problems.append("%s/%s/%s: the stored betas are not the homology's"
                            % (board, side, row["subgroup"]))
        if row["rank_symmetry"] != (row["live_betas"] == row["invariant_betas"]):
            problems.append("%s/%s/%s: the rank_symmetry flag contradicts the data"
                            % (board, side, row["subgroup"]))
        if row["relations"]["C_entries"]:
            problems.append("%s/%s/%s has a live boundary in a dead orbit"
                            % (board, side, row["subgroup"]))
        if row["order"] % 2 and any(row["dead_counts"]):
            problems.append("%s/%s/%s is odd order with a dead orbit"
                            % (board, side, row["subgroup"]))
        if uct_defect(row["live_homology"], row["betti_f2_live"]):
            problems.append("%s/%s/%s breaks the UCT formula on L"
                            % (board, side, row["subgroup"]))
        if uct_defect(row["invariant_homology"], row["betti_f2_invariant"]):
            problems.append("%s/%s/%s breaks the UCT formula on C^H"
                            % (board, side, row["subgroup"]))
        # What the recurrence would say about C_H.  It may go negative, because C_H
        # is not a complex of free groups; recorded, not gated.
        ranks = [entry[1] for entry in row["live_homology"]]
        row["uct_recurrence_on_C_H"] = two_torsion_dims(row["betti_f2_combined"], ranks)
    dead_free = [row for _b, _s, row in grid if not any(row["dead_counts"])]
    populated = [row for _b, _s, row in grid if row["dead_block_entries"]]
    return {
        "rows": len(grid),
        "dead_to_live_total": aggregate["dead_to_live_total"],
        "rank_symmetry_holds": aggregate["rank_symmetry_holds"],
        "rows_without_dead_orbits": len(dead_free),
        "dead_free_rows_whose_mod2_halves_agree": sum(
            1 for row in dead_free if row["f2_halves_agree"]),
        "rows_whose_mod2_halves_agree": aggregate["f2_halves_agree"],
        "uct_recurrence_on_C_H_min": min(
            (min(row["uct_recurrence_on_C_H"]) for _b, _s, row in grid), default=0),
        "rows_where_the_recurrence_goes_negative": sum(
            1 for _b, _s, row in grid if min(row["uct_recurrence_on_C_H"]) < 0),
        "rows_whose_dead_block_is_nonzero": len(populated),
        "rows_whose_live_to_dead_block_is_nonzero": sum(
            1 for _b, _s, row in grid if row["live_to_dead_entries"]),
        "rows_with_single_route_homology": sum(
            1 for _b, _s, row in grid if not row["live_naive_smith"]),
        "uct_checked_on_L": len(grid),
        "uct_checked_on_invariant": len(grid),
        "digest": payload["digest"],
        "problems": problems,
    }


def main(argv):
    with open(ARTIFACT) as handle:
        payload = json.load(handle)
    out = report(payload)
    print(json.dumps(out, indent=1, sort_keys=True))
    if "--check" in argv:
        return 1 if out["problems"] else 0
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
