"""Driver: the relation algebra of each cap stratum.

Deterministic, exact integer output only -- no timings, no randomness, sorted
keys -- so two runs are byte-identical.  Run from this directory:

    uv run --locked python run.py            # every stratum
    uv run --locked python run.py H(3,4):5   # one stratum, for development

The group of each board is enumerated exactly (orders 720, 25920, 51840).  A
generating set is extracted from the element list and its closure order is
checked against the enumeration, so the orbit split and the transporter BFS rest
on verified generators rather than on an arbitrary prefix.
"""

import json
import os
import sys
import time

import algebra as A

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

STRATA = [
    ("doily", 3), ("doily", 5),
    ("H(3,4)", 5), ("H(3,4)", 7), ("H(3,4)", 9),
    ("GQ(2,4)", 5), ("GQ(2,4)", 6),
    ("W(3,3)", 7),
]

GROUPS = {}


def group(name):
    if name in GROUPS:
        return GROUPS[name]
    if name == "doily":
        g = A.doily_group()
    elif name == "H(3,4)":
        u = A.unitary45()
        g = {"n_points": u["n_points"], "group_order": u["group_order"],
             "point_perms": u["point_perms"],
             "checks": {"projective_unitary": u["projective_unitary"],
                        "unitary_matrices": u["unitary_matrices"]}}
    elif name == "GQ(2,4)":
        # the line side of H(3,4): 27 points, the same group acting on the lines
        u = A.unitary45()
        g = {"n_points": len(u["lines"]), "group_order": u["line_group_order"],
             "point_perms": u["line_perms"],
             "checks": {"projective_unitary": u["projective_unitary"]}}
    elif name == "W(3,3)":
        p = A.psp33()
        g = {"n_points": p["n_points"], "group_order": p["group_order"],
             "point_perms": p["point_perms"], "checks": {}}
    else:
        raise KeyError(name)
    gens, order = A.small_generators(g["point_perms"], g["n_points"])
    if order != g["group_order"]:
        raise RuntimeError("generators close to %d, not %d" % (order, g["group_order"]))
    g["generators"] = gens
    g["generator_count"] = len(gens)
    GROUPS[name] = g
    return g


def main(argv):
    want = set(argv[1:])
    rows = []
    for name, k in STRATA:
        tag = "%s:%d" % (name, k)
        if want and tag not in want:
            continue
        t0 = time.time()
        g = group(name)
        recs = A.analyse(name, k, g, gens_pts=g["generators"])
        for rec in recs:
            rec["generator_count"] = g["generator_count"]
            rec["generators_close_to_group"] = True
            rows.append(rec)
        print("%-14s %5.1fs  %s" % (tag, time.time() - t0,
                                    ", ".join("%d caps / %d orbital(s)" %
                                              (r["orbit_size"], r.get("orbitals") or 0)
                                              for r in recs)), flush=True)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "algebra.json")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump({"strata": rows}, fh, indent=1, sort_keys=True)
        fh.write("\n")
    print("wrote %s (%d records)" % (path, len(rows)))


if __name__ == "__main__":
    main(sys.argv)
