"""Round 113 driver: the equivariant-Morse census over the 32 rows.

For every board, side and subgroup it records the orbit-size strata, the units of the
coinvariant differential, how many of those units survive as units of the invariant
differential, and the largest number of orbit pairs an invariant matching could
cancel.  The independent input is ``A`` and the orbit sizes; ``dH`` is measured only on
rows small enough to build it, and compared against the value the gauge identity
predicts.

Writes ``output/census.json``.  Canonical: no timings, keys sorted, integers only.
"""

import hashlib
import json
import os
import sys

import engine as E

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
LIMIT_INV = int(os.environ.get("INVARIANT_LIMIT", "40"))
LIMIT_COLLAPSE = int(os.environ.get("COLLAPSE_LIMIT", "48"))
LIMIT_RUN = int(os.environ.get("COLLAPSE_RUN", "8000"))


def invariant_columns(record, deg, limit):
    """``dH[deg]`` keyed by live index above, or ``None`` above ``limit``.

    Written from the definition -- ``d`` of the orbit sum, read at the reference cell of
    each target orbit -- so it does not assume the gauge identity it is used to check.
    """
    above, below = record["per"][deg], record["per"][deg - 1]
    if len(below["live"]) > limit or len(above["live"]) > limit:
        return None
    index_of_ref = {below["reps"][orbit]: i for i, orbit in enumerate(below["live"])}
    out = []
    for orbit in above["live"]:
        chain = {}
        for cell, weight in above["coeffs"][orbit].items():
            for face, face_sign in E.B.boundary(cell).items():
                chain[face] = chain.get(face, 0) + weight * face_sign
        column = {}
        for face, value in chain.items():
            if face in index_of_ref:
                column[index_of_ref[face]] = value
        out.append(column)
    return out


def bounds(orbits, matching_pairs):
    """``(pair_upper_bound, critical_lower_bound)`` for one row.

    A matched pair uses two orbits, but a per-degree maximum can serve two degree pairs,
    so the pair count is also at most floor(orbits/2).  Without that cap the bound goes
    negative, which is how the omission was caught.
    """
    cap = min(matching_pairs, orbits // 2)
    return cap, orbits - 2 * cap


def trimmed(rows):
    return [[deg, rank, factors] for deg, rank, factors in rows if rank or factors]


def row(name, side, label, sub_order, gens):
    record = E.B.blocks(E.levels_for(name, side), gens)
    counts = E.counts_from_record(record)
    mats = E.sparse_from_record(record)
    out = {"board": name, "side": side, "subgroup": label, "order": sub_order,
           "counts": counts, "degrees": {}, "d2_bad": E.d2_zero(mats, counts),
           "orbits": sum(counts), "units": 0, "equal_units": 0,
           "inv_units_measured": 0, "inv_units_null": 0, "matching_pairs": 0,
           "equal_block_mismatches": 0}
    for deg in range(1, len(counts)):
        if not record["A"][deg]:
            continue
        scan = E.unit_scan(record, deg)
        pairs = (E.max_matching(scan["edges"], scan["shape"][0], scan["shape"][1])
                 if scan["edges"] else 0)
        inv = invariant_columns(record, deg, LIMIT_INV)
        inv_units = None
        mismatch = None
        if inv is not None:
            inv_units = sum(1 for column in inv for value in column.values()
                            if value in (1, -1))
            mismatch = E.equal_block_mismatch(record, deg, inv)
        out["degrees"][str(deg)] = {
            "shape": scan["shape"], "units": scan["units"],
            "equal_units": scan["equal_units"], "nonzero": scan["nonzero"],
            "equal_nonzero": scan["equal_nonzero"], "matching": pairs,
            "strata": E.size_strata(record, deg), "inv_units": inv_units,
            "equal_block_mismatch": mismatch}
        out["units"] += scan["units"]
        out["equal_units"] += scan["equal_units"]
        out["matching_pairs"] += pairs
        if inv_units is None:
            out["inv_units_null"] += 1
        else:
            out["inv_units_measured"] += inv_units
            out["equal_block_mismatches"] += mismatch
    # A matching pair uses two orbits, but the per-degree maxima can share an orbit
    # across two degree pairs, so the pair count is also at most floor(orbits/2).
    out["pair_upper_bound"], out["critical_lower_bound"] = bounds(
        out["orbits"], out["matching_pairs"])
    out["collapse"] = None
    if out["orbits"] <= LIMIT_RUN:
        reduced, alive, steps = E.collapse(mats, counts)
        out["collapse"] = {"before": counts,
                           "after": [len(alive[d]) for d in sorted(alive)],
                           "steps": len(steps), "agrees": None}
        if out["orbits"] <= LIMIT_COLLAPSE:
            out["collapse"]["agrees"] = (
                trimmed(E.V.homology(*E.compact(reduced, alive)))
                == trimmed(E.discriminant_homology(record)))
    out["inv_units_derived"] = out["equal_units"]
    return out


def main():
    rows = []
    for name in E.BOARDS:
        group = E.C82.board_group(name)
        elements, n = group["elements"], group["n"]
        for side in E.SIDES:
            for label, _gens, _sub, sub_order in E.roster(len(elements), elements, n):
                got = row(name, side, label, sub_order, _gens)
                if got is not None:
                    got["order"] = sub_order
                    rows.append(got)
                    print("%-8s %-6s %-7s orbits=%-5d units=%-6d equal=%-5d "
                          "match=%-5d bound=%-5d collapse=%s"
                          % (got["board"], got["side"], got["subgroup"],
                             got["orbits"], got["units"], got["equal_units"],
                             got["matching_pairs"], got["critical_lower_bound"],
                             (got["collapse"] or {}).get("steps")), flush=True)
    report = {
        "round": 113,
        "abstract": ("an H-invariant matching of cells is a bijection on the orbits it "
                     "uses and pairs equal pointwise stabilisers, so equivariant Morse "
                     "compression cannot cross a stabiliser stratum; by the gauge "
                     "identity the units of the coinvariant and the invariant "
                     "differential coincide exactly on equal-size blocks, where the two "
                     "matrices agree"),
        "limit_invariant": LIMIT_INV,
        "rows": rows,
        "totals": {
            "rows": len(rows),
            "rows_with_any_unit": sum(1 for r in rows if r["units"]),
            "rows_with_equal_size_unit": sum(1 for r in rows if r["equal_units"]),
            "orbits": sum(r["orbits"] for r in rows),
            "units": sum(r["units"] for r in rows),
            "equal_units": sum(r["equal_units"] for r in rows),
            "matching_pairs": sum(r["matching_pairs"] for r in rows),
            "d2_bad": sum(1 for r in rows if r["d2_bad"] is not None),
            "collapse_rows": sum(1 for r in rows if r["collapse"]),
            "collapse_verified": sum(1 for r in rows
                                     if r["collapse"] and r["collapse"]["agrees"] is not None),
            "collapse_disagrees": sum(1 for r in rows if r["collapse"]
                                      and r["collapse"]["agrees"] is False),
            "collapse_steps": sum(r["collapse"]["steps"] for r in rows
                                  if r["collapse"]),
            "equal_block_mismatches": sum(r["equal_block_mismatches"] for r in rows),
            "inv_units_measured": sum(r["inv_units_measured"] for r in rows),
            "rows_inv_units_differ_from_equal": sum(
                1 for r in rows if r["inv_units_null"] == 0
                and r["inv_units_measured"] != r["equal_units"]),
        }}
    os.makedirs(OUT, exist_ok=True)
    text = json.dumps(report, sort_keys=True, indent=1) + "\n"
    path = os.path.join(OUT, "census.json")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote", path, "rows", len(rows),
          "sha256", hashlib.sha256(text.encode()).hexdigest())
    print(json.dumps(report["totals"], sort_keys=True))
    for r in rows:
        print("%-8s %-6s %-7s |H|=%-6d orbits=%-5d units=%-6d equal=%-5d match=%-5d "
              "bound=%-5d d2=%s inv=%s/%s"
              % (r["board"], r["side"], r["subgroup"], r["order"], r["orbits"],
                 r["units"], r["equal_units"], r["matching_pairs"],
                 r["critical_lower_bound"], r["d2_bad"],
                 r["inv_units_measured"], r["inv_units_null"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
